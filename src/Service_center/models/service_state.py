from odoo import models, fields, api

class ServiceState(models.Model):
    _name = 'service.state'
    _description = 'Service State / Region'

    name = fields.Char(string='Viloyat nomi', required=True)
    code = fields.Char(string='Viloyat kodi')
    is_active = fields.Boolean(string='Faol viloyat', default=True)

    country_id = fields.Many2one('service.country', string='Davlat', ondelete='cascade')
    district_ids = fields.One2many('service.district', 'state_id', string='Tumanlar')
    center_ids = fields.One2many('service.center', 'state_id', string='Servis markazlari')

    population = fields.Integer(string='Aholi soni')
    area_km2 = fields.Float(string='Maydon (km²)')
    latitude = fields.Float(string='Kenglik (latitude)')
    longitude = fields.Float(string='Uzunlik (longitude)')

    district_count = fields.Integer(compute='_compute_counts')
    center_count = fields.Integer(compute='_compute_counts')

    technician_ids = fields.One2many('service.technician', string='Ustalar', compute='_compute_technicians')
    technician_count = fields.Integer(compute='_compute_counts')

    active_order_ids = fields.One2many('service.order', string='Faol buyurtmalar', compute='_compute_orders')
    active_order_count = fields.Integer(compute='_compute_orders')
    done_order_ids = fields.One2many('service.order', string='Yakunlangan buyurtmalar', compute='_compute_orders')
    done_order_count = fields.Integer(compute='_compute_orders')
    today_order_ids = fields.One2many('service.order', string='Bugungi buyurtmalar', compute='_compute_orders')
    today_order_count = fields.Integer(compute='_compute_orders')

    total_revenue = fields.Float(compute='_compute_financials')
    avg_rating = fields.Float(compute='_compute_financials')
    last_order_date = fields.Date(compute='_compute_financials')

    @api.depends('district_ids')
    def _compute_counts(self):
        for record in self:
            record.district_count = len(record.district_ids)
            record.center_count = len(record.center_ids)
            record.technician_count = len(record.technician_ids)

    @api.depends('center_ids')
    def _compute_technicians(self):
        for record in self:
            techs = self.env['service.technician'].search([('center_id.state_id', '=', record.id)])
            record.technician_ids = techs

    @api.depends('center_ids', 'center_ids.order_ids')
    def _compute_orders(self):
        for record in self:
            orders = self.env['service.order'].search([('center_id.state_id', '=', record.id)])
            active_states = ['recordeived', 'diagnosed', 'in_progress']
            record.active_order_ids = orders.filtered(lambda o: o.state in active_states)
            record.active_order_count = len(record.active_order_ids)
            record.done_order_ids = orders.filtered(lambda o: o.state == 'done')
            record.done_order_count = len(record.done_order_ids)
            today = fields.Date.context_today(self)
            record.today_order_ids = orders.filtered(lambda o: o.order_date == today)
            record.today_order_count = len(record.today_order_ids)

    @api.depends('center_ids.payment_ids', 'center_ids.rating_ids', 'center_ids.order_ids')
    def _compute_financials(self):
        for record in self:
            payments = self.env['service.payment'].search([('center_id.state_id', '=', record.id), ('state', '=', 'confirmed')])
            record.total_revenue = sum(payments.mapped('amount'))
            ratings = self.env['service.rating'].search([('center_id.state_id', '=', record.id)])
            record.avg_rating = sum(ratings.mapped('score')) / len(ratings) if ratings else 0.0
            orders = self.env['service.order'].search([('center_id.state_id', '=', record.id)])
            record.last_order_date = max(orders.mapped('order_date')) if orders else False
