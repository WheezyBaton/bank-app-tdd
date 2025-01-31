import unittest
from parameterized import parameterized
from app.Konto import Konto
from app.AccountsRegistry import AccountsRegistry

class TestAccountsRegistry(unittest.TestCase):
    def setUp(self):
        self.konto1 = Konto("Jan", "Kowalski", "12345678901", 1000)
        self.konto2 = Konto("Anna", "Nowak", "09876543210", 2000)
        AccountsRegistry.accounts = []

    @parameterized.expand([
        (["konto1"], 1, "Dodanie jednego konta nie powiodło się"),
        (["konto1", "konto2"], 2, "Dodanie dwóch kont nie powiodło się")
    ])
    def test_add_account(self, accounts, expected_count, msg):
        for account in accounts:
            AccountsRegistry.add_account(getattr(self, account))
        self.assertEqual(AccountsRegistry.get_accounts_count(), expected_count, msg)

    @parameterized.expand([
        ("12345678901", "konto1", "Nie znaleziono konta o podanym PESEL"),
        ("09876543210", "konto2", "Nie znaleziono konta o podanym PESEL"),
        ("00000000000", None, "Znaleziono konto, które nie powinno istnieć")
    ])
    def test_find_account_by_pesel(self, pesel, expected_account, msg):
        AccountsRegistry.add_account(self.konto1)
        AccountsRegistry.add_account(self.konto2)
        found_account = AccountsRegistry.find_account_by_pesel(pesel)
        if expected_account:
            self.assertEqual(found_account, getattr(self, expected_account), msg)
        else:
            self.assertIsNone(found_account, msg)

    @parameterized.expand([
        ([], 0, "Rejestr powinien być pusty"),
        (["konto1"], 1, "Rejestr powinien zawierać jedno konto"),
        (["konto1", "konto2"], 2, "Rejestr powinien zawierać dwa konta")
    ])
    def test_get_accounts_count(self, accounts, expected_count, msg):
        for account in accounts:
            AccountsRegistry.add_account(getattr(self, account))
        self.assertEqual(AccountsRegistry.get_accounts_count(), expected_count, msg)
