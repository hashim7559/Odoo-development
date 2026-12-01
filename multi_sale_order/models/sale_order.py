# -*- coding: utf-8 -*-
from odoo import fields, models, api, Command

class SaleOrder(models.Model):
    _inherit = "sale.order"

    def _get_invoiced(self):
        result = super()._get_invoiced()
        invoices = self.env['account.move'].search([('related_ids', 'in', self.id)])
        self.invoice_count=len(invoices)
        self.invoice_ids = invoices
        return result