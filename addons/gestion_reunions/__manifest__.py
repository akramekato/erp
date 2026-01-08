{
    'name': 'Gestion des Réunions',
    'version': '1.0',
    'summary': 'Module pour la planification des réunions, la gestion des participants et le suivi des décisions.',
    'description': """
        Module pour la planification des réunions, la gestion des participants et le suivi des décisions.
    """,
    'category': 'Productivity',
    'author': 'AntiGravity',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/reunion_views.xml',
    ],
    'installable': True,
    'application': True,
}
