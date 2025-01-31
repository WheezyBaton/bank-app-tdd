import unittest
from parameterized import parameterized
from app.Konto import Konto

class TestBankTransfer(unittest.TestCase):
    
    def setUp(self):
        self.konto = Konto("Dariusz", "Januszewski", "04287456876", 100)
    
    @parameterized.expand([
        ([100], 200, "Niezgodne saldo test1"),
        ([100, 300], 500, "Niezgodne saldo test2"),
        ([100, 300, -300], 200, "Niezgodne saldo test3"),
        ([100, 300, -300, -200], 0, "Niezgodne saldo test4"),
        ([100, 300, -300, -200, -100], 0, "Niezgodne saldo test4"),
        ([100, 300, -300, -200, -100, 0], 0, "Niezgodne saldo test5")
    ])
    def test_przelewy_konto(self, amounts, expected_balance, message):
        for amount in amounts:
            self.konto.transfer(amount)
        self.assertEqual(self.konto.saldo, expected_balance, message)