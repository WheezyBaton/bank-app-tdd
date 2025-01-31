import unittest
from parameterized import parameterized
from app.Konto import Konto

class TestFastBankTransfer(unittest.TestCase):
    def setUp(self):
        self.konto = Konto("Dariusz", "Januszewski", "04287456876", 500)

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