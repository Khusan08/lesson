from odoo import models, fields
class ServicePart(models.Model):
    _name = 'service.part'
    _description = 'Part / Detal'

    name = fields.Char(string='Detal nomi', required=True)
    code = fields.Char(string='Detal kodi')
    is_active = fields.Boolean(string='Faol detal', default=True)
    description = fields.Text(string='Tavsif')
    price = fields.Float(string='Price', default=0.0)
