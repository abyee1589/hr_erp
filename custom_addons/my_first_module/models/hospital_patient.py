from datetime import date
from odoo import api, models, fields
import ipdb


class HospitalPatient(models.Model):
    _name = "hospital.patient"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _description = "Hospital Management System"
    _rec_name = "name"

    name = fields.Char(string="Name", tracking=True, required=True)
    dob = fields.Date(string="Date of Birth")
    ref = fields.Char(string="Reference", required=True)
    age = fields.Integer(string="Age", compute="_compute_age", store=True)
    gender = fields.Selection(
        [("male", "Male"), ("female", "Female")],
        string="Gender"
    )
    appointment_id = fields.Many2one('hospital.appointment', string="Appointment")
    active = fields.Boolean(string="Active", default=True)

    @api.depends('dob')
    def _compute_age(self):
        today = date.today()
        for rec in self:
            if rec.dob:
                rec.age = today.year - rec.dob.year - (
                        (today.month, today.day) < (rec.dob.month, rec.dob.day)
                )
            else:
                rec.age = 0
    # @api.model
    # def create(self, vals):
    #     ipdb.set_trace()   # 🔥 debugger stops here
    #     return super().create(vals)

    # ipdb.set_trace()
