{
    "name": "Live Currency Exchange Rate PATCH",
    "version": "1.0",
    "category": "Accounting/Accounting",
    "description": """
   *** USE EXCLUSIVELY FOR ODOO CUSTOMERS ON PREMISE ON V14.0.0 ***

    THIS PATCH IS A FIX FOR THE PROBLEM ON XE.COM WHILE FETCHING NEW VALUES OF THE CURRENCY

    NEWER VERSIONS USE IAP SERVERS TO GET THE NEEDED VALUES AND THIS MODULE ADD THIS FEATURE.

    FOR GET THE NEWER FEATURES AND A BETTER SUPPORT, PLEASE UPGRADE TO A STABLE VERSION.

""",
    "depends": [
        "currency_rate_live",
    ],
    "installable": True,
    "license": "OEEL-1",
}
