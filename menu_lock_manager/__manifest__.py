# -*- coding: utf-8 -*-
#############################################################################
#
#    Dropex Softwares
#    Copyright (C) 2026 Dropex Softwares.
#
#    Author: Dropex Software
#    License: AGPL-3.0
#
#############################################################################
{
    'name': 'User-Wise Menu Lock Manager',
    'version': '18.0.1.0.0',
    'summary': """Secure Odoo menu items by controlling user-wise access permissions and restricting unauthorized menu
                access.""",
    'description': """User can choose the menus and set the access code for securing
                    them""",
    'category': 'Extra Tools',
    'author': 'Dropex Software',
    'company': 'Dropex Software',
    'maintainer': 'Dropex Software',
    'website': '',
    'depends': ['web', 'contacts'],
    'license': 'AGPL-3',
    'images': ['static/description/banner.png'],
    'data': [
            'security/ir.model.access.csv',
            'views/user_access_views.xml',
        ],
    'assets': {
        'web.assets_backend': [
            'menu_lock_manager/static/src/js/access_action.js',
            'menu_lock_manager/static/src/xml/access_lock.xml',
            'menu_lock_manager/static/src/xml/navbar.xml',
            'menu_lock_manager/static/src/css/access_lock.css',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}
