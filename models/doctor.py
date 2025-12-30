from odoo import api, fields, models


class HospitalDoctor(models.Model):
    _name = "hospital.doctor"
    _description = "This model is for Doctor"

    @api.model
    def default_get(self, fields):
        res = super(HospitalDoctor, self).default_get(fields)
        print("default get executed", res)
        res['reason'] = 'Mohamed Yare'
        return res

    name = fields.Char(string='Doctor')
    age = fields.Char(string='Age', default='test reason')
    phone = fields.Char(string='Phone Number')
    special_id = fields.Many2one(
         'hospital.special',
        string="Special",
        required=True,
        ondelete="cascade"
    )
    ref = fields.Char(string='Ref')
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
    ], required=True)
    image = fields.Image(string='Image')









