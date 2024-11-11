import unittest
from parameterized import parameterized
from app.Konto import Konto

class TestCredit(unittest.TestCase):
    def setUp(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "04287456876")

    @parameterized.expand([
        ([100, 200, 300], 500, 1200, [100, 200, 300, 500]),
        ([100, 200, -50, 300, 400], 500, 1550, [100, 200, -50, 300, 400, 500]),
        ([100, -200, 300], 500, 300, [100, -200, 300]),
        ([], 500, 100, []),
        ([100, 200], 500, 400, [100, 200]),
        ([100, 200, -50, 300], 500, 650, [100, 200, -50, 300]),
    ])
    def test_zaciagnij_kredyt(self, transactions, kwota, expected_saldo, expected_history):
        for t in transactions:
            self.konto.transfer(t)
        self.konto.zaciagnij_kredyt(kwota)
        self.assertEqual(self.konto.saldo, expected_saldo, "Kredyt nie został poprawnie udzielony")
        self.assertEqual(self.konto.history, expected_history, "Kredyt nie został zapisany w historii")

    @parameterized.expand([
        ([100, 200, 300], 500, True),
        ([100, 200, -50, 300, 400], 500, True),
        ([100, -200, 300], 500, False),
        ([], 500, False),
        ([100, 200], 500, False),
        ([100, 200, -50, 300], 500, False),
    ])
    def test_sprawdz_warunki_kredytu(self, transactions, kwota, expected_result):
        for t in transactions:
            self.konto.transfer(t)
        self.assertEqual(self.konto.sprawdz_warunki_kredytu(kwota), expected_result, "Warunki kredytu nie zostały poprawnie sprawdzone")

    @parameterized.expand([
        ([100, 200, 300, -1], 500, 1199, [100, 200, 300, -1, 500]),
        ([100, 200, -50, 300, 400, -1], 500, 1549, [100, 200, -50, 300, 400, -1, 500]),
        ([100, -200, 300, -1], 500, 299, [100, -200, 300, -1, 500]),
        ([], 500, 599, [-1, 500]),
        ([100, 200, -1], 500, 299, [100, 200, -1, 500]),
        ([100, 200, -50, 300, -1], 500, 649, [100, 200, -50, 300, -1, 500]),
    ])
    def test_zaciagnij_kredyt_szybkie_przelewy(self, transactions, kwota, expected_saldo, expected_history):
        for t in transactions:
            if t == -1:
                self.konto.fast_transfer(1)
            else:
                self.konto.transfer(t)