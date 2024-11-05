import unittest
import re
from ..Konto import Konto

class TestCreateBankAccount(unittest.TestCase):
    def setUp(self):
        self.pierwsze_konto = Konto("Dariusz", "Januszewski", 0, "04287456876")

    def test_imie(self):
        self.assertEqual(self.pierwsze_konto.imie, "Dariusz", "Imie nie zostało zapisane!")

    def test_nazwisko(self):
        self.assertEqual(self.pierwsze_konto.nazwisko, "Januszewski", "Nazwisko nie zostało zapisane!")

    def test_saldo(self):
        self.assertEqual(self.pierwsze_konto.saldo, 0, "Saldo nie jest zerowe!")

    def test_PESEL(self):
        self.assertEqual(self.pierwsze_konto.PESEL, "04287456876", "Nieprawidłowy numer PESEL!")
        self.assertEqual(len(self.pierwsze_konto.PESEL), 11, "Nieprawidłowa długość numeru PESEL!")
