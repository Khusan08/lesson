# service_center/models/service_payment.py
from odoo import models, fields, api

class ServicePayment(models.Model):
    _name = 'service.payment'
    _description = 'Service Payment'

    name = fields.Char(string='To‘lov raqami', required=True, copy=False, default=lambda self: 'New')
    order_id = fields.Many2one('service.order', string='Buyurtma', ondelete='cascade')
    center_id = fields.Many2one('service.center', string='Servis markazi', related='order_id.center_id', store=True)
    customer_id = fields.Many2one('service.customer', string='Mijoz', related='order_id.customer_id', store=True)
    technician_id = fields.Many2one('service.technician', string='Usta', related='order_id.technician_id', store=True)

    payment_date = fields.Date(string='To‘lov sanasi', default=fields.Date.context_today)
    amount = fields.Float(string='Summasi', required=True)
    note = fields.Text(string='Izoh')

    state = fields.Selection([('draft','Draft'), ('confirmed','Confirmed'), ('cancelled','Cancelled')], default='draft')
    method = fields.Selection([('cash','Cash'), ('card','Card'), ('bank','Bank')], string='To‘lov usuli', default='cash')

    order_total = fields.Float(string='Buyurtma summasi', related='order_id.total_amount', store=True)
    order_balance_due = fields.Float(string='Buyurtma bo‘yicha qoldiq', related='order_id.balance_due', store=True)

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('service.payment') or '/'
        return super(ServicePayment, self).create(vals)
