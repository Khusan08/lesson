from odoo import models, fields, api

class ServiceRating(models.Model):
    _name = 'service.rating'
    _description = 'Service Rating'

    name = fields.Char(string='Rating Ref', default='New')
    order_id = fields.Many2one('service.order', string='Buyurtma')
    center_id = fields.Many2one('service.center', string='Servis markazi', related='order_id.center_id', store=True)
    customer_id = fields.Many2one('service.customer', string='Mijoz', related='order_id.customer_id', store=True)
    technician_id = fields.Many2one('service.technician', string='Usta', related='order_id.technician_id', store=True)

    score = fields.Integer(string='Baholash balli', default=5)
    comment = fields.Text(string='Izoh (fikr-mulohaza)')
    rating_date = fields.Date(string='Baholash sanasi', default=fields.Date.context_today)
