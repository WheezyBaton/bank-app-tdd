import unittest
import re
from parameterized import parameterized
from ..Konto import Konto

class TestCreateBankAccount(unittest.TestCase):
    def setUp(self):
        self.pierwsze_konto = Konto("Dariusz", "Januszewski", 0, "04287456876")

    @parameterized.expand([
        ("Dariusz", "imie", "Imie nie zostało zapisane!"),
        ("Januszewski", "nazwisko", "Nazwisko nie zostało zapisane!"),
        (0, "saldo", "Saldo nie jest zerowe!"),
        ("04287456876", "PESEL", "Nieprawidłowy numer PESEL!"),
        (11, "PESEL_length", "Nieprawidłowa długość numeru PESEL!")
    ])
    def test_konto_atrybuty(self, expected, attribute, msg):
        if attribute == "PESEL_length":
            self.assertEqual(len(self.pierwsze_konto.PESEL), expected, msg)
        else:
            self.assertEqual(getattr(self.pierwsze_konto, attribute), expected, msg)