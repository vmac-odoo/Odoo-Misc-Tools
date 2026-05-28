{
    'name': 'Account Peppol Bypass',
    'version': '16.0.1.0.0',
    'category': 'Accounting/Accounting',
    'summary': 'Bypass Peppol network checks for local/testing purposes',
    'depends': ['account_peppol'],
    'data': [
        'data/ir_config_parameter.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'account_peppol_bypass/static/src/js/systray_peppol_bypass.js',
            'account_peppol_bypass/static/src/xml/systray_peppol_bypass.xml',
        ],
    },
    'post_init_hook': 'post_init_hook',
    'license': 'LGPL-3',
}
