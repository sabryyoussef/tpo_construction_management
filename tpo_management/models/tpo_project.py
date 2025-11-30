# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class TPOProject(models.Model):
    _name = 'tpo.project'
    _inherit = ['mail.thread']
    _description = 'TPO Project'
    _order = 'name'

    name = fields.Char(string='Project Name', required=True, tracking=True)
    code = fields.Char(string='Project Code', required=True, tracking=True, copy=False)
    partner_id = fields.Many2one('res.partner', string='Client', required=True, tracking=True)
    project_id = fields.Many2one('project.project', string='Related Project', tracking=True)
    
    # Template support
    template_id = fields.Many2one('tpo.project.template', string='Created from Template', readonly=True)
    
    # Project relationships
    parent_project_id = fields.Many2one('tpo.project', string='Parent Project', tracking=True, 
                                         domain="[('id', '!=', id)]")
    child_project_ids = fields.One2many('tpo.project', 'parent_project_id', string='Child Projects')
    related_project_ids = fields.Many2many(
        'tpo.project',
        'tpo_project_related_rel',
        'project_id',
        'related_project_id',
        string='Related Projects',
        domain="[('id', '!=', id)]"
    )
    related_project_count = fields.Integer(string='Related Projects Count', compute='_compute_related_project_count')
    
    @api.depends('related_project_ids')
    def _compute_related_project_count(self):
        for record in self:
            record.related_project_count = len(record.related_project_ids)
    
    @api.constrains('parent_project_id')
    def _check_parent_project(self):
        """Prevent circular references in project hierarchy"""
        for project in self:
            if project.parent_project_id:
                parent = project.parent_project_id
                visited = {project.id}
                while parent:
                    if parent.id in visited:
                        raise UserError(_('Circular reference detected in project hierarchy. Please select a different parent project.'))
                    visited.add(parent.id)
                    parent = parent.parent_project_id
    
    # Document counts
    boq_count = fields.Integer(string='BOQ Count', compute='_compute_document_counts')
    shop_drawing_count = fields.Integer(string='Shop Drawings Count', compute='_compute_document_counts')
    rfi_count = fields.Integer(string='RFI Count', compute='_compute_document_counts')
    itr_count = fields.Integer(string='ITR Count', compute='_compute_document_counts')
    change_order_count = fields.Integer(string='Change Orders Count', compute='_compute_document_counts')
    payment_application_count = fields.Integer(string='Payment Applications Count', compute='_compute_document_counts')
    
    # Project phases
    phase = fields.Selection([
        ('pre_execution', 'Pre-Execution & Planning'),
        ('execution', 'Execution & Monitoring'),
        ('financial', 'Financial & Closure'),
        ('closed', 'Closed'),
    ], string='Current Phase', default='pre_execution', tracking=True)
    
    # Dates
    start_date = fields.Date(string='Start Date', tracking=True)
    end_date = fields.Date(string='End Date', tracking=True)
    handover_date = fields.Date(string='Handover Date', tracking=True)
    
    # Team
    project_manager_id = fields.Many2one('res.users', string='Project Manager', tracking=True)
    technical_office_engineer_id = fields.Many2one('res.users', string='Technical Office Engineer', tracking=True)
    site_engineer_id = fields.Many2one('res.users', string='Site Engineer', tracking=True)
    document_controller_id = fields.Many2one('res.users', string='Document Controller', tracking=True)
    
    # Document Control
    document_control_code = fields.Char(string='Document Control Code', help='Standard naming convention prefix')
    
    active = fields.Boolean(string='Active', default=True)
    
    # Dashboard metrics
    total_documents = fields.Integer(string='Total Documents', compute='_compute_dashboard_metrics')
    phase_completion = fields.Float(string='Phase Completion %', compute='_compute_dashboard_metrics')
    days_remaining = fields.Integer(string='Days Remaining', compute='_compute_dashboard_metrics')
    is_overdue = fields.Boolean(string='Overdue', compute='_compute_dashboard_metrics')
    
    @api.depends('end_date', 'phase', 'boq_ids', 'shop_drawing_ids', 'rfi_ids', 'itr_ids', 'change_order_ids', 'payment_application_ids')
    def _compute_dashboard_metrics(self):
        """Compute dashboard metrics"""
        from datetime import date
        today = date.today()
        
        for record in self:
            # Total documents
            record.total_documents = (
                record.boq_count + record.shop_drawing_count + record.rfi_count +
                record.itr_count + record.change_order_count + record.payment_application_count
            )
            
            # Phase completion (simple calculation based on phase)
            phase_map = {
                'pre_execution': 25,
                'execution': 50,
                'financial': 75,
                'closed': 100,
            }
            record.phase_completion = phase_map.get(record.phase, 0)
            
            # Days remaining
            if record.end_date:
                delta = (record.end_date - today).days
                record.days_remaining = delta
                record.is_overdue = delta < 0
            else:
                record.days_remaining = 0
                record.is_overdue = False
    
    @api.depends('boq_ids', 'shop_drawing_ids', 'rfi_ids', 'itr_ids', 'change_order_ids', 'payment_application_ids')
    def _compute_document_counts(self):
        for record in self:
            record.boq_count = len(record.boq_ids)
            record.shop_drawing_count = len(record.shop_drawing_ids)
            record.rfi_count = len(record.rfi_ids)
            record.itr_count = len(record.itr_ids)
            record.change_order_count = len(record.change_order_ids)
            record.payment_application_count = len(record.payment_application_ids)
    
    # Relations
    boq_ids = fields.One2many('tpo.boq', 'project_id', string='BOQs')
    shop_drawing_ids = fields.One2many('tpo.shop.drawing', 'project_id', string='Shop Drawings')
    rfi_ids = fields.One2many('tpo.rfi', 'project_id', string='RFIs')
    itr_ids = fields.One2many('tpo.itr', 'project_id', string='ITRs')
    change_order_ids = fields.One2many('tpo.change.order', 'project_id', string='Change Orders')
    payment_application_ids = fields.One2many('tpo.payment.application', 'project_id', string='Payment Applications')
    
    @api.model
    def create(self, vals):
        if not vals.get('code'):
            # Try to use custom code rule
            code_rule = self.env['tpo.project.code.rule'].search([('active', '=', True)], order='sequence', limit=1)
            
            if code_rule:
                # Create a temporary project to generate code
                temp_project = self.new(vals)
                vals['code'] = code_rule.generate_code(temp_project)
            else:
                # Fallback to default sequence
                sequence = self.env['ir.sequence'].search([('code', '=', 'tpo.project')], limit=1)
                if not sequence:
                    sequence = self.env['ir.sequence'].create({
                        'name': 'TPO Project Sequence',
                        'code': 'tpo.project',
                        'prefix': 'TPO-',
                        'padding': 4,
                        'number_increment': 1,
                        'number_next': 1,
                    })
                vals['code'] = sequence.next_by_id() or _('New')
        return super(TPOProject, self).create(vals)
    
    def name_get(self):
        result = []
        for record in self:
            name = f"[{record.code}] {record.name}"
            result.append((record.id, name))
        return result
    
    def action_bulk_update_phase(self):
        """Bulk update phase for selected projects"""
        self.ensure_one()
        return {
            'name': _('Bulk Update Phase'),
            'type': 'ir.actions.act_window',
            'res_model': 'tpo.project.bulk.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_project_ids': self.ids,
                'default_update_type': 'phase',
            },
        }
    
    def action_bulk_archive(self):
        """Bulk archive selected projects"""
        self.write({'active': False})
        return {'type': 'ir.actions.client', 'tag': 'display_notification', 
                'params': {'title': _('Success'), 'message': _('Projects archived successfully'), 'type': 'success'}}
    
    def action_bulk_unarchive(self):
        """Bulk unarchive selected projects"""
        self.write({'active': True})
        return {'type': 'ir.actions.client', 'tag': 'display_notification', 
                'params': {'title': _('Success'), 'message': _('Projects unarchived successfully'), 'type': 'success'}}
    
    def action_duplicate(self):
        """Duplicate/clone project"""
        self.ensure_one()
        return {
            'name': _('Duplicate Project'),
            'type': 'ir.actions.act_window',
            'res_model': 'tpo.project.clone.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_project_id': self.id},
        }

