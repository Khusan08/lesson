from odoo import models, fields, api


class ServiceOrder(models.Model):
    _name = "service.order"
    _description = "Service order"

    name = fields.Char(string="Order Name", required=True)
    code = fields.Char(string='Order Code')

    country_id = fields.Many2one("service.country", string="Country")
    center_ids = fields.Many2one("service.center", string="Service Center")
    customer_id = fields.One2many("service.customer","order_ids")
    technician_ids = fields.Many2one('service.technician', string='Technician')
    payment_ids = fields.One2many("service.payment", "order_id", string="Payments")


    order_date = fields.Date(string="Order Date")
    state = fields.Selection([
        ("draft", "Draft"),
        ("received", "Received"),
        ("diagnosed", "Diagnosed"),
        ("in_progress", "In Progress"),
        ("done", "Done"),
        ("cancelled", "Cancelled")
    ], string="Status", default="draft")


    description = fields.Text(string="Description")
    labor_fee = fields.Float(string="Labor Fee")
    discount_amount = fields.Float(string="Discount Amount")
    is_warranty = fields.Boolean(string="Is Warranty", default=False)
    warranty_days = fields.Integer(string="Warranty Days")
    order_line_ids = fields.Many2one("service.order.line")
