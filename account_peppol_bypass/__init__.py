from odoo import api, SUPERUSER_ID

from . import models
from . import controllers


def post_init_hook(cr, registry):
    env = api.Environment(cr, SUPERUSER_ID, {})
    if not env['account_edi_proxy_client.user'].search_count([]):
        env['ir.config_parameter'].set_param('account_edi_proxy_client.demo', 'prod')
