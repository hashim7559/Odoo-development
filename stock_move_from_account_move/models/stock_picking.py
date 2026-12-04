# -*- coding: utf-8 -*-
from odoo import api, fields, models

class StockPicking(models.Model):
    '''
    this class used to inherit the stock picking model and add the invoice_id
    related fields
    '''
    _inherit = "stock.picking"

    invoice_id= fields.Many2one('account.move')
