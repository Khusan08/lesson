from odoo import models, fields, api


class ServicePart(models.Model):
    _name = "service.part"
    _description = "Service Part"

    name = fields.Char(string="Part Name", required=True)
    code = fields.Char(string='Part Code')
    is_active = fields.Boolean(string="Is Active", default=False)
    description = fields.Char(string="Description")

