# -*- coding: utf-8 -*-
from odoo import fields, models

class ProductCategory(models.Model):
    '''
    this class used to inherit sale.order to add the minimum_margin_percent
    float filed.
    '''
    _inherit = "product.category"

    minimum_margin_percent = fields.Float(default= 15.00)
