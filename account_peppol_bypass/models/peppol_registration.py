from odoo import _, api, fields, models, tools


class PeppolRegistration(models.TransientModel):
    _inherit = 'peppol.registration'

    def _can_connect(self):
        params = self.env['ir.config_parameter'].sudo()
        if params.get_param('account_peppol_bypass.active'):
            return super()._can_connect()
        return {
            'auth_required': False,
        }
