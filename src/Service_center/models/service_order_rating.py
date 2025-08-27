from odoo import models, fields, api


class ServiceOrderRating(models.Model):
    _name = "service.order.rating"
    _description = "Service Order Rating"


    center_ids = fields.One2many("service.center","rating_ids")