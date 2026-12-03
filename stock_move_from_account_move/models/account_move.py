# -*- coding: utf-8 -*-
from odoo import fields, models, api
class AccountMove(models.Model):
    _inherit = "account.move"

    source_location_id = fields.Many2one('stock.location',
                                         string="Source Location")



    def action_post(self):
        print('hello')
        for record in self.invoice_line_ids:
            asd = self.env['stock.picking'].create({
                'name': self.name,
                'product_id': record.product_id.id,
                'location_id': self.source_location_id.id,
                'location_dest_id': self.partner_id.property_stock_customer.id,
                'quantity': record.product_uom_qty,
            })
            print(asd)
        return super().action_post()