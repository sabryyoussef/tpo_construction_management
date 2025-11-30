# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class ProjectTemplateWizard(models.TransientModel):
    _name = 'tpo.project.template.wizard'
    _description = 'Project Template Application Wizard'

    template_id = fields.Many2one('tpo.project.template', string='Template', required=True)
    project_name = fields.Char(string='Project Name', required=True)
    partner_id = fields.Many2one('res.partner', string='Client', required=True)
    project_id = fields.Many2one('project.project', string='Related Project')
    
    # Options
    copy_team = fields.Boolean(string='Copy Team Members', default=True)
    copy_document_control = fields.Boolean(string='Copy Document Control Code', default=True)
    apply_phase = fields.Boolean(string='Apply Default Phase', default=True)
    
    @api.onchange('template_id')
    def _onchange_template(self):
        """Pre-fill fields based on template"""
        if self.template_id:
            if self.apply_phase:
                # Phase will be set in create_project
                pass
    
    def action_create_project(self):
        """Create project from template"""
        self.ensure_one()
        
        # Prepare project values
        vals = {
            'name': self.project_name,
            'partner_id': self.partner_id.id,
            'template_id': self.template_id.id,
        }
        
        if self.project_id:
            vals['project_id'] = self.project_id.id
        
        # Apply template defaults
        if self.apply_phase:
            vals['phase'] = self.template_id.default_phase
        
        if self.copy_team:
            if self.template_id.default_project_manager_id:
                vals['project_manager_id'] = self.template_id.default_project_manager_id.id
            if self.template_id.default_technical_office_engineer_id:
                vals['technical_office_engineer_id'] = self.template_id.default_technical_office_engineer_id.id
            if self.template_id.default_site_engineer_id:
                vals['site_engineer_id'] = self.template_id.default_site_engineer_id.id
            if self.template_id.default_document_controller_id:
                vals['document_controller_id'] = self.template_id.default_document_controller_id.id
        
        if self.copy_document_control and self.template_id.default_document_control_code:
            vals['document_control_code'] = self.template_id.default_document_control_code
        
        # Create project
        project = self.env['tpo.project'].create(vals)
        
        # Return action to open the created project
        return {
            'name': _('Project'),
            'type': 'ir.actions.act_window',
            'res_model': 'tpo.project',
            'res_id': project.id,
            'view_mode': 'form',
            'target': 'current',
        }

