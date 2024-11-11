import unittest
import re
from parameterized import parameterized
from ..Konto import Konto

class TestApplyDiscount(unittest.TestCase):
    def setUp(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "04287456876", "PROM_XYZ")

    @parameterized.expand([
        ("Dariusz", "imie", "Imie nie zostało zapisane!"),
        ("Januszewski", "nazwisko", "Nazwisko nie zostało zapisane!"),
        (150, "saldo", "Kod rabatowy nie dodał 50 zlotych do salda!"),
        ("04287456876", "PESEL", "Nieprawidłowy numer PESEL!"),
        (11, "PESEL_length", "Nieprawidłowa długość numeru PESEL!")
    ])
    def test_konto_atrybuty(self, expected, attribute, msg):
        if attribute == "PESEL_length":
            self.assertEqual(len(self.konto.PESEL), expected, msg)
        else:
            self.assertEqual(getattr(self.konto, attribute), expected, msg)

    @parameterized.expand([
        ("PROM_XYZ", True, "Kod rabatowy nie dodał 50 zlotych do salda!"),
        ("PRO_XYZ", False, "Kod rabatowy nie powinien dodac 50 zlotych do salda!")
    ])
    def test_apply_discount(self, rabat, expected, msg):
        self.konto = Konto("Dariusz", "Januszewski", 100, "04287456876", rabat)
        if expected:
            self.assertEqual(self.konto.saldo, 150, msg)
        else:
            self.assertEqual(self.konto.saldo, 100, msg)

    @parameterized.expand([
        ("04287456876", True, "Nieprawidłowy kod rabatowy"),
        ("94087456876", True, "Kod rabatowy nie dodał 50 zlotych do salda!"),
        ("94187456876", False, "Kod rabatowy nie powinien dodac 50 zlotych do salda!")
    ])
    def test_kod_rabatowy(self, pesel, expected, msg):
        self.konto = Konto("Dariusz", "Januszewski", 100, pesel, "PROM_XYZ")
        if expected:
            self.assertEqual(self.konto.saldo, 150, msg)
        else:
            self.assertEqual(self.konto.saldo, 100, msg)