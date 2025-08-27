from odoo import models, fields,api

class ServiceState(models.Model):
    _name = "service.state"
    _description = "Service State"


    name = fields.Char(string="State name")
    code = fields.Integer(string="State code")
    is_active = fields.Boolean(string="Active state", default=False)
    population = fields.Integer(string="Aholi soni ")
    area_km2 = fields.Float(string="Area")
    latitude = fields.Float(string='Kenglik')
    longitude = fields.Float(string='Uzunlik')

    country_id = fields.Many2one('service.country', string='Country')
    district_ids = fields.One2many('service.district', 'state_ids', string='Districts')
    center_ids = fields.Many2one("service.center")
    technician_ids = fields.One2many("service.technician","state_ids")


    district_count = fields.Integer(compute="_compute_district_count",store=True)
    @api.depends("district_ids")
    def _compute_district_count(self):
        for record in self:
            record.district_count = len(record.district_ids)


    center_count = fields.Integer(compute="_compute_center_count")
    @api.depends("center_ids")
    def _compute_center_count(self):
        for record in self:
            record.center_count = len(record.center_ids)


    technician_count = fields.Integer(compute="_compute_technician_count",store=True)
    @api.depends("technician_ids")
    def _compute_technician_count(self):
        for record in self:
            record.technician_count = len(record.technician_ids)






