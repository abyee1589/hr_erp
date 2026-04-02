# -*- coding: utf-8 -*-

{
    'name': 'My First Module',
    'version': '1.0',
    'summary': 'This is my first Odoo module',
    'sequence': -10,
    'description': """
        A longer description of my module.
    """,
    'license': 'LGPL-3',
    'category': 'Hospital',  # <-- now it will show in Sales
    'author': 'Abdi',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu.xml',
        'views/patient_view.xml',
        'views/female_patient_view.xml',
        'views/appointment_view.xml',

    ],
    'installable': True,
    'application': True,
}
