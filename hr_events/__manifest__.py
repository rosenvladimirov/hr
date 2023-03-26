# Copyright 2023 Rosen Vladimirov
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    'name': 'Hr Events',
    'summary': """
        Add Employee in events and register cource after event.""",
    'version': '11.0.1.0.0',
    'license': 'AGPL-3',
    'author': 'Rosen Vladimirov,Odoo Community Association (OCA)',
    'website': 'https://github.com/rosenvladimirov/hr',
    'depends': [
        'event',
        'event_sale',
        'hr_course',
    ],
    'data': [
        'views/event_views.xml',
    ],
    'demo': [
    ],
}
