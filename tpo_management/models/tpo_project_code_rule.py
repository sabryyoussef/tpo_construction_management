# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError
import re


class TPOProjectCodeRule(models.Model):
    _name = 'tpo.project.code.rule'
    _description = 'TPO Project Code Generation Rule'
    _order = 'sequence, id'

    name = fields.Char(string='Rule Name', required=True)
    active = fields.Boolean(string='Active', default=True)
    sequence = fields.Integer(string='Sequence', default=10)
    
    # Code format configuration
    format_string = fields.Char(
        string='Code Format',
        required=True,
        help="Format string with placeholders: {YEAR}, {CLIENT_CODE}, {TYPE}, {SEQUENCE}, etc.\n"
             "Example: {YEAR}-{CLIENT_CODE}-{TYPE}-{SEQUENCE}",
        default='TPO-{SEQUENCE}'
    )
    
    # Field mappings
    use_year = fields.Boolean(string='Include Year', default=False)
    year_format = fields.Selection([
        ('YYYY', '4 digits (YYYY)'),
        ('YY', '2 digits (YY)'),
    ], string='Year Format', default='YYYY')
    
    use_client_code = fields.Boolean(string='Include Client Code', default=False)
    client_code_field = fields.Char(
        string='Client Code Field',
        default='ref',
        help="Field name on res.partner to use as client code"
    )
    
    use_project_type = fields.Boolean(string='Include Project Type', default=False)
    project_type_field = fields.Char(
        string='Project Type Field',
        help="Field name on tpo.project to use as project type"
    )
    
    # Sequence configuration
    sequence_prefix = fields.Char(
        string='Sequence Prefix',
        help="Prefix for the sequence part (e.g., '001', '0001')"
    )
    sequence_padding = fields.Integer(string='Sequence Padding', default=4)
    sequence_start = fields.Integer(string='Sequence Start', default=1)
    
    # Preview
    preview = fields.Char(string='Preview', compute='_compute_preview', readonly=True)
    
    @api.depends('format_string', 'use_year', 'year_format', 'use_client_code', 'use_project_type', 'sequence_padding')
    def _compute_preview(self):
        """Generate preview of code format"""
        for rule in self:
            preview = rule.format_string
            if rule.use_year:
                from datetime import datetime
                year = datetime.now().year
                year_str = str(year) if rule.year_format == 'YYYY' else str(year)[-2:]
                preview = preview.replace('{YEAR}', year_str)
            if rule.use_client_code:
                preview = preview.replace('{CLIENT_CODE}', 'ABC')
            if rule.use_project_type:
                preview = preview.replace('{TYPE}', 'RES')
            preview = preview.replace('{SEQUENCE}', str(rule.sequence_start).zfill(rule.sequence_padding))
            rule.preview = preview
    
    def generate_code(self, project):
        """Generate project code based on rule"""
        self.ensure_one()
        code = self.format_string
        
        # Replace YEAR
        if self.use_year and '{YEAR}' in code:
            from datetime import datetime
            year = datetime.now().year
            year_str = str(year) if self.year_format == 'YYYY' else str(year)[-2:]
            code = code.replace('{YEAR}', year_str)
        
        # Replace CLIENT_CODE
        if self.use_client_code and '{CLIENT_CODE}' in code:
            client_code = ''
            if project.partner_id:
                field_name = self.client_code_field or 'ref'
                client_code = getattr(project.partner_id, field_name, '') or ''
                if not client_code:
                    # Fallback to partner name initials
                    client_code = ''.join([w[0].upper() for w in project.partner_id.name.split()[:3]])[:5]
            code = code.replace('{CLIENT_CODE}', client_code or 'XXX')
        
        # Replace TYPE
        if self.use_project_type and '{TYPE}' in code:
            project_type = ''
            if self.project_type_field:
                project_type = getattr(project, self.project_type_field, '') or ''
            code = code.replace('{TYPE}', project_type or 'GEN')
        
        # Replace SEQUENCE
        if '{SEQUENCE}' in code:
            # Get sequence number
            sequence_code = self._get_sequence_code(project)
            code = code.replace('{SEQUENCE}', sequence_code)
        
        # Clean up any remaining placeholders
        code = re.sub(r'\{[A-Z_]+\}', '', code)
        code = code.strip('-').strip('_').strip()
        
        return code
    
    def _get_sequence_code(self, project):
        """Get next sequence number for the code"""
        # Create a sequence based on the rule
        sequence_name = f'tpo.project.code.{self.id}'
        sequence = self.env['ir.sequence'].search([('code', '=', sequence_name)], limit=1)
        
        if not sequence:
            prefix = self.sequence_prefix or ''
            sequence = self.env['ir.sequence'].create({
                'name': f'TPO Project Code Sequence - {self.name}',
                'code': sequence_name,
                'prefix': prefix,
                'padding': self.sequence_padding,
                'number_increment': 1,
                'number_next': self.sequence_start,
            })
        
        return sequence.next_by_id() or str(self.sequence_start).zfill(self.sequence_padding)

