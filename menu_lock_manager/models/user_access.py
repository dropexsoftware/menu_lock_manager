# -*- coding: utf-8 -*-
#############################################################################
#
#    AI Apps Solutions
#
#    Copyright (C) 2026-TODAY AI Apps(<https://aiapps.example.com>).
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
from odoo import api, fields, models, SUPERUSER_ID


class UserAccessSetup(models.Model):
    """Inherited the res_users model for adding the fields for access control setup."""
    _inherit = 'res.users'

    lock_mode = fields.Selection(
        [('single_code', 'Single Access Code'),
         ('multi_code', 'Multi Access Code')],
        string='Menu Access Code Type',
        help='Type of Menu Access Code')
    entry_code = fields.Char(string='Access Code', help='Access Code')
    locked_menu_items = fields.Many2many('ir.ui.menu', string="Menus to secure",
                                         domain="[('parent_id','=',False)]",
                                         help='Select the menus to secure')
    multi_lock_entries = fields.One2many('access.control', 'user_ref',
                                         string='Multi secure menus',
                                         help='Multi secure menus and code')
    locked_models = fields.Many2many('ir.model', string='Models to secure')

    @api.model
    def fetch_lock_info(self, args, action=False, action_type=False):
        """Method to returning values though args"""
        user = self.env['res.users'].browse(args)
        restricted_models = False
        if action_type == 'ir.actions.act_window':
            action = self.env['ir.actions.act_window'].with_user(
                SUPERUSER_ID).browse(int(action))
            if action.res_model in user.locked_models.mapped('model'):
                restricted_models = True
            else:
                restricted_models = False
        return {
            'multi_lock_entries': [{
                'id': entry.menu_item_id.id,
                'code': entry.access_code
            } for entry in user.multi_lock_entries],
            'restricted_menu_ids': user.locked_menu_items.ids,
            'lock_mode': user.lock_mode,
            'restricted_models': restricted_models,
            'entry_code': user.entry_code
        }

    @api.onchange('locked_menu_items')
    def _onchange_locked_menu_items(self):
        """Method to add fields from single code option to one-to-many of
         multi code with same code in onchange of the field"""
        if self.lock_mode == 'single_code':
            new_lines = [(5, 0, 0)]
            for rec in self.locked_menu_items:
                new_lines.append(
                    (0, 0, {'menu_item_id': rec._origin.id,
                            'access_code': self.entry_code,
                            }))
            self.write({'multi_lock_entries': new_lines})

    @api.onchange('multi_lock_entries')
    def _onchange_multi_lock_entries(self):
        """To update 'locked_menu_items' while changing the One2many menus list"""
        self.locked_menu_items = [fields.Command.set((
            self.multi_lock_entries.mapped('menu_item_id').ids))]