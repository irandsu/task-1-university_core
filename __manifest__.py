{
    'name': 'University Core',
    'version': '1.0',
    'category': 'Education',
    'summary': 'Manage University structure',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/college_views.xml',
        'views/department_views.xml',
        'views/academic_level_views.xml',
    ],
    'installable': True,
    'application': True,
}