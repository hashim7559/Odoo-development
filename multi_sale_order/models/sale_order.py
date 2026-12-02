# -*- coding: utf-8 -*-
from odoo import models

class SaleOrder(models.Model):
    '''inherit sale_order  for inherit the _get_invoiced function'''
    _inherit = "sale.order"

    def _get_invoiced(self):
        result = super()._get_invoiced()
        invoices = self.env['account.move'].search([('related_sale_order_id', 'in', self.id)])
        if invoices:
            self.invoice_count=self.invoice_count + len(invoices)
            self.invoice_ids = self.invoice_ids + invoices
        return result
