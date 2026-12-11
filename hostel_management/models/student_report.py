# -*- coding: utf-8 -*-
from odoo import api, models

class StudentReport(models.AbstractModel):
    '''
    this is a student report abstract model related to student report.
    '''
    _name = 'report.hostel_management.report_student_report'
    @api.model
    def _get_report_values(self,docids, data=None):
        records = self.env['student.report'].browse(docids)

        query = """select rp.name, partner_id,rm.room_number, sd.pending_amount, 
                            sd.invoice_status, sd.currency_id from hostel_student as sd 
                            inner join res_partner as rp on rp.id = sd.partner_id 
                            inner join hostel_room as rm on rm.id = sd.room_id """
        param = []
        if records.student_ids:
            new_value = tuple(records.student_ids.ids)
            param.append(new_value)
        elif records.room_ids:
            new_value = tuple(records.room_ids.student_ids.ids)
            param.append(new_value)
        else:
            new_value = tuple(self.env['hostel.student'].search([]).ids)
            param.append(new_value)

        query += """where sd.id in %s"""

        self.env.cr.execute(query, param)
        report = self.env.cr.dictfetchall()


        room = []
        for student in report:
            room.append(student['room_number'])
        for i in report:
            new_value = self.env['res.currency'].browse(i['currency_id'])
            i['currency_id'] = new_value

        return {
            'doc_ids': docids,
            'doc_model': 'student.report',
            'report_name':'hello',
            'data': report,
            'rooms': set(room),
            'students': report,
        }
