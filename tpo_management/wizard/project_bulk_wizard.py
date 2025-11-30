# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class TPOProjectBulkWizard(models.TransientModel):
    _name = 'tpo.project.bulk.wizard'
    _description = 'Bulk Project Operations Wizard'

    project_ids = fields.Many2many('tpo.project', string='Projects')
    update_type = fields.Selection([
        ('phase', 'Update Phase'),
        ('team', 'Update Team Members'),
    ], string='Update Type', required=True, default='phase')
    
    # Phase update
    new_phase = fields.Selection([
        ('pre_execution', 'Pre-Execution & Planning'),
        ('execution', 'Execution & Monitoring'),
        ('financial', 'Financial & Closure'),
        ('closed', 'Closed'),
    ], string='New Phase')
    
    # Team update
    project_manager_id = fields.Many2one('res.users', string='Project Manager')
    technical_office_engineer_id = fields.Many2one('res.users', string='Technical Office Engineer')
    site_engineer_id = fields.Many2one('res.users', string='Site Engineer')
    document_controller_id = fields.Many2one('res.users', string='Document Controller')
    
    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        if 'project_ids' in fields_list and self.env.context.get('default_project_ids'):
            res['project_ids'] = [(6, 0, self.env.context['default_project_ids'])]
        if 'update_type' in fields_list and self.env.context.get('default_update_type'):
            res['update_type'] = self.env.context['default_update_type']
        return res
    
    def action_apply(self):
        """Apply bulk updates"""
        self.ensure_one()
        if not self.project_ids:
            raise UserError(_('No projects selected'))
        
        vals = {}
        if self.update_type == 'phase':
            if not self.new_phase:
                raise UserError(_('Please select a new phase'))
            vals['phase'] = self.new_phase
        elif self.update_type == 'team':
            if self.project_manager_id:
                vals['project_manager_id'] = self.project_manager_id.id
            if self.technical_office_engineer_id:
                vals['technical_office_engineer_id'] = self.technical_office_engineer_id.id
            if self.site_engineer_id:
                vals['site_engineer_id'] = self.site_engineer_id.id
            if self.document_controller_id:
                vals['document_controller_id'] = self.document_controller_id.id
        
        if vals:
            self.project_ids.write(vals)
            message = _('Successfully updated %d project(s)') % len(self.project_ids)
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': _('Success'),
                    'message': message,
                    'type': 'success',
                }
            }
        return {'type': 'ir.actions.act_window_close'}

