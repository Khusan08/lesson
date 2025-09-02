from odoo import models, fields, api

class ServiceCenter(models.Model):
    _name = 'service.center'
    _description = 'Service Center'

    name = fields.Char(string='Servis markazi nomi', required=True)
    code = fields.Char(string='Markaz kodi')
    is_active = fields.Boolean(string='Faol markaz', default=True)

    country_id = fields.Many2one('service.country', string='Davlat')
    state_id = fields.Many2one('service.state', string='Viloyat')
    district_id = fields.Many2one('service.district', string='Tuman')

    address = fields.Char(string='Manzil')
    latitude = fields.Float(string='Kenglik (latitude)')
    longitude = fields.Float(string='Uzunlik (longitude)')
    phone = fields.Char(string='Telefon')
    email = fields.Char(string='Elektron pochta')
    manager_name = fields.Char(string='Mas\'ul shaxs')

    capacity_per_day = fields.Integer(string='Kunlik quvvat (buyurtma)', default=10)

    order_ids = fields.One2many('service.order', 'center_id', string='Buyurtmalar')
    payment_ids = fields.One2many('service.payment', 'center_id', string='To\'lovlar')
    rating_ids = fields.One2many('service.rating', 'center_id', string='Baholar')
    technician_ids = fields.One2many('service.technician', 'center_id', string='Ustalar')

    technician_count = fields.Integer(compute='_compute_stats')
    active_order_ids = fields.One2many('service.order', string='Faol buyurtmalar', compute='_compute_stats')
    active_order_count = fields.Integer(compute='_compute_stats')
    done_order_ids = fields.One2many('service.order', string='Yakunlangan buyurtmalar', compute='_compute_stats')
    done_order_count = fields.Integer(compute='_compute_stats')
    today_order_ids = fields.One2many('service.order', string='Bugungi buyurtmalar', compute='_compute_stats')
    today_order_count = fields.Integer(compute='_compute_stats')

    total_revenue = fields.Float(compute='_compute_stats')
    avg_rating = fields.Float(compute='_compute_stats')
    utilization_rate = fields.Float(string='Bandlik foizi (%)', compute='_compute_stats')
    last_order_date = fields.Date(compute='_compute_stats')

    @api.depends('technician_ids', 'order_ids', 'order_ids.state', 'order_ids.order_date', 'payment_ids', 'rating_ids', 'capacity_per_day')
    def _compute_stats(self):
        for record in self:
            recordord.technician_count = len(record.technician_ids)
            orders = record.order_ids
            active_states = ['recordeived', 'diagnosed', 'in_progress']
            record.active_order_ids = orders.filtered(lambda o: o.state in active_states)
            record.active_order_count = len(record.active_order_ids)
            record.done_order_ids = orders.filtered(lambda o: o.state == 'done')
            record.done_order_count = len(record.done_order_ids)
            today = fields.Date.context_today(self)
            record.today_order_ids = orders.filtered(lambda o: o.order_date == today)
            record.today_order_count = len(record.today_order_ids)

            payments = record.payment_ids.filtered(lambda p: p.state == 'confirmed')
            record.total_revenue = sum(payments.mapped('amount')) if payments else 0.0

            ratings = record.rating_ids
            record.avg_rating = sum(ratings.mapped('score')) / len(ratings) if ratings else 0.0

            if record.capacity_per_day:
                record.utilization_rate = (record.active_order_count / record.capacity_per_day) * 100.0
            else:
                record.utilization_rate = 0.0

            record.last_order_date = max(orders.mapped('order_date')) if orders else False
