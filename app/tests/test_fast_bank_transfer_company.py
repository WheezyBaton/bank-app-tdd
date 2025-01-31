import unittest
from parameterized import parameterized
from unittest.mock import patch, Mock
from app.KontoForCompany import KontoForCompany

class TestFastBankTransferCompany(unittest.TestCase):

    @patch('app.Konto.requests.get')
    def setUp(self, mock_get):
        self.company_name = "JanuszeX"
        self.initial_balance = 500
        self.nip = "8461627563"
        mock_get.return_value.status_code = 200
        self.kontofirma = KontoForCompany(self.company_name, self.initial_balance, self.nip)

    @parameterized.expand([
        ([100], 395, "Niezgodne saldo test1 (firma)"),
        ([100, 300], 90, "Niezgodne saldo test2 (firma)"),
        ([100, 300, 40], 45, "Niezgodne saldo test3 (firma)"),
        ([100, 300, 40, 45], -5, "Niezgodne saldo test4 (firma)"),
        ([100, 300, 40, 45, 10], -5, "Niezgodne saldo test5 (firma)"),
        ([100, 300, 40, 45, 10, 0], -5, "Niezgodne saldo test6 (firma)")
    ])
    @patch('app.Konto.requests.get', return_value=Mock(status_code=200))
    def test_szybkieprzelewy_kontofirma(self, amounts, expected_saldo, msg, mock_get):
        for amount in amounts:
            self.kontofirma.fast_transfer(amount)
        self.assertEqual(self.kontofirma.saldo, expected_saldo, msg)