from odoo import models, api

class BukaanCardXlsx(models.AbstractModel):
    _name = 'om_hospital.report_bukaan_id_card_xls'  # MUST match XML report_name
    _inherit = 'report.report_xlsx.abstract'

    @api.model
    def generate_xlsx_report(self, workbook, data, bukaan):
        bold = workbook.add_format({'bold': True})
        border = workbook.add_format({'border': 1})
        center = workbook.add_format({'align': 'center', 'valign': 'vcenter', 'border': 1})

        for obj in bukaan:
            sheet = workbook.add_worksheet(obj.name[:31])

            # Title
            sheet.merge_range('A1:D1', 'Patient Card', bold)

            # Headers
            headers = ['Name', 'Age', 'Reference', 'Doctors']
            for col, header in enumerate(headers):
                sheet.write(2, col, header, bold)

            # Data
            sheet.write(3, 0, obj.name, border)
            sheet.write(3, 1, obj.age or '', border)
            sheet.write(3, 2, obj.phone or '', border)

            # Doctors (Many2many)
            doctor_names = ', '.join([doc.doctor_name for doc in obj.doctor_ids]) if obj.doctor_ids else ''
            sheet.write(3, 3, doctor_names, border)

            # Optional: Adjust column widths
            sheet.set_column(0, 0, 20)
            sheet.set_column(1, 1, 8)
            sheet.set_column(2, 2, 15)
            sheet.set_column(3, 3, 25)
