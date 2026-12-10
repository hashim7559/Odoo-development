# -*- coding: utf-8 -*-
import json
from odoo import http
from odoo.http.stream import content_disposition
from odoo.http import  request
from odoo.tools import html_escape

class XLSXReportController(http.Controller):
    print("xlsx report")
    @http.route('/xlsx_reports', type='http', auth='user',
                csrf=False)
    def get_report_xlsx(self, model, options, output_format, report_name,
                        token='ads'):
        """ Return data to python file passed from the javascript"""
        print("get_report_xlsx")
        session_unique_id = request.session.uid
        print(session_unique_id)
        report_object = request.env[model].with_user(session_unique_id)
        print(1212,report_object)
        print(6556,options)
        options = json.loads(options)
        print(6556,options)
        try:
            if output_format == 'xlsx':
                response = request.make_response(
                    None,
                    headers=[('Content-Type', 'application/vnd.ms-excel'), (
                        'Content-Disposition',
                        content_disposition(f"{report_name}.xlsx"))
                             ]
                )
                report_object.get_xlsx_report(options, response)
                response.set_cookie('fileToken', token)
                print(564432,response)
                return response
        except Exception:
            error = {
                'code': 200,
                'message': 'Odoo Server Error',
            }
            return request.make_response(html_escape(json.dumps(error)))
