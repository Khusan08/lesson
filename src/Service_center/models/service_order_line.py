from odoo import models, fields, api


class ServiceOrderLine(models.Model):
    _name = "service.order.line"
    _description = "Service order line"

    part_id = fields.Integer(string="Part id")
    description = fields.Char(string="Description")
    note = fields.Text(string="Note")

