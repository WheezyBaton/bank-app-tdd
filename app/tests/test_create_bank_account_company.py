import unittest
from ..Konto import KontoForCompany

class TestCreateBankAccountCompany(unittest.TestCase):
    def setUp(self):
        self.company_name = "JanuszeX"
        self.initial_balance = 0
        self.nip = "8371231234"
        self.konto_firma = KontoForCompany(self.company_name, self.initial_balance, self.nip)

    def test_tworzenie_konta_firma(self):
        self.assertEqual(self.konto_firma.nazwa, self.company_name, "Nazwa firmy nie została zapisana!")
        self.assertEqual(self.konto_firma.saldo, self.initial_balance, "Saldo nie jest zerowe!")
        self.assertEqual(self.konto_firma.nip, self.nip, "Nieprawidłowy NIP!")
        self.assertEqual(len(self.konto_firma.nip), 10, "Nieprawidłowa długość NIP!")

    def test_zly_NIP(self):
        self.kontofirma = KontoForCompany("JanuszeX", 500, "837123123")
        self.assertEqual(self.kontofirma.nip, -1, "Nie udało się wyłapać złej długości numeru NIP!")