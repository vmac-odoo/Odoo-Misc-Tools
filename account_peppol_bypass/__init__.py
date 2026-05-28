from odoo import api, SUPERUSER_ID

from . import models
from . import controllers


def post_init_hook(env):
    if env['account_edi_proxy_client.user'].search_count([]):
        env['ir.config_parameter'].set_param('account_edi_proxy_client.demo', 'prod')
        env['ir.config_parameter'].set_param('account_peppol.edi.mode', 'prod')
        env['ir.config_parameter'].set_param('account_peppol.mode_constraint', 'demo')
