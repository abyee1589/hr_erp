from odoo import api, models, fields
import ipdb


class HospitalAppointment(models.Model):
    _name = "hospital.appointment"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _description = "Hospital Appointment"
    patient_id = fields.Many2one('hospital.patient', string="Patient")
    name = fields.Char(
        string="Appointment",
        store=True
    )
    _rec_name = "patient_id"

    # related fields
    age = fields.Integer(string="Age", related="patient_id.age")
    gender = fields.Selection(
        [("male", "Male"), ("female", "Female")],
        string="Gender", related="patient_id.gender",
    )

    ref = fields.Char(string="Reference", related="patient_id.ref")
    prescription = fields.Html(string="prescription")
    appointment_time = fields.Datetime(string="Appointment Time", default=fields.Datetime.now)
    booking_date = fields.Date(string="Booking Time", default=fields.Date.context_today)

    @api.depends('patient_id')
    def _compute_name(self):
        for rec in self:
            if rec.patient_id:
                rec.name = rec.patient_id.name
            else:
                rec.name = "New"

    @api.onchange("patient_id")
    def onchange_patient_id(self):
        for rec in self:
            rec.ref = 'rec.patient_id.ref'

    # @api.model
    # def create(self, vals):
    #     ipdb.set_trace()   # 🔥 debugger stops here
    #     return super().create(vals)

    # ipdb.set_trace()
