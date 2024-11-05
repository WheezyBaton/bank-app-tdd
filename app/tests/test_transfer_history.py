import unittest
from app.Konto import Konto, KontoForCompany

class TestTransferHistory(unittest.TestCase):
    def test_historia_przelewow(self):
        konto = Konto("Dariusz", "Januszewski", 100, "04287456876")
        konto.transfer(500)
        konto.transfer(-300)
        konto.transfer(500)
        konto.transfer(-300)
        konto.transfer(-600)
        self.assertEqual(konto.history, [500, -300, 500, -300], "Historia przelewów jest niepoprawna")

    def test_przelew_ekspresowy(self):
        konto = Konto("Dariusz", "Januszewski", 100, "04287456876")
        konto.fast_transfer(-10)
        self.assertEqual(konto.history, [], "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy")
        konto.fast_transfer(10)
        self.assertEqual(konto.history, [-10, -1], "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy")
        konto.fast_transfer(10)
        self.assertEqual(konto.history, [-10, -1, -10, -1], "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy")
        konto.fast_transfer(78)
        self.assertEqual(konto.history, [-10, -1, -10, -1, -78, -1], "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy")
        konto.fast_transfer(100)
        self.assertEqual(konto.history, [-10, -1, -10, -1, -78, -1], "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy")

    def test_historia_przelewow_for_company(self):
        konto_firma = KontoForCompany("JanuszeX", 100, "8371231234")
        konto_firma.transfer(500)
        konto_firma.transfer(-300)
        konto_firma.transfer(500)
        konto_firma.transfer(-300)
        konto_firma.transfer(-600)
        self.assertEqual(konto_firma.history, [500, -300, 500, -300], "Historia przelewów jest niepoprawna")
    
    def test_przelew_ekspresowy_for_company(self):
        konto_firma = KontoForCompany("JanuszeX", 100, "8371231234")
        konto_firma.fast_transfer(-100)
        self.assertEqual(konto_firma.history, [], "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy")
        konto_firma.fast_transfer(100)
        self.assertEqual(konto_firma.history, [-100, -5], "Historia przelewów jest niepoprawna dla opłaty za przelew ekspresowy")

    def test_brak_przelewow(self):
        konto_empty = Konto("Dariusz", "Januszewski", 100, "04287456876")
        self.assertEqual(konto_empty.history, [], "Historia przelewów powinna być pusta")
