# -*- coding: utf-8 -*-
from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    '''
    This class used for inheriting res.config.settings model.
    added one field task_limit boolean field.
    '''
    _inherit = "res.config.settings"

    task_limit = fields.Boolean(string="Task Limit",
                                related="company_id.task_limit", readonly=False)
