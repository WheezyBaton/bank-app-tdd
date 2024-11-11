import unittest
from parameterized import parameterized
from ..Konto import KontoForCompany

class TestCreateBankAccountCompany(unittest.TestCase):
    def setUp(self):
        self.company_name = "JanuszeX"
        self.initial_balance = 0
        self.nip = "8371231234"
        self.konto_firma = KontoForCompany(self.company_name, self.initial_balance, self.nip)

    @parameterized.expand([
        ("nazwa", "JanuszeX", "Nazwa firmy nie została zapisana!"),
        ("saldo", 0, "Saldo nie jest zerowe!"),
        ("nip", "8371231234", "Nieprawidłowy NIP!"),
        ("nip_length", 10, "Nieprawidłowa długość NIP!")
    ])
    def test_tworzenie_konta_firma(self, attribute, expected, msg):
        if attribute == "nip_length":
            self.assertEqual(len(self.konto_firma.nip), expected, msg)
        else:
            self.assertEqual(getattr(self.konto_firma, attribute), expected, msg)

    @parameterized.expand([
        ("837123123", -1, "Nie udało się wyłapać złej długości numeru NIP!"),
        ("83712312345", -1, "Nie udało się wyłapać złej długości numeru NIP!")
    ])
    def test_zly_NIP(self, nip, expected, msg):
        self.konto_firma = KontoForCompany("JanuszeX", 500, nip)
        self.assertEqual(self.konto_firma.nip, expected, msg)