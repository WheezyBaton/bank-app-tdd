import unittest
from parameterized import parameterized
from ..Konto import Konto, KontoForCompany

class TestFastBankTransfer(unittest.TestCase):
    def setUp(self):
        self.konto = Konto("Dariusz", "Januszewski", 500, "04287456876")
        self.kontofirma = KontoForCompany("JanuszeX", 500, "8371231234")

    @parameterized.expand([
        ([100], 399, "Niezgodne saldo test1"),
        ([100, 300], 98, "Niezgodne saldo test2"),
        ([100, 300, 50], 47, "Niezgodne saldo test3"),
        ([100, 300, 50, 47], -1, "Niezgodne saldo test4"),
        ([100, 300, 50, 47, 10], -1, "Niezgodne saldo test5"),
        ([100, 300, 50, 47, 10, 0], -1, "Niezgodne saldo test6")
    ])
    def test_szybkieprzelewy_konto(self, amounts, expected_saldo, msg):
        for amount in amounts:
            self.konto.fast_transfer(amount)
        self.assertEqual(self.konto.saldo, expected_saldo, msg)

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