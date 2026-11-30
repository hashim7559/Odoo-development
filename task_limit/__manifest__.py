# -*- coding: utf-8 -*-
{
    'name': 'Task limit',
    'application': True,
    'installable': True,
    'sequence': 10,
    'depends':[
        'base',
        'contacts',
        'project'
    ],
    'post_init_hook':'configure_company_settings',
    'data': [
        'view/res_user_views.xml',
        'view/res_config_settings_views.xml'
    ]
}
