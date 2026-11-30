# -*- coding: utf-8 -*-
from odoo import fields, models


class ResCompany(models.Model):
    '''
    this class for inheriting res.company model added task_limit boolean field
    and re-configure create function.
    '''

    _inherit = "res.company"

    task_limit = fields.Boolean(string="Task Limit")

    def create(self, vals_list):
        '''
        this function for re-writing the create function of res.company model.
        added one more conditional exicution if country-> Saudi set
        task_limit as enabled in settings.
        '''
        res = super().create(vals_list)
        print(res)
        print(res.country_id)
        saudi = self.env['res.country'].search([('code', '=', 'SA')])
        print(saudi)
        if res.country_id.id == saudi.id:
            res.write({'task_limit': True})
            print(res.task_limit)
        else:
            res.write({'task_limit': False})
            print(res.task_limit)
        return res
