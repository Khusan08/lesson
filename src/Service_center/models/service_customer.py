from odoo import models, fields, api


class ServiceCustomer(models.Model):
    _name = "service.customer"
    _description = "Service Customer"

    name = fields.Char(string="Customer name")
    code = fields.Integer(string='Customer code')
    phone = fields.Integer(string='Phone ')
    mobile= fields.Integer(string="Mobile")
    email = fields.Char(string='Email')
    address = fields.Text(string='Address')
    payment_ids = fields.Float(string='To‘lovlar')
    rating_ids = fields.Float(string='Baholar')

    order_ids = fields.Many2one("service.order")
    center_ids = fields.One2many("service.center","customer_ids")
