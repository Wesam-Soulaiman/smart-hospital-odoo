from odoo import models, fields


class FleetVehicle(models.Model):
    _inherit = "fleet.vehicle"

    mobile_stock_location_id = fields.Many2one(
        comodel_name="stock.location",
        string="Mobile Stock Location",
        domain="[('usage', '=', 'internal')]",
        help="Dedicated inventory location used to track medical stock inside this vehicle.",
    )