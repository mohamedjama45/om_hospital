from odoo import api, fields, models


class HospitalBukaan(models.Model):
    _name = "hospital.special"
    _description = "This model is for speciality"

    name = fields.Char(string='Takhasuska', required=True)
    operation_id = fields.Many2one(
        'operation',
        string='operations'
    )



