import unittest
from parameterized import parameterized
from unittest.mock import patch, Mock
from app.KontoForCompany import KontoForCompany

class TestTransferHistoryCompany(unittest.TestCase):

    @patch('app.KontoForCompany.requests.get')
    def setUp(self, mock_get):
        self.company_name = "JanuszeX"
        self.initial_balance = 100
        self.nip = "8461627563"
        mock_get.return_value = Mock(status_code=200)
        self.konto_firma = KontoForCompany(self.company_name, self.initial_balance, self.nip)

    @parameterized.expand([
        ([500, -300, 500, -300], [500, -300, 500, -300]),
        ([100, -50, 200, -100, 300], [100, -50, 200, -100, 300]),
    ])
    @patch('app.KontoForCompany.requests.get', return_value=Mock(status_code=200))
    def test_historia_przelewow_company(self, transactions, expected_history, mock_get):
        for t in transactions:
            self.konto_firma.transfer(t)
        self.assertEqual(self.konto_firma.history, expected_history, "Historia przelewów jest niepoprawna (firma)")

    @parameterized.expand([
        ([-10], []),
        ([10], [-10, -5]),
        ([10, 10], [-10, -5, -10, -5]),
        ([10, 10, 65], [-10, -5, -10, -5, -65, -5]),
        ([10, 10, 65, 100], [-10, -5, -10, -5, -65, -5]),
    ])
    @patch('app.KontoForCompany.requests.get', return_value=Mock(status_code=200))
    def test_historia_przelew_ekspresowy_company(self, amounts, expected_history, mock_get):
        for amount in amounts:
            self.konto_firma.fast_transfer(amount)
        self.assertEqual(self.konto_firma.history, expected_history, "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy (firma)")