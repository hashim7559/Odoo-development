# -*- coding: utf-8 -*-
from odoo import models,fields,api

class StudentReport(models.TransientModel):
    '''this class is for student report transient model wizard used in
    student report'''

    _name = 'student.report'

    room_ids = fields.Many2many('hostel.room',string='Room')
    student_ids = fields.Many2many('hostel.student',string='Student')

    @api.onchange('room_ids')
    def _onchange_room_ids(self):
        if self.room_ids:
            if not self.student_ids:
                self.student_ids = self.room_ids.student_ids.ids
            else:
                self.student_ids = self.student_ids.ids + self.room_ids.student_ids.ids


    def action_student_report(self):
        '''this function used to triger the print function of student report
            thy one query triggerd and return the query result.'''

        query = """select rp.name, partner_id,rm.room_number, sd.pending_amount, 
                    sd.invoice_status, sd.currency_id from hostel_student as sd 
                    inner join res_partner as rp on rp.id = sd.partner_id 
                    inner join hostel_room as rm on rm.id = sd.room_id """
        param = []
        if self.student_ids:
            new_value = tuple(self.student_ids.ids)
            param.append(new_value)
            print(param)
        elif self.room_ids:
            new_value = tuple(self.room_ids.student_ids.ids)
            param.append(new_value)
            print(param)
        else:
            new_value = tuple(self.env['hostel.student'].search([]).ids)
            param.append(new_value)
            print(param)


        query += """where sd.id in %s"""



        self.env.cr.execute(query, param)
        report = self.env.cr.dictfetchall()
        data = {'report': report}
        return self.env.ref('hostel_management.action_student_report').report_action(None, data=data)
