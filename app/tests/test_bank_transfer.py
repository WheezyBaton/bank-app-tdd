import unittest
from ..Konto import Konto, KontoForCompany

class TestBankTransfer(unittest.TestCase):
    
    def setUp(self):
        self.konto = Konto("Dariusz", "Januszewski", 100, "04287456876")
        self.konto_firma = KontoForCompany("JanuszeX", 100, "8371231234")
    
    def assert_transfer(self, account, amount, expected_balance, message):
        account.transfer(amount)
        self.assertEqual(account.saldo, expected_balance, message)
    
    def test_przelewy(self):
        self.assert_transfer(self.konto, 100, 200, "Niezgodne saldo test1")
        self.assert_transfer(self.konto, 300, 500, "Niezgodne saldo test2")
        self.assert_transfer(self.konto, -600, 500, "Niezgodne saldo test3")
        self.assert_transfer(self.konto, -200, 300, "Niezgodne saldo test4")
        self.assert_transfer(self.konto, 0, 300, "Niezgodne saldo test5")

        self.assert_transfer(self.konto_firma, 100, 200, "Niezgodne saldo test1 (firma)")
        self.assert_transfer(self.konto_firma, 300, 500, "Niezgodne saldo test2 (firma)")
        self.assert_transfer(self.konto_firma, -600, 500, "Niezgodne saldo test3 (firma)")
        self.assert_transfer(self.konto_firma, -200, 300, "Niezgodne saldo test4 (firma)")
        self.assert_transfer(self.konto_firma, 0, 300, "Niezgodne saldo test5 (firma)")

if __name__ == '__main__':
    unittest.main()
