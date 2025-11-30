# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class TPOProjectTemplate(models.Model):
    _name = 'tpo.project.template'
    _description = 'TPO Project Template'
    _order = 'name'

    name = fields.Char(string='Template Name', required=True)
    description = fields.Text(string='Description')
    category = fields.Char(string='Category')
    
    # Template fields that will be copied to projects
    default_phase = fields.Selection([
        ('pre_execution', 'Pre-Execution & Planning'),
        ('execution', 'Execution & Monitoring'),
        ('financial', 'Financial & Closure'),
        ('closed', 'Closed'),
    ], string='Default Phase', default='pre_execution')
    
    # Default team members
    default_project_manager_id = fields.Many2one('res.users', string='Default Project Manager')
    default_technical_office_engineer_id = fields.Many2one('res.users', string='Default Technical Office Engineer')
    default_site_engineer_id = fields.Many2one('res.users', string='Default Site Engineer')
    default_document_controller_id = fields.Many2one('res.users', string='Default Document Controller')
    
    # Document control
    default_document_control_code = fields.Char(string='Default Document Control Code')
    
    # Active
    active = fields.Boolean(string='Active', default=True)
    
    # Usage tracking
    usage_count = fields.Integer(string='Usage Count', compute='_compute_usage_count')
    
    def _compute_usage_count(self):
        for template in self:
            template.usage_count = self.env['tpo.project'].search_count([
                ('template_id', '=', template.id)
            ])
    
    def action_view_projects(self):
        """View projects created from this template"""
        self.ensure_one()
        return {
            'name': _('Projects from Template'),
            'type': 'ir.actions.act_window',
            'res_model': 'tpo.project',
            'view_mode': 'list,form',
            'domain': [('template_id', '=', self.id)],
        }

