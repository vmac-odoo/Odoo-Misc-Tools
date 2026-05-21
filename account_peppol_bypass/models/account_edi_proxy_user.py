from odoo import models


class AccountEdiProxyClientUser(models.Model):
    _inherit = 'account_edi_proxy_client.user'

    def _get_server_url_new(self, edi_format=None):
        bypass = self.env['ir.config_parameter'].sudo().get_param('account_peppol_bypass.active')
        if bypass and (edi_format or self.edi_format_id).code == 'peppol':
            base_url = self.env['ir.config_parameter'].sudo().get_param('account_peppol_bypass.peppol_url', 'http://localhost:8069')
            state = self._get_demo_state()
            return base_url if state in ('prod', 'test') else 'demo'
        return super()._get_server_url_new(edi_format=edi_format)
