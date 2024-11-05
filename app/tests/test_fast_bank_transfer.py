import unittest
from ..Konto import Konto, KontoForCompany

class TestBankTransfer(unittest.TestCase):
    def setUp(self):
        self.konto = Konto("Dariusz", "Januszewski", 500, "04287456876")
        self.kontofirma = KontoForCompany("JanuszeX", 500, "8371231234")

    def test_przelewy_konto(self):
        test_cases = [
            (100, 399, "Niezgodne saldo test1"),
            (300, 98, "Niezgodne saldo test2"),
            (50, 47, "Niezgodne saldo test3"),
            (47, -1, "Niezgodne saldo test4"),
            (0, -1, "Niezgodne saldo test5")
        ]
        for amount, expected_saldo, msg in test_cases:
            with self.subTest(amount=amount, expected_saldo=expected_saldo):
                self.konto.fast_transfer(amount)
                self.assertEqual(self.konto.saldo, expected_saldo, msg)

    def test_przelewy_kontofirma(self):
        test_cases = [
            (100, 395, "Niezgodne saldo test1 (firma)"),
            (300, 90, "Niezgodne saldo test2 (firma)"),
            (40, 45, "Niezgodne saldo test3 (firma)"),
            (45, -5, "Niezgodne saldo test4 (firma)"),
            (0, -5, "Niezgodne saldo test5 (firma)"),
        ]
        for amount, expected_saldo, msg in test_cases:
            with self.subTest(amount=amount, expected_saldo=expected_saldo):
                self.kontofirma.fast_transfer(amount)
                self.assertEqual(self.kontofirma.saldo, expected_saldo, msg)

    def test_brak_srodkow_kontofirma(self):
        self.konto_firma = KontoForCompany("JanuszeX", 100, "8371231234")
        self.konto_firma.fast_transfer(200)
        self.assertEqual(self.konto_firma.saldo, 100, "Saldo zostało niepoprawnie zmienione")