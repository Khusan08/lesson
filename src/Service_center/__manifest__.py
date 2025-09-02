# -*- coding: utf-8 -*-
{
    'name': "service_management",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': "",

    'author': "My Company",
    'website': "https://www.yourcompany.com",
    'category': 'Uncategorized',
    'version': '0.1',

    'depends': ['base',"mail"],

    'data': [
        'security/ir.model.access.csv',
        'views/service_country.xml',
        'views/service_state.xml',
        'views/service_district.xml',
        'views/service_center.xml',
        'views/service_technician.xml',
        'views/service_part.xml',
        'views/service_customer.xml',
        'views/service_order.xml',
        'views/service_order_line.xml',
        'views/service_payment.xml',
        'views/service_rating.xml',
        'views/service_menu.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,

}
