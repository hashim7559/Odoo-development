from odoo import api, fields, models

class StudentReport(models.AbstractModel):
    _name = 'report.hostel_management.report_student_report'
    @api.model
    def _get_report_values(self,docids, data=None):

        print(3,data)
        room = []
        for student in data['report']:
            room.append(student['room_number'])
        print(3,set(room))
        print(4,data['report'])
        return {
            'data': data,
            'rooms': set(room),
            'students': data['report']
        }
