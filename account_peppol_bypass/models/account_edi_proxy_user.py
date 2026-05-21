from odoo import models


class AccountEdiProxyClientUser(models.Model):
    _inherit = 'account_edi_proxy_client.user'

    def _get_proxy_urls(self):
        urls = super()._get_proxy_urls()
        bypass = self.env['ir.config_parameter'].sudo().get_param('account_peppol_bypass.active')
        if bypass:
            bypass_url = self.env['ir.config_parameter'].sudo().get_param('account_peppol_bypass.peppol_url', 'http://localhost:8069')
            urls['peppol'] = {
                'prod': bypass_url,
                'test': bypass_url,
                'demo': 'demo',
            }
        return urls
