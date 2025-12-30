from odoo import fields,models,api



class Operation(models.Model):
    _name = 'operation'
    _description = 'This is the operation table'
    # _log_access = False



    doctor_id = fields.Many2one(
        'hospital.doctor',
        string='Doctors Selection'
    )
    operation_name = fields.Char(string='Operation Name')
    reference_record = fields.Reference([('hospital.bukaan', 'Bukaan'),('hospital.booking', 'Booking')],string='Record')


    sequence = fields.Integer(string='Sequence', default=10)


    @api.model
    def name_create(self,name):
        return self.create({'operation_name': name}).name_get()[0]



