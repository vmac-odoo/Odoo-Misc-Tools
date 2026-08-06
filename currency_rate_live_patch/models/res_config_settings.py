# -*- coding: utf-8 -*-

import datetime

from odoo import models
from odoo.tools import DEFAULT_SERVER_DATE_FORMAT

from ..tools.iap_tools import iap_jsonrpc

PROXY_URL = "https://iap-services.odoo.com"


class ResCompany(models.Model):
    _inherit = "res.company"

    def _parse_xe_com_data(self, available_currencies):
        """
        Parse currency exchange rate data retrieved from the XE.com API.

        This function parses exchange rate data for available currencies from the XE.com provider
        via a JSON-RPC request and processes the data into a structured format. It filters the rates
        to include only those matching the given `available_currencies`.

        :param available_currencies: A recordset containing available currency objects. Each object
            is expected to have a `name` attribute representing the currency code (e.g., 'USD', 'EUR').
        :returns: A dictionary where keys are currency codes (strings) and values are tuples:
            - The exchange rate (float).
            - The timestamp of the rate, formatted as a string in `DEFAULT_SERVER_DATE_FORMAT`.
        :rtype: dict
            
        Example:
            If the XE.com API returns the following data:
                {
                    '2025-01-21T00:00:00Z': {
                        'EUR': 1.2345,
                        'USD': 1.0,
                    },
                }
            and `available_currencies` contains 'USD' and 'EUR',
            the function will return:
                {
                    'EUR': (1.2345, '2025-01-20'),
                    'USD': (1.0, '2025-01-20'),
                }
        """
        iap_proxy_url = self.env['ir.config_parameter'].sudo().get_param('currency_rate_live.iap_proxy_url', PROXY_URL)
        currency_data = iap_jsonrpc(f'{iap_proxy_url}/api/currency_rate/1/get_currency_rates', params={'provider': 'xe_com'})
        available_currency_names = available_currencies.mapped('name')
        rslt = {}

        for timestamp, rates in currency_data.items():
            for currency, rate in rates.items():
                if currency in available_currency_names and rate:
                    date_rate = datetime.datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ")
                    rslt[currency] = (rate, date_rate.strftime(DEFAULT_SERVER_DATE_FORMAT))

        return rslt
