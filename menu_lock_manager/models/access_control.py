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
from odoo import fields, models


class AccessControl(models.Model):
    """Inverse model for one to many field of the model res users"""
    _name = 'access.control'
    _description = 'Menus and Corresponding Access Codes for multiple lock conditions'

    menu_item_id = fields.Many2one('ir.ui.menu', string="Menu Items",
                                   help='Select the menus to secure',
                                   domain="[('parent_id','=',False)]")
    access_code = fields.Char(string='Access Code',
                              help='Lock Code')
    user_ref = fields.Many2one('res.users', string='User',
                               help='To configure res user')