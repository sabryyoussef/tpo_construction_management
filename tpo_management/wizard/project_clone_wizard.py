# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class TPOProjectCloneWizard(models.TransientModel):
    _name = 'tpo.project.clone.wizard'
    _description = 'Project Clone Wizard'

    project_id = fields.Many2one('tpo.project', string='Project to Clone', required=True)
    new_name = fields.Char(string='New Project Name', required=True)
    new_partner_id = fields.Many2one('res.partner', string='New Client')
    
    # Clone options
    copy_team = fields.Boolean(string='Copy Team Members', default=True)
    copy_dates = fields.Boolean(string='Copy Dates', default=False)
    copy_document_control = fields.Boolean(string='Copy Document Control Code', default=True)
    copy_phase = fields.Boolean(string='Copy Phase', default=True)
    
    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        if 'project_id' in fields_list and self.env.context.get('default_project_id'):
            project = self.env['tpo.project'].browse(self.env.context['default_project_id'])
            res['project_id'] = project.id
            res['new_name'] = f"{project.name} (Copy)"
            res['new_partner_id'] = project.partner_id.id
        return res
    
    def action_clone(self):
        """Clone the project"""
        self.ensure_one()
        if not self.new_name:
            raise UserError(_('Please provide a name for the new project'))
        
        project = self.project_id
        vals = {
            'name': self.new_name,
            'partner_id': self.new_partner_id.id if self.new_partner_id else project.partner_id.id,
            'code': False,  # Will be auto-generated
        }
        
        if self.copy_phase:
            vals['phase'] = project.phase
        
        if self.copy_team:
            if project.project_manager_id:
                vals['project_manager_id'] = project.project_manager_id.id
            if project.technical_office_engineer_id:
                vals['technical_office_engineer_id'] = project.technical_office_engineer_id.id
            if project.site_engineer_id:
                vals['site_engineer_id'] = project.site_engineer_id.id
            if project.document_controller_id:
                vals['document_controller_id'] = project.document_controller_id.id
        
        if self.copy_dates:
            if project.start_date:
                vals['start_date'] = project.start_date
            if project.end_date:
                vals['end_date'] = project.end_date
            if project.handover_date:
                vals['handover_date'] = project.handover_date
        
        if self.copy_document_control and project.document_control_code:
            vals['document_control_code'] = project.document_control_code
        
        # Create new project
        new_project = self.env['tpo.project'].create(vals)
        
        # Return action to open the cloned project
        return {
            'name': _('Project'),
            'type': 'ir.actions.act_window',
            'res_model': 'tpo.project',
            'res_id': new_project.id,
            'view_mode': 'form',
            'target': 'current',
        }

