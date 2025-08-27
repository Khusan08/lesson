from odoo import models, fields,api

class ServiceDistrict(models.Model):
    _name = "service.district"
    _description = "Service District"

    state_ids = fields.Many2one("service.state","district_ids")
    country_id = fields.Many2one("service.country")
    center_ids = fields.One2many("service.center","district_ids")
    technician_ids = fields.One2many("service.technician","district_ids")


    name = fields.Char(string="District name")
    code = fields.Integer(string="District code")
    is_active = fields.Boolean(string="Active district", default=False)
    population = fields.Integer(string="Aholi soni ")
    area_km2 = fields.Float(string="Area")
    latitude = fields.Float(string='Kenglik')
    longitude = fields.Float(string='Uzunlik')

    technician_count = fields.Integer(compute="_compute_technician_count",store=True)
    @api.depends("technician_ids")
    def _compute_technician_count(self):
        for record in self:
            record.technician_count = len(record.technician_ids)


