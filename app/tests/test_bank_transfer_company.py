import unittest
from parameterized import parameterized
from ..Konto import KontoForCompany

class TestBankTransferCompany(unittest.TestCase):
    
    def setUp(self):
        self.konto_firma = KontoForCompany("JanuszeX", 100, "8371231234")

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