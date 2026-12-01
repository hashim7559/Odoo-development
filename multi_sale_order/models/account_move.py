
from odoo import api,models, fields, Command

class AccountMove(models.Model):
    _inherit = 'account.move'
    #@todo:- When the partner is chosed then only visible the related sale order
    related_sale_order_id = fields.Many2many('sale.order',
                                            domain=[('invoice_status', '=',
                                                     'to invoice')],
                                            )

    related_ids = fields.Many2many(
        'sale.order',
        'related_sale_order_rel',
        'id1',
        'id2'
    )

    def create(self,vals_dict):
        res = super().create(vals_dict)
        if res.related_sale_order_id:
            self.demo(res)
        return res

    def write(self,vals_list):
        result = super().write(vals_list)
        if 'related_sale_order_id' in vals_list:
           self.demo(self)
        return result

    def demo(self,asd):
        related_sale_orders = asd.related_sale_order_id.ids
        asd.related_ids = related_sale_orders
        sale_lines = self.env['sale.order.line'].search(
            [('order_id', 'in', related_sale_orders)])
        print(1212, sale_lines)
        asd.invoice_line_ids = [Command.clear()]
        for line in sale_lines:
            asd.write({

                'invoice_line_ids': [
                    Command.create({
                        'move_id': 'out_invoice',
                        'name': line.name,
                        'product_id': line.product_id.id,
                        'quantity': line.product_uom_qty,
                        'price_unit': line.price_unit,

                    })
                ]
            })
            for invoice_line in asd.invoice_line_ids:
                line.write({
                    'qty_invoiced': invoice_line.quantity
                })


    def _compute_origin_so_count(self):
        result = super()._compute_origin_so_count()
        self.sale_order_count = len(self.related_ids)
        return result

    # @todo:- check why the sale order smart tab not comes
    def action_view_source_sale_orders(self):
        result = super().action_view_source_sale_orders()
        source_orders = self.related_ids.ids
        return result



