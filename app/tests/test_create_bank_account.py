import unittest
import re
from ..Konto import Konto

class TestCreateBankAccount(unittest.TestCase):
    def setUp(self):
        self.pierwsze_konto = Konto("Dariusz", "Januszewski", 0, "04287456876", "PROM_XYZ")

    def test_imie(self):
        self.assertEqual(self.pierwsze_konto.imie, "Dariusz", "Imie nie zostało zapisane!")

    def test_nazwisko(self):
        self.assertEqual(self.pierwsze_konto.nazwisko, "Januszewski", "Nazwisko nie zostało zapisane!")

    def test_saldo(self):
        self.assertEqual(self.pierwsze_konto.saldo, 0, "Saldo nie jest zerowe!")

    def test_PESEL(self):
        self.assertEqual(self.pierwsze_konto.PESEL, "04287456876", "Nieprawidłowy numer PESEL!")
        self.assertEqual(len(self.pierwsze_konto.PESEL), 11, "Nieprawidłowa długość numeru PESEL!")

    def test_rabat(self):
        self.assertIsNotNone(re.search(r"PROM_", self.pierwsze_konto.rabat), "Nieprawidłowy kod rabatowy")

    def test_kod_rabatowy(self):
        self.assertTrue((int(self.pierwsze_konto.PESEL[2]) != 0) or (int(self.pierwsze_konto.PESEL[0:2]) > 60), "Nie mozna przyznac kodu rabatowego")

if __name__ == '__main__':
    unittest.main()