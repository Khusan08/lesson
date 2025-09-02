from odoo import models, fields, api

class ServiceTechnician(models.Model):
    _name = 'service.technician'
    _description = 'Technician'

    name = fields.Char(string='Usta F.I.O', required=True)
    code = fields.Char(string='Usta kodi')
    is_active = fields.Boolean(string='Faol usta', default=True)

    center_id = fields.Many2one('service.center', string='Servis markazi')
    # for convenience
    country_id = fields.Many2one('service.country', string='Davlat', related='center_id.country_id', store=True)
    state_id = fields.Many2one('service.state', string='Viloyat', related='center_id.state_id', store=True)
    district_id = fields.Many2one('service.district', string='Tuman', related='center_id.district_id', store=True)

    phone = fields.Char(string='Telefon')
    email = fields.Char(string='Elektron pochta')
    specialty = fields.Text(string='Mutaxassislik tavsifi')
    hire_date = fields.Date(string='Ishga kirgan sana')
    capacity_per_day = fields.Integer(string='Kunlik quvvat (buyurtma)', default=5)

    order_ids = fields.One2many('service.order', 'technician_id', string='Biriktirilgan buyurtmalar')

    order_count = fields.Integer(compute='_compute_orders')
    active_order_ids = fields.One2many('service.order', string='Faol buyurtmalar', compute='_compute_orders')
    active_order_count = fields.Integer(compute='_compute_orders')
    done_order_ids = fields.One2many('service.order', string='Yakunlangan buyurtmalar', compute='_compute_orders')
    done_order_count = fields.Integer(compute='_compute_orders')
    today_order_ids = fields.One2many('service.order', string='Bugungi buyurtmalar', compute='_compute_orders')
    today_order_count = fields.Integer(compute='_compute_orders')

    utilization_rate = fields.Float(string='Bandlik foizi (%)', compute='_compute_orders')
    avg_rating = fields.Float(compute='_compute_financials')
    total_revenue = fields.Float(compute='_compute_financials')
    last_order_date = fields.Date(compute='_compute_financials')

    is_busy = fields.Boolean(compute='_compute_is_busy')

    @api.depends('order_ids', 'order_ids.state', 'order_ids.order_date', 'capacity_per_day')
    def _compute_orders(self):
        for record in self:
            orders = record.order_ids
            record.order_count = len(orders)
            active_states = ['recordeived', 'diagnosed', 'in_progress']
            record.active_order_ids = orders.filtered(lambda o: o.state in active_states)
            record.active_order_count = len(record.active_order_ids)
            record.done_order_ids = orders.filtered(lambda o: o.state == 'done')
            record.done_order_count = len(record.done_order_ids)
            today = fields.Date.context_today(self)
            record.today_order_ids = orders.filtered(lambda o: o.order_date == today)
            record.today_order_count = len(record.today_order_ids)
            record.utilization_rate = (record.active_order_count / record.capacity_per_day * 100.0) if record.capacity_per_day else 0.0

    @api.depends('order_ids.payment_ids', 'order_ids.rating_ids', 'order_ids.order_date')
    def _compute_financials(self):
        for record in self:
            payments = self.env['service.payment'].search([('order_id.technician_id', '=', record.id), ('state', '=', 'confirmed')])
            record.total_revenue = sum(payments.mapped('amount')) if payments else 0.0
            ratings = self.env['service.rating'].search([('technician_id', '=', record.id)])
            record.avg_rating = (sum(ratings.mapped('score')) / len(ratings)) if ratings else 0.0
            orders = self.env['service.order'].search([('technician_id', '=', record.id)])
            record.last_order_date = max(orders.mapped('order_date')) if orders else False

    @api.depends('active_order_count', 'capacity_per_day')
    def _compute_is_busy(self):
        for record in self:
            record.is_busy = bool(record.capacity_per_day and record.active_order_count >= record.capacity_per_day)
