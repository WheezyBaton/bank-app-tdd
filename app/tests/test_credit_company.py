import unittest
from parameterized import parameterized
from app.Konto import KontoForCompany

class TestCreditForCompany(unittest.TestCase):
    def setUp(self):
        self.konto = KontoForCompany("JanuszeX", 5000, "8371231234")

    @parameterized.expand([
        ([-1775], 500, 3725, [-1775, 500]),
        ([-1775], 1000, 4225, [-1775, 1000]),
        ([-1775], 2000, 3225, [-1775]),
        ([], 2000, 5000, []),
    ])
    def test_zaciagnij_kredyt(self, transactions, kwota, expected_saldo, expected_history):
        for t in transactions:
            self.konto.transfer(t)
        self.konto.zaciagnij_kredyt(kwota)
        self.assertEqual(self.konto.saldo, expected_saldo, "Kredyt nie został poprawnie udzielony")
        self.assertEqual(self.konto.history, expected_history, "Kredyt nie został zapisany w historii")

    @parameterized.expand([
        ([-1775], 500, True),
        ([-1775], 1500, True),
        ([-1775], 3500, False),
        ([], 500, False),
    ])
    def test_sprawdz_warunki_kredytu(self, transactions, kwota, expected_result):
        for t in transactions:
            self.konto.transfer(t)
        self.assertEqual(self.konto.sprawdz_warunki_kredytu(kwota), expected_result, "Warunki kredytu nie zostały poprawnie sprawdzone")