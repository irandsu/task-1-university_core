from odoo import models, fields

class UniversityCollege(models.Model):
    _name = 'uni.college'
    _description = 'University College'

    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code', required=True)
    department_ids = fields.One2many('uni.department', 'college_id', string='Departments')

    _sql_constraints = [
        ('code_uniq', 'unique(code)', 'The code must be unique!'),
    ]