from odoo import models, fields

class UniversityDepartment(models.Model):
    _name = 'uni.department'
    _description = 'University Department'

    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code', required=True)
    college_id = fields.Many2one('uni.college', string='College', required=True)