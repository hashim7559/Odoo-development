# -*- coding: utf-8 -*-
import io
import json
import xlsxwriter
from odoo import models
from odoo.tools import json_default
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
        # self.env.ref('hostel_management.action_student_report').print_report_name="""Student report %s""" % fields.Date.today()
        return self.env.ref('hostel_management.action_student_report').report_action(None, data=data)

    def action_student_report_excel(self):
        print("hello world!")
        query = """select rp.name,rm.room_number, sd.pending_amount, 
                            sd.invoice_status from hostel_student as sd 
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

        data = report
        print(1212,data)

        return {
            'type': 'ir.actions.report',
            'data':{
                'model': 'student.report',
                'options': json.dumps(data,default=json_default),
                'output_format': 'xlsx',
                'report_name': 'student excel reports',
            },
            'report_type': 'xlsx',
        }
    def get_xlsx_report(self, data, response):
        output = io.BytesIO() # in-memory binary stream used to handile file (excel)-crud
                              # without save temp file to the server hard drive.

        print(343434,response)
        print(data)
        print(output)
        workbook = xlsxwriter.Workbook(output)
        print(workbook)
        sheet = workbook.add_worksheet()
        head = workbook.add_format(
            {'align': 'center', 'bold': True, 'color': '800080', 'font_size': '20px'}
        )
        thead = workbook.add_format(
            {'align': 'center', 'bold': True, 'color': 'ffffff',
             'bg_color':"000000", 'font_size': '10px',
             'text_wrap': True, 'border':True}
        )
        tbody = workbook.add_format(
            {'font_size':'10px','border':True, 'text_wrap':True}
        )
        txt = workbook.add_format(
            {'font_size': '10px', 'text_wrap':True}
        )
        sheet.set_column('A7:D7',30)
        sheet.merge_range('A1:D2', 'Student Report', head)
        sheet.write_string(2,0,'Rooms:',txt)
        sheet.write_string(3,0,'Students:',txt)

        sheet_data=''
        for room in data:
            if room['room_number'] not in sheet_data:
                sheet_data += room['room_number'] +', '
        sheet.merge_range('B3:D3', f'{sheet_data}', txt)

        sheet_data = ''
        for student in data:
            sheet_data += student['name'] +', '
        sheet.merge_range('B4:D6', f'{sheet_data}', txt)


        keys = data[0].keys()
        print(keys)
        for i,key in enumerate(keys,start=0) :
            sheet.write_string(6,i,f'{key.replace("_"," ").capitalize()}',thead)

        for j,key in enumerate(keys,start=0) :
            for i,table in enumerate(data,start=7) :
                sheet.write_string(i,j,f'{table[key]}',tbody)


        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()


