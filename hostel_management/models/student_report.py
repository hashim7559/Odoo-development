# -*- coding: utf-8 -*-
from odoo import api, models

class StudentReport(models.AbstractModel):
    '''
    this is a student report abstract model related to student report.
    '''
    _name = 'report.hostel_management.report_student_report'
    @api.model
    def _get_report_values(self,docids, data=None):
        print(3,data)
        room = []
        for student in data['report']:
            room.append(student['room_number'])
        print(3,set(room))
        print(4,data['report'])
        st = data['report']
        for i in st:
            new_value = self.env['res.currency'].browse(i['currency_id'])
            i['currency_id'] = new_value
        print(1212,data)
        return {
            'doc_ids': docids,
            'doc_model': 'student.report',
            'report_name':'hello',
            'data': data,
            'rooms': set(room),
            'students': data['report']
        }
