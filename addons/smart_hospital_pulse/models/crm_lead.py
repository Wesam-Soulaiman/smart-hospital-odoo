from odoo import fields, models


class CrmLead(models.Model):
    _inherit = "crm.lead"

    patient_heart_rate = fields.Integer(
        string="Patient Heart Rate",
        help="Latest heart-rate reading received from the simulated IoT device.",
        tracking=True,
    )

    is_critical_iot_alert = fields.Boolean(
        string="Critical IoT Alert",
        default=False,
        copy=False,
        tracking=True,
    )

    def write(self, vals):
        """
        Update the CRM ticket normally first, then evaluate the new
        heart-rate value and apply the critical triage override.
        """
        result = super().write(vals)

        if "patient_heart_rate" not in vals:
            return result

        for lead in self:
            heart_rate = lead.patient_heart_rate
            is_critical = heart_rate < 40 or heart_rate > 140

            if is_critical:
                override_values = {}

                if lead.priority != "3":
                    override_values["priority"] = "3"

                if not lead.is_critical_iot_alert:
                    override_values["is_critical_iot_alert"] = True

                if override_values:
                    super(CrmLead, lead).write(override_values)

                lead.message_post(
                    body=(
                        "<strong style='color: red;'>"
                        "SYSTEM OVERRIDE: CRITICAL VITALS DETECTED."
                        "</strong>"
                        "<br/>"
                        f"Received heart rate: {heart_rate} BPM."
                    ),
                    subject="Critical IoT Vitals Alert",
                    message_type="comment",
                    subtype_xmlid="mail.mt_note",
                )

            elif lead.is_critical_iot_alert:
                super(CrmLead, lead).write({
                    "is_critical_iot_alert": False,
                })

        return result