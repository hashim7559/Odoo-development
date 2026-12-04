# -*- coding: utf-8 -*-
from odoo import fields, models, Command,_
class AccountMove(models.Model):
    '''
    this class used for inherit account move
    added fields:
    picking_type_id
    source_location_id
    delivery_count
    return_count
    '''
    _inherit = "account.move"

    def _default_picking_type_id(self):
        picking_type = self.env['stock.picking.type'].search([
            ('code', '=', 'outgoing'),
            ('company_id', '=', self.env.company.id)])
        return picking_type[:1]

    picking_type_id = fields.Many2one('stock.picking.type',
                                      'Operation Type',
                                      default=_default_picking_type_id)
    source_location_id = fields.Many2one('stock.location',
                                         string="Source Location",
                         related='picking_type_id.default_location_src_id',)
    delivery_count=fields.Integer(compute='_compute_delivery_count')

    return_count = fields.Integer()


    def _compute_delivery_count(self):
        if self.state == 'posted':
            stock_picking = self.env['stock.picking'].search([
                ('origin', '=', self.name)])
            self.delivery_count = len(stock_picking)
        else:
            self.delivery_count = 0

    def action_post(self):
        '''
        this function is inherited from account move and added some more
        validations based on out_invoice and out_refund create delivery
        based on invoice and its return also
        '''
        result = super().action_post()
        print('hello')
        if self.move_type == 'out_invoice':
            values = []
            for record in self.invoice_line_ids:
                print(record.product_id.type)
                print(record.product_id.store_by)
                if (record.product_id.type == 'consu' and
                        record.product_id.store_by != 'untracked'):
                    values.append({
                        'product_id':record.product_id.id,
                        'product_uom_qty':record.quantity,
                    })
            print(values)
            self.env['stock.picking'].create({
                'invoice_id': self.id,
                'origin': self.name,
                'partner_id': self.partner_id.id,
                'move_type': 'direct',
                'location_id': self.source_location_id.id,
                'location_dest_id': self.partner_id.property_stock_customer.id,
                'picking_type_id': self.picking_type_id.id,
                'move_ids':[Command.create(val) for val in values],
            })
        elif self.move_type == 'out_refund':
            name = self.ref.split()[-1]
            stock_picking = self.env['stock.picking'].search([
                                            ('origin', '=', name)])
            print(stock_picking)
            if stock_picking and stock_picking.state =='done':
                returns = stock_picking.action_return()
                print(returns['res_id'])
                stock_picking_return = self.env['stock.picking'].browse(
                                                returns['res_id'])
                values = []
                for record in self.invoice_line_ids:
                    if (record.product_id.type == 'consu' and
                            record.product_id.store_by != 'untracked'):
                        values.append({
                            'product_id': record.product_id.id,
                            'product_uom_qty': record.quantity,
                        })
                print(values)
                stock_picking_return.write({
                    'move_ids':[Command.clear()]
                })
                stock_picking_return.write({
                    'invoice_id': self.id,
                    'move_ids': [Command.create(val) for val in values]
                })
                self.return_count = len(stock_picking_return)
        return result

    def action_view_delivery(self):
        '''
        this is a action button created in account move used to view the delivery
        smart tab
        '''
        return {
            "name": _("Deliveryy"),
            "type": "ir.actions.act_window",
            "res_model": "stock.picking",
            "views": [[False, "list"], [False, "form"]],
            "domain":[('invoice_id','=',self.id),]
        }

    def action_view_return(self):
        '''
        this is a action button created in account move used to view the
        delivery return smart tab
        '''
        # action = self.env["ir.actions.act_window"]._for_xml_id(
        #     "stock.action_picking_tree_outgoing")
        # action['domain'] = [('invoice_id', '=', self.id),]

        return {
            "name": _("Return's"),
            "type": "ir.actions.act_window",
            "res_model": "stock.picking",
            "views": [[False, "list"], [False, "form"]],
            "domain":[('invoice_id','=',self.id),]
        }
