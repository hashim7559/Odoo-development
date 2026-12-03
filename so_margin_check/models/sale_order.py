# -*- coding: utf-8 -*-
from markupsafe import Markup
from odoo import fields, models,api,_

class SaleOrder(models.Model):
    '''
    this class describe the sale order in so_margin_check
    fields:- warning
    inherit the action confirm button and add some more facility also.
    '''
    _inherit = "sale.order"

    warning = fields.Boolean()

    @api.onchange('order_line')
    def onchange_line(self):
        '''
            this onchange will be used to check whether the sale order line product
            margin to miminum_margin_percent of the product category.
            if all the sale order line product is ok -> warning - False else True
        '''
        count = 0
        for line in self.order_line:
            margin_percent = ((line.price_unit - line.product_id.standard_price)
                              / line.price_unit) * 100
            if margin_percent >= line.product_id.categ_id.minimum_margin_percent:
                count += 1

            if count == len(self.order_line):
                self.warning = False
            else:
                self.warning = True


    def action_confirm(self):
        '''
        this method is inherited if  group = sales.administrator-> ignore all
        run normal else ->check all the sale order line product margin with
        minimum_margin_percent of the product category if all are done ->
        work normal else added to chatter witch product as low margin and
        also restricted action confirm.

        '''
        temp = False
        product= {}
        count = 0
        if not self.env.user.has_group('sales_team.group_sale_manager'):
            for line in self.order_line:
                margin_percent = ((line.price_unit - line.product_id.standard_price)
                                  / line.price_unit) * 100
                if margin_percent >= line.product_id.categ_id.minimum_margin_percent:
                    count += 1
                else:
                    product[line.product_id.name] = str(round(margin_percent,2))
            if count == len(self.order_line):
                temp = True
            else:
                message = Markup()
                for line in product:
                    message= message + Markup("<p>%(product)s <br> %(margin)s<p>") % {
                        'product': _("The product: %s", line),
                        'margin': _("margin: %s", product[line])

                    }
                self.message_post(body=_(message))
                self.warning = True
        else:
            temp = True
        if temp:
            self.warning = False
            return super().action_confirm()
