import unittest
from app.Konto import Konto

class TestKonto(unittest.TestCase):
    def setUp(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "04287456876")

    def test_zaciagnij_kredyt_warunek_3_transakcje(self):
        self.konto.transfer(100)
        self.konto.transfer(200)
        self.konto.transfer(300)
        self.konto.zaciagnij_kredyt(500)
        self.assertEqual(self.konto.saldo, 1200, "Kredyt nie został poprawnie udzielony")
        self.assertEqual(self.konto.history[-1], 500, "Kredyt nie został zapisany w historii")

    def test_zaciagnij_kredyt_warunek_5_transakcji(self):
        self.konto.transfer(100)
        self.konto.transfer(200)
        self.konto.transfer(-50)
        self.konto.transfer(300)
        self.konto.transfer(400)
        self.konto.zaciagnij_kredyt(500)
        self.assertEqual(self.konto.saldo, 1550, "Kredyt nie został poprawnie udzielony")
        self.assertEqual(self.konto.history[-1], 500, "Kredyt nie został zapisany w historii")

    def test_zaciagnij_kredyt_brak_warunkow(self):
        self.konto.transfer(100)
        self.konto.transfer(-200)
        self.konto.transfer(300)
        self.konto.zaciagnij_kredyt(500)
        self.assertEqual(self.konto.saldo, 300, "Kredyt nie powinien zostać udzielony")
        self.assertNotIn(500, self.konto.history, "Kredyt nie powinien zostać zapisany w historii")

    def test_zaciagnij_kredyt_brak_transakcji(self):
        self.konto.zaciagnij_kredyt(500)
        self.assertEqual(self.konto.saldo, 100, "Kredyt nie powinien zostać udzielony")
        self.assertNotIn(500, self.konto.history, "Kredyt nie powinien zostać zapisany w historii")

    def test_zaciagnij_kredyt_mniej_niz_3_transakcje(self):
        self.konto.transfer(100)
        self.konto.transfer(200)
        self.konto.zaciagnij_kredyt(500)
        self.assertEqual(self.konto.saldo, 400, "Kredyt nie powinien zostać udzielony")
        self.assertNotIn(500, self.konto.history, "Kredyt nie powinien zostać zapisany w historii")

    def test_zaciagnij_kredyt_mniej_niz_5_transakcji(self):
        self.konto.transfer(100)
        self.konto.transfer(200)
        self.konto.transfer(-50)
        self.konto.transfer(300)
        self.konto.zaciagnij_kredyt(500)
        self.assertEqual(self.konto.saldo, 650, "Kredyt nie powinien zostać udzielony")
        self.assertNotIn(500, self.konto.history, "Kredyt nie powinien zostać zapisany w historii")

    def test_sprawdz_warunki_kredytu_3_transakcje(self):
        self.konto.transfer(100)
        self.konto.transfer(200)
        self.konto.transfer(300)
        self.assertTrue(self.konto.sprawdz_warunki_kredytu(500), "Warunki kredytu nie zostały spełnione")

    def test_sprawdz_warunki_kredytu_5_transakcji(self):
        self.konto.transfer(100)
        self.konto.transfer(200)
        self.konto.transfer(-50)
        self.konto.transfer(300)
        self.konto.transfer(400)
        self.assertTrue(self.konto.sprawdz_warunki_kredytu(500), "Warunki kredytu nie zostały spełnione")

    def test_sprawdz_warunki_kredytu_brak_warunkow(self):
        self.konto.transfer(100)
        self.konto.transfer(-200)
        self.konto.transfer(300)
        self.assertFalse(self.konto.sprawdz_warunki_kredytu(500), "Warunki kredytu nie powinny zostać spełnione")

    def test_sprawdz_warunki_kredytu_brak_transakcji(self):
        self.assertFalse(self.konto.sprawdz_warunki_kredytu(500), "Warunki kredytu nie powinny zostać spełnione")

    def test_sprawdz_warunki_kredytu_mniej_niz_3_transakcje(self):
        self.konto.transfer(100)
        self.konto.transfer(200)
        self.assertFalse(self.konto.sprawdz_warunki_kredytu(500), "Warunki kredytu nie powinny zostać spełnione")

    def test_sprawdz_warunki_kredytu_mniej_niz_5_transakcji(self):
        self.konto.transfer(100)
        self.konto.transfer(200)
        self.konto.transfer(-50)
        self.konto.transfer(300)
        self.assertFalse(self.konto.sprawdz_warunki_kredytu(500), "Warunki kredytu nie powinny zostać spełnione")
