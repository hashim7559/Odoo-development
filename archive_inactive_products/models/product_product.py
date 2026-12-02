# -*- coding: utf-8 -*-
from dateutil.relativedelta import relativedelta

from odoo import fields, models

class ProductProduct(models.Model):
    '''
    this class used for inherit the product.product model
    for adding extra cron data to product.product model
    '''
    _inherit = "product.product"

    def cron_check_active_status(self):
        '''
        this cron method is used for check whether the product have sale
        order in last three months if no -> the product is put archive.
        '''
        print('helloo')
        products = self.env['product.product'].search([('active', '=', True)])
        for product in products:
            last_third_month = fields.Datetime.today() - relativedelta(months=3)
            sale_order_lines = self.env['sale.order.line'].search([
                ('product_id', 'in', product.ids),
                ('write_date', '>=', last_third_month),
                ('order_id.state', '=', 'sale')])
            print(product.name,len(sale_order_lines))
            if not sale_order_lines:
                product.write({'active': False})
