# -*- coding: utf-8 -*-
{
    'name': "Service Center",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': "",

    'author': "My Company",
    'website': "https://www.yourcompany.com",
'category': 'Uncategorized',
    'version': '0.1',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/menu.xml',
        "views/country.xml",
        "views/state.xml",
        "views/center.xml",
        "views/district.xml",
        "views/order.xml",
        "views/technician.xml"
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,

}

