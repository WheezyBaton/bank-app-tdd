import unittest
import re
from ..Konto import Konto

class Test_apply_discount(unittest.TestCase):
    def test(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "04287456876", "PROM_XYZ")
        self.assertEqual(self.konto.saldo, 150, "Kod rabatowy nie dodał 50 zlotych do salda!")
        
    def test_rabat(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "04287456876", "PROM_XYZ")
        self.assertIsNotNone(re.search(r"PROM_", self.konto.rabat), "Nieprawidłowy kod rabatowy")

    def test_kod_rabatowy(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "04287456876", "PROM_XYZ")
        self.assertTrue((int(self.konto.PESEL[2]) != 0) or (int(self.konto.PESEL[0:2]) > 60), "Nie mozna przyznac kodu rabatowego")
    
    def test_wiek1(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "94187456876", "PROM_XYZ")
        self.assertEqual(self.konto.saldo, 100, "Kod rabatowy nie powinien dodac 50 zlotych do salda!")

    def test_wiek2(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "94087456876", "PROM_XYZ")
        self.assertEqual(self.konto.saldo, 150, "Kod rabatowy nie dodał 50 zlotych do salda!")

    def test_zly_kod(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "04287456876", "PRO_XYZ")
        self.assertEqual(self.konto.saldo, 100, "Kod rabatowy nie powinien dodac 50 zlotych do salda!")