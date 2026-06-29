from odoo import models, fields

class AcademicLevel(models.Model):
    _name = 'uni.academic.level'
    _description = 'Academic Level'

    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code', required=True)
    sequence = fields.Integer(string='Sequence')