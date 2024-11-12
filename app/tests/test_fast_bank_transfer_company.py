import unittest
from parameterized import parameterized
from ..Konto import KontoForCompany

class TestFastBankTransferCompany(unittest.TestCase):
    def setUp(self):
        self.kontofirma = KontoForCompany("JanuszeX", 500, "8371231234")

    @parameterized.expand([
        ([100], 395, "Niezgodne saldo test1 (firma)"),
        ([100, 300], 90, "Niezgodne saldo test2 (firma)"),
        ([100, 300, 40], 45, "Niezgodne saldo test3 (firma)"),
        ([100, 300, 40, 45], -5, "Niezgodne saldo test4 (firma)"),
        ([100, 300, 40, 45, 10], -5, "Niezgodne saldo test5 (firma)"),
        ([100, 300, 40, 45, 10, 0], -5, "Niezgodne saldo test6 (firma)")
    ])
    def test_szybkieprzelewy_kontofirma(self, amounts, expected_saldo, msg):
        for amount in amounts:
            self.kontofirma.fast_transfer(amount)
        self.assertEqual(self.kontofirma.saldo, expected_saldo, msg)