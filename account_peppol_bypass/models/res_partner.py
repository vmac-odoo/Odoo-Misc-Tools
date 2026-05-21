from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    @api.model
    def _check_peppol_participant_exists(self, edi_identification, check_company=False, ubl_cii_format=False):
        if self.env['ir.config_parameter'].sudo().get_param('account_peppol_bypass.active'):
            return False
        return super()._check_peppol_participant_exists(
            edi_identification, check_company=check_company, ubl_cii_format=ubl_cii_format
        )

    def button_account_peppol_check_partner_endpoint(self):
        if self.env['ir.config_parameter'].sudo().get_param('account_peppol_bypass.active'):
            self.account_peppol_validity_last_check = fields.Date.context_today(self)
            self.account_peppol_is_endpoint_valid = True
            return False
        return super().button_account_peppol_check_partner_endpoint()

    def _compute_account_peppol_verification_label(self):
        if self.env['ir.config_parameter'].sudo().get_param('account_peppol_bypass.active'):
            self.account_peppol_verification_label = 'valid'
        else:
            super()._compute_account_peppol_verification_label()