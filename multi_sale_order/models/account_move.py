# -*- coding: utf-8 -*-
from odoo import api,models, fields, Command

class AccountMove(models.Model):
    '''
    this class is used for inherit account.move model
    add fields:- related_sale_order_id
    '''
    _inherit = 'account.move'
    related_sale_order_id = fields.Many2many('sale.order')



    def _compute_origin_so_count(self):
        result = super()._compute_origin_so_count()
        if self.related_sale_order_id:
            self.sale_order_count = len(self.related_sale_order_id)
        return result

    def create(self,vals_dict):
        '''
        inherit the create function check they have value in related_sale_order_id
        -> call link_sale_order function.
        '''
        res = super().create(vals_dict)
        if res.related_sale_order_id:
            self.link_sale_order(res)
        return res

    def write(self,vals_list):
        '''
        inherit the write function check they have value in
        related_sale_order_id in vals_list -> call link_sale_order function.
        '''
        if 'related_sale_order_id' in vals_list:
            old_value=self.related_sale_order_id.ids
        result = super().write(vals_list)
        if 'related_sale_order_id' in vals_list:
            new=self
            self.link_sale_order(new,old_value)
        return result

    def link_sale_order(self,value,old_value=None):
        '''
        this function link the invoice's to all related sale orders.
        param: value-it contain self or res when call by create function.
            clear all invoice line search from sale.order.line all invoice
            line that related to related_sale_order. add invoice_line_ids
            based on lines
        '''
        related_sale_orders = value.related_sale_order_id.ids
        sale_lines = self.env['sale.order.line'].search(
            [('order_id', 'in', related_sale_orders)])
        value.invoice_line_ids = [Command.clear()]
        for line in sale_lines:
            value.write({
                'invoice_line_ids': [
                    Command.create({
                        'move_id': 'out_invoice',
                        'name': line.name,
                        'product_id': line.product_id.id,
                        'quantity':line.product_uom_qty - line.qty_invoiced
                                    if line.qty_invoiced
                                    else line.product_uom_qty,
                        'price_unit': line.price_unit,

                    })
                ]
            })
            for invoice_line in value.invoice_line_ids:
                line.write({
                    'qty_invoiced': line.qty_invoiced + invoice_line.quantity
                })
            if old_value:
                old_sale_order = self.env['sale.order'].search(
                    [('id', 'in', old_value)])
                if len(old_sale_order) > len(value.related_sale_order_id):
                    for i in old_sale_order:
                        if i not in value.related_sale_order_id:
                            i.order_line.write({
                                'qty_invoiced': 0
                            })



    def action_view_source_sale_orders(self):
        '''
        inherit the action view source sale orders check whether
        self.related_sale_order_id -> create new result and return result
        else -> return super().action_view_source_sale_orders().
        '''
        if self.related_sale_order_id:
            result = self.env["ir.actions.act_window"]._for_xml_id("sale.action_orders")
            result["domain"] = [("id", "in", self.related_sale_order_id.ids)]
            return result
        else:
            return super().action_view_source_sale_orders()
