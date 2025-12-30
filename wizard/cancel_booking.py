from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from datetime import date
from dateutil import relativedelta




class CancelBookingWizard(models.TransientModel):
    _name = 'cancel.booking.wizard'
    _description = 'Cancel Booking Wizard'

    booking_id = fields.Many2one(
        'hospital.booking',
        string='Booking',
        required=True,
        domain=[('state', '=', 'done')],  # Only done bookings
    )
    reason = fields.Text(string='Reason')

    @api.model
    def default_get(self, fields):
        res = super(CancelBookingWizard, self).default_get(fields)
        active_id = self.env.context.get('active_id')
        if active_id and 'booking_id' in fields:
            res['booking_id'] = active_id
        return res

    def action_cancel1(self):
        cancel_days = int(self.env['ir.config_parameter'].sudo().get_param('om_hospital_cancel_days', 0))
        allowed_date = self.booking_id.date - relativedelta.relativedelta(days=cancel_days)

        if allowed_date > date.today():
            raise ValidationError(_("Sorry, cancellation is not allowed for this booking"))


        # Just return the wizard form, do not close
        return {
            'type': 'ir.actions.act_window',
            'view_mode': 'form',
            'res_model': 'cancel.booking.wizard',
            'res_id': self.id,
            'target': 'new',
        }

    def action_cancel(self):
        for wizard in self:
            booking = wizard.booking_id
            booking.write({
                'state': 'cancel',
                'cancellation_reason': wizard.reason
            })
        # Return the wizard again so the popup stays open
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'cancel.booking.wizard',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
            'views': [(self.env.ref('om_hospital.view_cancel_booking_wizard_form').id, 'form')],
            'context': self.env.context,
        }

    def action_test_query(self):
        self.env.cr.execute("SELECT name FROM hospital_bukaan")
        bukaan = self.env.cr.fetchall()
        print("Bukaan query result:", bukaan)
        return True