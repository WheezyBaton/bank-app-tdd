import unittest
import re
from ..Konto import Konto

class TestCreateBankAccount(unittest.TestCase):

    def test_tworzenie_konta(self):
        pierwsze_konto = Konto("Dariusz", "Januszewski", "04287456876", "PROM_XYZ")
        self.assertEqual(pierwsze_konto.imie, "Dariusz", "Imie nie zostało zapisane!")
        self.assertEqual(pierwsze_konto.nazwisko, "Januszewski", "Nazwisko nie zostało zapisane!")
        self.assertEqual(pierwsze_konto.saldo, 0, "Saldo nie jest zerowe!")
        self.assertEqual(pierwsze_konto.PESEL, "04287456876", "Nieprawidłowy numer PESEL!")
        self.assertEqual(len(pierwsze_konto.PESEL), 11, "Nieprawidłowa długość numeru PESEL!")
        self.assertIsNotNone(re.search(r"PROM_", pierwsze_konto.rabat), "Nieprawidłowy kod rabatowy")
        self.assertTrue((pierwsze_konto.PESEL[2] != '0') or (pierwsze_konto.PESEL[0:2] > '60'), "Nie mozna przyznac kodu rabatowego")
