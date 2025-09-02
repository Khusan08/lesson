from odoo import models, fields, api

class ServiceCountry(models.Model):
    _name = 'service.country'
    _description = 'Service Country'

    name = fields.Char(string='Davlat nomi', required=True)
    code = fields.Char(string='ISO kod')
    phone_code = fields.Char(string='Telefon kodi')
    is_active = fields.Boolean(string='Faol davlat', default=True)

    state_ids = fields.One2many('service.state', 'country_id', string='Viloyatlar')
    district_ids = fields.One2many('service.district', 'country_id', string='Tumanlar')
    center_ids = fields.One2many('service.center', 'country_id', string='Servis markazlari')

    technician_ids = fields.One2many('service.technician', 'country_id', string='Ustalar', compute='_compute_technicians')

    technician_count = fields.Integer(compute='_compute_counts')
    state_count = fields.Integer(compute='_compute_counts')
    center_count = fields.Integer(compute='_compute_counts')

    active_order_ids = fields.One2many('service.order', string='Faol buyurtmalar', compute='_compute_orders')
    active_order_count = fields.Integer(compute='_compute_orders')
    done_order_ids = fields.One2many('service.order', string='Yakunlangan buyurtmalar', compute='_compute_orders')
    done_order_count = fields.Integer(compute='_compute_orders')
    today_order_ids = fields.One2many('service.order', string='Bugungi buyurtmalar', compute='_compute_orders')
    today_order_count = fields.Integer(compute='_compute_orders')

    total_revenue = fields.Float(string='Jami tushum (soddalashtirilgan)', compute='_compute_financials')
    avg_rating = fields.Float(string='O‘rtacha baho', compute='_compute_financials')
    last_order_date = fields.Date(compute='_compute_financials')

    @api.depends('center_ids')
    def _compute_technicians(self):
        for record in self:
            # ustalar: barcha servis markazlaridan olingan
            technicians = self.env['service.technician'].search([('center_id', 'in', record.center_ids.ids)])
            record.technician_ids = technicians

    @api.depends('state_ids', 'center_ids', 'technician_ids')
    def _compute_counts(self):
        for record in self:
            record.state_count = len(record.state_ids)
            record.center_count = len(record.center_ids)
            record.technician_count = len(record.technician_ids)

    @api.depends('center_ids', 'center_ids.order_ids.state', 'center_ids.order_ids.order_date')
    def _compute_orders(self):
        for record in self:
            orders = self.env['service.order'].search([('center_id.country_id', '=', record.id)])
            active_states = ['recordeived', 'diagnosed', 'in_progress']
            record.active_order_ids = orders.filtered(lambda o: o.state in active_states)
            record.active_order_count = len(record.active_order_ids)
            record.done_order_ids = orders.filtered(lambda o: o.state == 'done')
            record.done_order_count = len(record.done_order_ids)
            today = fields.Date.context_today(self)
            record.today_order_ids = orders.filtered(lambda o: o.order_date == today)
            record.today_order_count = len(record.today_order_ids)

    @api.depends('center_ids', 'center_ids.payment_ids', 'center_ids.rating_ids', 'center_ids.order_ids')
    def _compute_financials(self):
        for record in self:
            payments = self.env['service.payment'].search([('center_id.country_id', '=', record.id), ('state', '=', 'confirmed')])
            record.total_revenue = sum(payments.mapped('amount'))
            ratings = self.env['service.rating'].search([('center_id.country_id', '=', record.id)])
            if ratings:
                record.avg_rating = sum(ratings.mapped('score')) / len(ratings)
            else:
                record.avg_rating = 0.0
            orders = self.env['service.order'].search([('center_id.country_id', '=', record.id)])
            record.last_order_date = max(orders.mapped('order_date')) if orders else False
