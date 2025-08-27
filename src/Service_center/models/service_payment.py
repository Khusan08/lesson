from odoo import models, fields, api


class ServicePayment(models.Model):
    _name = "service.payment"
    _description = "Service Payment"

    order_ids = fields.Many2one("service.order", string="Order")
    center_ids = fields.Many2one("service.center", string="Center")

    name = fields.Char(string="Payment number")
    payment_date = fields.Date(string="Payment date")
    amount = fields.Float(string="Amount")
    note = fields.Text(string="Note")
    state = fields.Selection(
        [("draft", "Draft"),
         ("confirmed","Confirmed"),
         ("cancelled", "Cancelled")
         ],
        string="State"
    )
    method = fields.Selection([
        ("cash","Cash"),
        ("card","Card"),
        ("bank","Bank")
    ])
    