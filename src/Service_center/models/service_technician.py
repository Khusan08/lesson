from odoo import models, fields, api


class ServiceTechnician(models.Model):
    _name = "service.technician"
    _description = "Service Technician"

    name = fields.Char(string="Technician Name", required=True)
    code = fields.Char(string='Technician Code')
    is_active = fields.Boolean(string="Is Active", default=False)
    center_id = fields.Char(string="Center id")
    phone = fields.Integer(string='Telefon')
    email = fields.Char(string='Email')
    specialty = fields.Char(string='Specialty')
    hire_date = fields.Date(string="Hire date")
    capacity_per_day = fields.Integer(string='Kunlik quvvat ')

    country_id = fields.Many2one("service.country")
    center_ids = fields.Many2one("service.center")
    state_ids= fields.Many2one("service.state")
    district_ids = fields.Many2one("service.district")
    order_ids = fields.One2many('service.order', 'technician_ids', string='Orders')
    order_count = fields.Integer(compute="compute_order_count",store=True)

    @api.depends("order_ids")
    def _compute_order_count(self):
        for record in self:
            record.order_count = len(record.order_ids)
