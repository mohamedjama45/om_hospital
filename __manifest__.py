{

    'name': 'Arafat Hospital',
    'summary': 'This is a hospital app',
    'version': '1.0.0',
    'sequence': -100,
    'depends': ['mail', 'product','report_xlsx'],
    'data': [
        'security/ir.model.access.csv',
        'data/bukaan_tag_data.xml',
        'data/mail_template_data.xml',
        'data/hospital.tags.csv',
        'views/booking.xml',
        'wizard/cancel_booking.xml',
        'views/sequence_data.xml',
        'views/bukaan.xml',
        'views/special.xml',
        'views/doctor.xml',
        'views/female_bukaan.xml',
        'views/tags.xml',
        'views/res_config_settings_views.xml',
        'views/operation_name.xml',
        'report/patient_card.xml',
        'report/report.xml'
    ],
    'installable': True,
    'application': True

}
