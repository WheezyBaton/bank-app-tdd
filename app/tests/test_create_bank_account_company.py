import unittest
from parameterized import parameterized
from unittest.mock import patch
from app.KontoForCompany import KontoForCompany

class TestCreateBankAccountCompany(unittest.TestCase):
    def setUp(self):
        self.company_name = "JanuszeX"
        self.initial_balance = 0
        self.nip = "8461627563"

    @patch('app.Konto.requests.get')
    def test_tworzenie_konta_firma(self, mock_get):
        mock_get.return_value.status_code = 200
        self.konto_firma = KontoForCompany(self.company_name, self.initial_balance, self.nip)
        self.assertEqual(self.konto_firma.nazwa, "JanuszeX", "Nazwa firmy nie została zapisana!")
        self.assertEqual(self.konto_firma.saldo, 0, "Saldo nie jest zerowe!")
        self.assertEqual(self.konto_firma.nip, "8461627563", "Nieprawidłowy NIP!")
        self.assertEqual(len(self.konto_firma.nip), 10, "Nieprawidłowa długość NIP!")

    @parameterized.expand([
        ("837123123", "Podano nieprawidłowy NIP: 837123123", "Nie udało się wyłapać złej długości numeru NIP!"),
        ("83712312345", "Podano nieprawidłowy NIP: 83712312345", "Nie udało się wyłapać złej długości numeru NIP!")
    ])
    @patch('app.Konto.requests.get')
    def test_zly_NIP(self, nip, expected, msg, mock_get):
        mock_get.return_value.status_code = 200
        konto_firma = KontoForCompany("JanuszeX", 500, nip)
        self.assertEqual(konto_firma.nip, expected, msg)

    @patch('app.Konto.requests.get')
    def test_validate_nip_in_gov_valid(self, mock_get):
        mock_get.return_value.status_code = 200
        konto = KontoForCompany(self.company_name, self.initial_balance, self.nip)
        self.assertTrue(konto.validate_nip_in_gov("1234567890"))

    @patch('app.Konto.requests.get')
    def test_konto_firmowe_valid_nip(self, mock_get):
        mock_get.return_value.status_code = 200
        konto = KontoForCompany("FirmaX", 1000, "1234567890")
        self.assertEqual(konto.nip, "1234567890")

    @patch('app.Konto.requests.get')
    def test_konto_firmowe_invalid_nip(self, mock_get):
        mock_get.return_value.status_code = 404
        with self.assertRaises(ValueError) as context:
            KontoForCompany("FirmaX", 1000, "1234567890")
        self.assertEqual(str(context.exception), "Company not registered!!")