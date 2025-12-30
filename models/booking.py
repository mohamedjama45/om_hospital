from datetime import date
from odoo import api, fields, models, _
from odoo.addons.test_impex.tests.test_load import message
from odoo.exceptions import ValidationError
from datetime import date


class HospitalBukaan(models.Model):
    _name = "hospital.booking"
    _description = "This model is for Booking"
    _order = 'id desc'

    bukaan_id = fields.Many2one(
        'hospital.bukaan',
        string='Bukaan Name',
    ondelete='restrict')
    name = fields.Char(string='Card Number')
    booking_date = fields.Date(string='Booking Date', default=fields.Date.today)
    status = fields.Selection([
        ('Visited', 'Visited'),
        ('pending', 'Pending'),
    ], string="Status")

    doctor_id = fields.Many2one('res.users', string="Doctor")

    ref = fields.Char(string='Ref')
    date = fields.Datetime(string='Date')
    prescription = fields.Html(string='Prescription')

    priority = fields.Selection([
        ('0', 'Normal'),
        ('1', 'Low'),
        ('2', 'High'),
        ('3', 'Very High')], string="Priority")

    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')
    ], string="Status", default='draft')

    pharmacy_lines_ids = fields.One2many('hospital.pharmacy','booking_id',string='Pharmacy Lines')
    hide_sales_price = fields.Boolean(string="Hide Sales Price")
    tag_id = fields.Many2one(
        'hospital.tags',
        string='color tag',
        ondelete='restrict'
    )
    progress = fields.Integer(string='Progress', compute='_compute_progress', store=True)

    cancellation_reason = fields.Text(string="Cancellation Reason")
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    currency_id = fields.Many2one('res.currency', related='company_id.currency_id')

    @api.constrains('date')
    def _check_date(self):
        for rec in self:
            if rec.date > fields.Datetime.now():
                raise ValidationError(_("the entered date is not acceptable"))



    def write(self, values):
        res = super(HospitalBukaan, self).write(values)

        for record in self:
            sl_no = 0
            for line in record.pharmacy_lines_ids:
                sl_no += 1
                line.sl_no = sl_no

        return res

    @api.onchange('doctor_id')
    def onchange_doctor_id(self):
        self.ref = self.doctor_id.ref

    def action_in_progress(self):
        for rec in self:
            if rec.state == 'draft':
                rec.state = 'in_progress'

    def action_done(self):
        for rec in self:
            rec.state = 'done'
        return{
            'effect': {
                'fadeout': 'slow',
                'message': 'Si Toos ah',
                'type': 'rainbow_man',
            }

        }

    # def action_cancel(self):
    #     action = self.env.ref('om_hospital.action_cancel_booking_wizard').read()[0]
    #     return action

    def action_test(self):
        return {
            'type': 'ir.actions.act_url',
            'url': 'https://www.odoo.com',
            'target': 'self'
        }

    @api.depends('state')
    def _compute_progress(self):
        for rec in self:
            if rec.state == 'draft':
                progress = 25
            elif rec.state == 'in_progress':
                progress = 50
            elif rec.state == 'done':
                progress = 100
            else:
                progress= 0
            rec.progress = progress


    def action_notification(self):
        action = self.env.ref('om_hospital.bukaan_action')
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Taabo si aad page kale u furtid'),
                'message': '%s',
                'links': [{
                    'label': self.name,
                    'url': f'#action={action.id}&id={self.id}&model=hospital.booking',
                }],
                'sticky': False,
                'next': {
                    'type': 'ir.actions.act_window',
                    'res_model': 'hospital.bukaan',
                    'res_id': self.bukaan_id.id,
                    'views': [(False, 'form')]
                }
            }
        }


    def action_button(self):
        return








class HospitalPharmacy(models.Model):
    _name = "hospital.pharmacy"
    _description= "Pharmacy Lines"

    sl_no = fields.Integer(string='SNO.')
    product_id = fields.Many2one('product.product')
    price_unit = fields.Float(related='product_id.list_price',required=True, digits='Product Price')
    qty = fields.Integer(string="Quantity",default=1)
    booking_id = fields.Many2one('hospital.booking',string='Booking')
    currency_id = fields.Many2one('res.currency', related='booking_id.currency_id')
    price_subtotal = fields.Monetary(string='Sub-Total', compute='_compute_price_subtotal')


    @api.depends('price_unit','qty')
    def _compute_price_subtotal(self):
        for rec in self:
            rec.price_subtotal = rec.price_unit * rec.qty








