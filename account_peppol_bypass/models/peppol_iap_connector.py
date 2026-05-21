from odoo.addons.account_peppol.tools.peppol_iap_connector import PeppolIAPConnector


# Monkey patch to change IAP url
_orig_init = PeppolIAPConnector.__init__
def _bypass_aware_init(self, company):
    _orig_init(self, company)
    params = company.env['ir.config_parameter'].sudo()
    if params.get_param('account_peppol_bypass.active'):
        self.base_url = params.get_param('account_peppol_bypass.peppol_url', 'http://localhost:8069')

PeppolIAPConnector.__init__ = _bypass_aware_init
