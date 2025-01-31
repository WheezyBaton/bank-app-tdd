import unittest
from parameterized import parameterized
from app.Konto import Konto

class TestTransferHistory(unittest.TestCase):
    def setUp(self):
        self.konto = Konto("Dariusz", "Januszewski", "04287456876", 100)

    @parameterized.expand([
        ([500, -300, 500, -300, -600], [500, -300, 500, -300]),
        ([100, -50, 200, -100, 300], [100, -50, 200, -100, 300]),
    ])
    def test_historia_przelewow(self, transactions, expected_history):
        for t in transactions:
            self.konto.transfer(t)
        self.assertEqual(self.konto.history, expected_history, "Historia przelewów jest niepoprawna")

    @parameterized.expand([
        ([-10], []),
        ([10], [-10, -1]),
        ([10, 10], [-10, -1, -10, -1]),
        ([10, 10, 78], [-10, -1, -10, -1, -78, -1]),
        ([10, 10, 78, 100], [-10, -1, -10, -1, -78, -1]),
    ])
    def test_historia_przelew_ekspresowy(self, amounts, expected_history):
        for amount in amounts:
            self.konto.fast_transfer(amount)
        self.assertEqual(self.konto.history, expected_history, "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy")
