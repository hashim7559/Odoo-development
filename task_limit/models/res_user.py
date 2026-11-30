# -*- coding: utf-8 -*-
from odoo  import fields, models

class ResUser(models.Model):
    '''this class represent a user for adding the task_limit field into res
    users.'''
    _inherit = "res.users"


    task_limit =fields.Integer(string="Task open limit")
