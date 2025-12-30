from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from dateutil import relativedelta
from datetime import date

class HospitalBukaan(models.Model):
    _name = "hospital.bukaan"
    _description = "This model is for Patient"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Magaca Bukaanka', required=True, tracking=2)
    date = fields.Date(string='Date of birth',tracking=3)
    age = fields.Integer(
        string='Age',
        compute='_compute_age',
        inverse='_inverse_compute_age',
        search='_search_age'
    )
    phone = fields.Char(string='REF')
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
    ], required=True,tracking=1)

    active = fields.Boolean(string="Active", default=True)
    doctor_ids = fields.Many2many('hospital.doctor', string='Doctor')
    tag_ids = fields.Many2many('hospital.tags', string='Tags')
    prescription = fields.Html(string="Prescription")
    booking_count = fields.Integer(
        string='Booking Counts',
        compute='_compute_booking_count',
        store=True
    )
    booking_ids = fields.One2many(
        'hospital.booking',
        'bukaan_id',
        string='Bookings'
    )

    parent = fields.Char(string='Parent')
    marital_status = fields.Selection([
        ('single', 'Single'),
        ('married', 'Married'),
    ], string="Marital Status", required=True, default="single")
    partner_name = fields.Char(string='Partner Name')

    is_birthday = fields.Boolean(string='Birthday ?' , compute='_compute_is_birthday')
    phone_number = fields.Char(string='Home Phone')
    email = fields.Char(string='Email')
    website = fields.Char(string='Website')






    # -------------------------------------------------------
    # BUTTON METHOD
    # -------------------------------------------------------
    def action_open_cancel_wizard(self):
        """ Opens the cancellation wizard """
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'cancel.booking.wizard',
            'view_mode': 'form',
            'target': 'new',
        }

    # -------------------------------------------------------
    # COMPUTE FIELDS
    # -------------------------------------------------------
    @api.depends('booking_ids')
    def _compute_booking_count(self):
        for rec in self:
            booking =  self.env['hospital.booking'].read_group(domain=[], fields=['name'] , groupby=['name'])
            for booking_group in booking:
                print("......",booking)
            rec.booking_count = 10

    @api.depends('date')
    def _compute_age(self):
        """Compute age from date of birth"""
        for rec in self:
            if rec.date:
                today = date.today()
                delta = relativedelta.relativedelta(today, rec.date)
                rec.age = delta.years
            else:
                rec.age = 0

    def _inverse_compute_age(self):
        """Set date of birth from age"""
        today = date.today()
        for rec in self:
            if rec.age:
                rec.date = today - relativedelta.relativedelta(years=rec.age)
            else:
                rec.date = False

    def _search_age(self, operator, value):
        target_date = date.today() - relativedelta.relativedelta(years=value)

        start_of_year = target_date.replace(month=1, day=1)
        end_of_year = target_date.replace(month=12, day=31)

        return [
            ('date', '>=', start_of_year),
            ('date', '<=', end_of_year),
        ]

    # -------------------------------------------------------
    # CREATE, WRITE, DELETE
    # -------------------------------------------------------
    @api.model
    def create(self, vals):
        vals['phone'] = self.env['ir.sequence'].next_by_code('hospital.bukaan')
        return super(HospitalBukaan, self).create(vals)

    def write(self, vals):
        for record in self:
            if not record.phone and 'phone' not in vals:
                vals['phone'] = self.env['ir.sequence'].next_by_code('hospital.bukaan')
        return super(HospitalBukaan, self).write(vals)

    # def unlink(self):
    #     print("Deleting patient...............")
    #     for rec in self:
    #         if rec.gender == 'male':
    #             raise ValidationError(_("You cannot delete if the gender is 'Male'"))
    #     return super(HospitalBukaan, self).unlink()

    @api.ondelete(at_uninstall=False)
    def _check_booking(self):
        for rec in self:
            if rec.booking_ids:
                raise ValidationError(_("Ma tirtire kartid bukaan la booking gareeyay"))

    @api.depends('date')
    def _compute_is_birthday(self):
        today = date.today()
        for rec in self:
            rec.is_birthday = False
            if rec.date:
                if today.day == rec.date.day and today.month == rec.date.month:
                    rec.is_birthday = True


    def action_view_booking(self):
        return {
            'name': _('Booking'),
            'res_model': 'hospital.booking',
            'view_mode': 'list,form',
            'context': {},
            'domain':[('bukaan_id', '=', self.id)],
            'target': 'current',
            'type': 'ir.actions.act_window',
        }

    def action_send_mails(self):
        template = self.env.ref('om_hospital.bukaan_mail_template')
        for rec in self:
            template.send_mail(rec.id,force_send=True)

    # def action_share_whatsapp(self):
    #     if not self.bukaan_id.phone:
    #         raise validationError(_("Missing phone number"))
    #     message = "hi *%s*, your *"









