from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class ServiceOrder(models.Model):
    _name = 'service.order'
    _description = 'Service Order'
    _record_name = 'name'

    name = fields.Char(string='Buyurtma raqami', required=True, copy=False, default=lambda self: 'New')
    center_id = fields.Many2one('service.center', string='Servis markazi', required=True)
    customer_id = fields.Many2one('service.customer', string='Mijoz')
    technician_id = fields.Many2one('service.technician', string='Usta')
    order_date = fields.Date(string='Buyurtma sanasi', default=fields.Date.context_today)
    state = fields.Selection([('draft','Draft'), ('recordeived','recordeived'), ('diagnosed','Diagnosed'), ('in_progress','In Progress'), ('done','Done'), ('cancelled','Cancelled')], default='draft', string='Holat')
    description = fields.Text(string='Tavsif (muammo/izoh)')
    line_ids = fields.One2many('service.order.line', 'order_id', string='Buyurtma qatorlari')

    labor_fee = fields.Float(string='Ish haqi (xizmat narxi)', default=0.0)
    discount_amount = fields.Float(string='Chegirma', default=0.0)

    payment_ids = fields.One2many('service.payment', 'order_id', string='To\'lovlar')
    payment_total = fields.Float(string='Jami to\'lov', compute='_compute_payments')
    balance_due = fields.Float(string='Qarz (qoldiq)', compute='_compute_payments')

    last_payment_date = fields.Date(compute='_compute_payments')

    rating_ids = fields.One2many('service.rating', 'order_id', string='Baholashlar')

    total_amount = fields.Float(string='Umumiy summa', compute='_compute_total_amount')

    is_warranty = fields.Boolean(string='Kafolat mavjud')
    warranty_days = fields.Integer(string='Kafolat (kun)', default=0)

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            seq = self.env['ir.sequence'].next_by_code('service.order') or '/'
            vals['name'] = seq
        record = super(ServiceOrder, self).create(vals)
        return record

    @api.depends('payment_ids', 'payment_ids.state', 'line_ids', 'labor_fee', 'discount_amount')
    def _compute_payments(self):
        for record in self:
            confirmed = record.payment_ids.filtered(lambda p: p.state == 'confirmed')
            record.payment_total = sum(confirmed.mapped('amount')) if confirmed else 0.0
            record.balance_due = record.total_amount - record.payment_total
            last = confirmed.sorted(key='payment_date')[-1] if confirmed else False
            record.last_payment_date = last.payment_date if last else False

    @api.depends('labor_fee', 'discount_amount', 'line_ids', 'line_ids.price_unit', 'line_ids.quantity')
    def _compute_total_amount(self):
        for record in self:
            parts_total = sum(record.line_ids.mapped(lambda l: l.price_unit * (l.quantity or 1)))
            record.total_amount = (record.labor_fee or 0.0) + parts_total - (record.discount_amount or 0.0)

    @api.constrains('technician_id')
    def _check_technician_capacity(self):
        for record in self:
            if record.technician_id and record.state in ('recordeived','diagnosed','in_progress'):
                active_count = self.env['service.order'].search_count([
                    ('technician_id', '=', record.technician_id.id),
                    ('state', 'in', ['recordeived','diagnosed','in_progress']),
                    ('id', '!=', record.id),
                ])
                if record.technician_id.capacity_per_day and (active_count + 1) > record.technician_id.capacity_per_day:
                    raise ValidationError(_('Ustani kunlik quvvati oshib ketadi.'))
