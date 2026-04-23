{
    'name': 'Custom Print Out Surat Jalan',
    'version': '12.0.1.0.0',
    'summary': 'Custom Report Surat Jalan untuk Stock Picking',
    'description': """
        Menambahkan action print Surat Jalan custom di Stock Picking 
        tanpa override dan tanpa menambah field database baru.
    """,
    'category': 'Inventory',
    'author': 'DPS',
    'depends': ['stock'],
    'data': [
        'report/report_action.xml',
        'report/report_surat_jalan.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}