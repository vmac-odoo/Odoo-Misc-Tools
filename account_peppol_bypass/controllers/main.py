from odoo import http
from odoo.http import request


class PeppolBypassController(http.Controller):

    @http.route('/account_peppol_bypass/status', type='json', auth='user')
    def get_status(self):
        active = request.env['ir.config_parameter'].sudo().get_param('account_peppol_bypass.active')
        return {'active': bool(active)}

    @http.route('/account_peppol_bypass/toggle', type='json', auth='user')
    def toggle(self):
        params = request.env['ir.config_parameter'].sudo()
        active = params.get_param('account_peppol_bypass.active')
        new_value = '' if active else '1'
        params.set_param('account_peppol_bypass.active', new_value)
        return {'active': bool(new_value)}
