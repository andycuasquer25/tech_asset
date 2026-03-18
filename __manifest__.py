{
    'name': 'Tech Asset',
    'version': '14.0.1.0.0',
    'summary': 'Gestión de activos tecnológicos',
    'description': 'Módulo para administrar activos tecnológicos como laptops, monitores y periféricos.',
    'author': 'Andy',
    'category': 'Tools',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/tech_asset_views.xml',
        'views/res_users_views.xml',
    ],
    'installable': True,
    'application': True,
}