from odoo import models, fields,api

class ServiceCenter(models.Model):
    _name = "service.center"
    _description = "Service Center"

    name = fields.Char(string="Center Name", required=True)
    code = fields.Char(string='Service Code')
    is_active = fields.Char(string="Is Active", default=False)
    address = fields.Char(string='Address')
    latitude = fields.Float(string='Kenglik')
    longitude = fields.Float(string='Uzunlik')
    phone = fields.Char(string='Telefon')
    email = fields.Char(string='Email')
    manager_name = fields.Char(string="Mas'ul shaxs")
    capacity_per_day = fields.Integer(string='Kunlik quvvat ')

    rating_ids = fields.Many2one("service.order.rating")
    payment_ids = fields.One2many("service.payment", "center_ids", string="Payments")
    order_ids = fields.Many2one("service.order","center_ids")
    country_id = fields.Many2one("service.country", string='Country')
    district_ids = fields.Many2one("service.district", string='District')
    technician_ids = fields.One2many("service.technician","center_ids")
    state_id = fields.One2many("service.state","center_ids")
    customer_ids = fields.Many2one("service.customer")
    technician_count = fields.Integer(compute="_compute_technician_count",store=True)

    @api.depends("technician_ids")
    def _compute_technician_count(self):
        for record in self:
            record.technician_count = len(record.technician_ids)

    def _compute_active_order_ids(self):
        for record in self:
            active_orders = self.env["service.order"].search(
                [("center_id", "=", record.id), ("state", "in", ["received", "diagnosed", "in_progress"])])
            active_order_ids = active_orders.ids
            record.active_order_ids = [Command.set(active_order_ids)]

    active_order_count = fields.Integer(compute="_compute_active_order_count",store=True)
    @api.depends("order_ids")
    def _compute_active_order_count(self):
        for record in self:
            record.active_order_count  =len(record.order_ids)











