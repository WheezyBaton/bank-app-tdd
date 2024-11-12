import unittest
from parameterized import parameterized
from app.Konto import KontoForCompany

class TestTransferHistoryCompany(unittest.TestCase):
    def setUp(self):
        self.konto_firma = KontoForCompany("JanuszeX", 100, "8371231234")

    @parameterized.expand([
        ([500, -300, 500, -300], [500, -300, 500, -300]),
        ([100, -50, 200, -100, 300], [100, -50, 200, -100, 300]),
    ])
    def test_historia_przelewow_company(self, transactions, expected_history):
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
    def test_historia_przelew_ekspresowy_company(self, amounts, expected_history):
        for amount in amounts:
            self.konto_firma.fast_transfer(amount)
        self.assertEqual(self.konto_firma.history, expected_history, "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy (firma)")