import hmac
import json
import logging

from odoo import http
from odoo.http import request, Response


_logger = logging.getLogger(__name__)


class HospitalVitalsController(http.Controller):

    @staticmethod
    def _json_response(data, status=200):
        return Response(
            json.dumps(data),
            status=status,
            content_type="application/json; charset=utf-8",
        )

    @http.route(
        "/api/hospital/vitals/update",
        type="http",
        auth="public",
        methods=["POST"],
        csrf=False,
    )
    def update_patient_vitals(self, **kwargs):
        try:
            # Read API key from Odoo system parameters.
            expected_api_key = (
                request.env["ir.config_parameter"]
                .sudo()
                .get_param("smart_hospital_pulse.api_key")
            )

            provided_api_key = request.httprequest.headers.get("X-API-Key", "")

            if (
                not expected_api_key
                or not provided_api_key
                or not hmac.compare_digest(
                    provided_api_key,
                    expected_api_key,
                )
            ):
                return self._json_response(
                    {
                        "success": False,
                        "error": "Unauthorized request.",
                    },
                    status=401,
                )

            payload = request.httprequest.get_json(silent=True)

            if not isinstance(payload, dict):
                return self._json_response(
                    {
                        "success": False,
                        "error": "The request body must contain valid JSON.",
                    },
                    status=400,
                )

            ticket_id = payload.get("ticket_id")
            heart_rate = payload.get("heart_rate")

            if ticket_id is None or heart_rate is None:
                return self._json_response(
                    {
                        "success": False,
                        "error": (
                            "Both ticket_id and heart_rate are required."
                        ),
                    },
                    status=400,
                )

            try:
                ticket_id = int(ticket_id)
                heart_rate = int(heart_rate)
            except (TypeError, ValueError):
                return self._json_response(
                    {
                        "success": False,
                        "error": (
                            "ticket_id and heart_rate must be integers."
                        ),
                    },
                    status=400,
                )

            if ticket_id <= 0:
                return self._json_response(
                    {
                        "success": False,
                        "error": "ticket_id must be greater than zero.",
                    },
                    status=400,
                )

            if heart_rate < 0 or heart_rate > 300:
                return self._json_response(
                    {
                        "success": False,
                        "error": (
                            "heart_rate must be between 0 and 300 BPM."
                        ),
                    },
                    status=400,
                )

            ticket = (
                request.env["crm.lead"]
                .sudo()
                .browse(ticket_id)
                .exists()
            )

            if not ticket:
                return self._json_response(
                    {
                        "success": False,
                        "error": f"CRM ticket {ticket_id} was not found.",
                    },
                    status=404,
                )

            ticket.write({
                "patient_heart_rate": heart_rate,
            })

            return self._json_response(
                {
                    "success": True,
                    "message": "Patient vitals updated successfully.",
                    "ticket_id": ticket.id,
                    "ticket_name": ticket.name,
                    "heart_rate": ticket.patient_heart_rate,
                    "priority": ticket.priority,
                    "is_critical": ticket.is_critical_iot_alert,
                },
                status=200,
            )

        except Exception:
            _logger.exception(
                "Unexpected error while processing IoT vitals update."
            )

            return self._json_response(
                {
                    "success": False,
                    "error": "Internal server error.",
                },
                status=500,
            ) 