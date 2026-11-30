# -*- coding: utf-8 -*-
from odoo import api, models
from odoo.exceptions import UserError

class ProjectTask(models.Model):
    '''
    This class represent a project task used for adding the extra constrains to
    the project task.
    '''
    _inherit = "project.task"

    @api.constrains("user_ids")
    def _check_user_ids(self):
        task_limit_settings= self.env.company.task_limit
        print(task_limit_settings)
        if task_limit_settings:
            opentask = self.env["project.task"].search([("is_closed", "=", False)])
            for users in self.user_ids:
                task = opentask.filtered(lambda task: users in task.user_ids)
                print(task)
                print(f'{len(task)}>{users.task_limit}')
                if len(task) > users.task_limit:
                    raise UserError(f'task limit of {users.name} has been reached!\n'
                                    f'limit is {users.task_limit}.')
