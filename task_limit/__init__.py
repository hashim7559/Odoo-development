# -*- coding: utf-8 -*-
from.import models


def configure_company_settings(env):
    '''
    This function configures the company task_limit settings for the Saudi
    Arabia company's if -> country= Saudi enable the task limit.
    '''
    company = env['res.company'].search([])
    saudi = env['res.country'].search([('code', '=', 'SA')])
    for record in company:
        if record.country_id.id == saudi.id:
            record.write({'task_limit': True})
