import unittest
from parameterized import parameterized
from unittest.mock import patch
from app.KontoForCompany import KontoForCompany

class TestBankTransferCompany(unittest.TestCase):
    
    @patch('app.Konto.requests.get')
    def setUp(self, mock_get):
        self.company_name = "JanuszeX"
        self.initial_balance = 100
        self.nip = "8461627563"
        mock_get.return_value.status_code = 200
        self.konto_firma = KontoForCompany(self.company_name, self.initial_balance, self.nip)

    @parameterized.expand([
        ([100], 200, "Niezgodne saldo test1 (firma)"),
        ([100, 300], 500, "Niezgodne saldo test2 (firma)"),
        ([100, 300, -300], 200, "Niezgodne saldo test3 (firma)"),
        ([100, 300, -300, -200], 0, "Niezgodne saldo test4 (firma)"),
        ([100, 300, -300, -200, -100], 0, "Niezgodne saldo test5 (firma)"),
        ([100, 300, -300, -200, -100, 0], 0, "Niezgodne saldo test6 (firma)")
    ])
    def test_przelewy_konto_firma(self, amounts, expected_balance, message):
        for amount in amounts:
            self.konto_firma.transfer(amount)
        self.assertEqual(self.konto_firma.saldo, expected_balance, message)