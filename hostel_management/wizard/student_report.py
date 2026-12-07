# -*- coding: utf-8 -*-
from odoo import models,fields,api

class StudentReport(models.TransientModel):

    _name = 'student.report'

    room_ids = fields.Many2many('hostel.room',string='Room')
    student_ids = fields.Many2many('hostel.student',string='Student',
                                  compute='_compute_student_ids', readonly=False)

    @api.onchange('room_ids')
    def _compute_student_ids(self):
        if self.room_ids:
            self.student_ids = self.room_ids.student_ids.ids
        else:
            self.student_ids=False

    def action_student_report(self):
        query = """select rp.name, partner_id,rm.room_number, sd.pending_amount, 
                    sd.invoice_status from hostel_student as sd 
                    inner join res_partner as rp on rp.id = sd.partner_id 
                    inner join hostel_room as rm on rm.id = sd.room_id """
        if self.student_ids:
            student = tuple(self.student_ids.ids)
            query += f'where sd.id in {student}'
        print(query)
        self.env.cr.execute(query)
        report = self.env.cr.dictfetchall()
        data = {'report': report}
        return self.env.ref('hostel_management.action_student_report').report_action(None, data=data)
