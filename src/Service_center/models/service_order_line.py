from odoo import models, fields

class ServiceOrderLine(models.Model):
    _name = 'service.order.line'
    _description = 'Service Order Line'

    order_id = fields.Many2one('service.order', string='Buyurtma', ondelete='cascade')
    part_id = fields.Many2one('service.part', string='Detal')
    description = fields.Char(string='Qisqa tavsif')
    note = fields.Text(string='Eslatma')
    quantity = fields.Integer(string='Soni', default=1)
    price_unit = fields.Float(string='Narxi', default=0.0)
