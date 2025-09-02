from odoo import models, fields, api

class ServiceCustomer(models.Model):
    _name = 'service.customer'
    _description = 'Customer'

    name = fields.Char(string='Mijoz F.I.O / Tashkilot nomi', required=True)
    code = fields.Char(string='Mijoz kodi')
    phone = fields.Char(string='Telefon')
    mobile = fields.Char(string='Qo\'shimcha telefon')
    email = fields.Char(string='Elektron pochta')
    address = fields.Char(string='Manzil')

    order_ids = fields.One2many('service.order', 'customer_id', string='Buyurtmalar')
    payment_ids = fields.One2many('service.payment', 'customer_id', string='To\'lovlar')
    rating_ids = fields.One2many('service.rating', 'customer_id', string='Baholar')

    center_ids = fields.Many2many('service.center', string='Servis markazlari', compute='_compute_centers')

    order_count = fields.Integer(compute='_compute_orders')
    active_order_ids = fields.One2many('service.order', string='Faol buyurtmalar', compute='_compute_orders')
    active_order_count = fields.Integer(compute='_compute_orders')
    done_order_ids = fields.One2many('service.order', string='Yakunlangan buyurtmalar', compute='_compute_orders')
    done_order_count = fields.Integer(compute='_compute_orders')
    today_order_ids = fields.One2many('service.order', string='Bugungi buyurtmalar', compute='_compute_orders')
    today_order_count = fields.Integer(compute='_compute_orders')

    total_payment = fields.Float(compute='_compute_financials')
    balance_due = fields.Float(compute='_compute_financials')
    avg_rating = fields.Float(compute='_compute_financials')
    last_order_date = fields.Date(compute='_compute_financials')
    last_payment_date = fields.Date(compute='_compute_financials')

    @api.depends('order_ids')
    def _compute_centers(self):
        for record in self:
            centers = self.env['service.center']
            for order in record.order_ids:
                if order.center_id:
                    centers |= order.center_id
            record.center_ids = centers

    @api.depends('order_ids', 'order_ids.state', 'order_ids.order_date')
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

    @api.depends('payment_ids', 'order_ids', 'rating_ids')
    def _compute_financials(self):
        for record in self:
            confirmed_payments = record.payment_ids.filtered(lambda p: p.state == 'confirmed')
            record.total_payment = sum(confirmed_payments.mapped('amount'))
            record.balance_due = sum(record.order_ids.mapped('total_amount')) - record.total_payment
            record.avg_rating = (sum(record.rating_ids.mapped('score')) / len(record.rating_ids)) if record.rating_ids else 0.0
            orders = record.order_ids
            record.last_order_date = max(orders.mapped('order_date')) if orders else False
            record.last_payment_date = max(record.payment_ids.mapped('payment_date')) if record.payment_ids else False
