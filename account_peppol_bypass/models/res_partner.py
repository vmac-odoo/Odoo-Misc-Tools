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

    def _get_peppol_verification_state(self, peppol_endpoint, peppol_eas, invoice_edi_format):
        if self.env['ir.config_parameter'].sudo().get_param('account_peppol_bypass.active'):
            return 'valid'
        return super()._get_peppol_verification_state(peppol_endpoint, peppol_eas, invoice_edi_format)
