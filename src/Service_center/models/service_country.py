from odoo import models, fields,api

class ServiceCountry(models.Model):
    _name = "service.country"
    _description = "Service Country"


    name = fields.Char(string="Country name")
    code = fields.Integer(string='Country code')
    phone_code = fields.Char(string='Phone code')
    is_active_country = fields.Boolean(string="Active country", default=False, oldname="is_active_country")
    state_ids = fields.One2many("service.state","country_id")
    district_ids = fields.One2many("service.district","country_id")
    center_ids = fields.One2many("service.center","country_id")
    technician_ids = fields.One2many("service.technician","country_id")
    order_ids = fields.One2many("service.order","country_id")

    state_count= fields.Integer(compute="_compute_state_count", store=True)
    @api.depends("state_ids")
    def _compute_state_count(self):
        for record in self:
            record.state_count = len(record.state_ids)

    technician_count = fields.Integer(compute="_compute_technician_count",store=True)
    @api.depends("technician_ids")
    def _compute_technician_count(self):
        for record in self:
            record.technician_count = len(record.technician_ids)

    center_count = fields.Integer(compute="_compute_center_count",string="Markazlar soni", store=True)

    @api.depends("center_ids")
    def _compute_center_count(self):
        for record in self:
            record.center_count = len(record.center_ids)

    @api.depends("order_ids")
    def _compute_active_order_ids(self):
        for record in self:
            active_orders = self.env["service.order"].search([("country_id", "=", record.id), ("state", "in", ["received", "diagnosed", "in_progress"])])
            active_order_ids = active_orders.ids

            record.active_order_ids = [
                Command.set(active_order_ids)
            ]

    active_order_count = fields.Integer(compute="_compute_active_order_count",string="Aktiv buyurtmalar soni",store=True)
    @api.depends("order_ids")
    def _compute_active_order_count(self):
        for record in self:
            record.active_order_count = len(record.order_ids)


    @api.depends("order_ids")
    def _compute_done_order_ids(self):
        for record in self:
            done_orders = self.env["service.order"].search(
                [("country_id", "=", record.id), ("state", "in", ["done"])])
            done_order_ids = done_orders.ids

            record.done_order_ids = [
                Command.set(done_order_ids)
            ]

    done_order_count = fields.Integer(compute="_compute_done_order_count", string="Yakunlangan buyurtmalar soni", store=True)

    @api.depends('order_ids.state')
    def _compute_done_order_count(self):
        for rec in self:
            rec.done_order_count = len(rec.order_ids.filtered(lambda o: o.state == 'done'))
