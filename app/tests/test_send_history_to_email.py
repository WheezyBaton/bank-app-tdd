import unittest
from unittest.mock import MagicMock, patch
from parameterized import parameterized
from app.Konto import Konto
from datetime import datetime

class TestSendHistoryToEmailPersonal(unittest.TestCase):
    def setUp(self):
        self.smtp_client = MagicMock()

    @parameterized.expand([
        ("Jan", "Kowalski", 1000, "12345678901", [100, -1, 500], "jan.kowalski@example.com", True),
        ("Jan", "Kowalski", 1000, "12345678901", [100, -1, 500], "jan.kowalski@example.com", False),
        ("Anna", "Nowak", 2000, "98765432109", [200, -50, 300], "anna.nowak@example.com", True),
        ("Anna", "Nowak", 2000, "98765432109", [200, -50, 300], "anna.nowak@example.com", False)
    ])
    @patch('app.Konto.requests.get')
    @patch('app.Konto.datetime', wraps=datetime)
    def test_send_history_to_email(self, name, surname, balance, identifier, history, email, send_result, mock_datetime, mock_get):
        mock_get.return_value.status_code = 200
        mock_datetime.now.return_value = datetime(2024, 12, 10)
        konto = Konto(name, surname, balance, identifier)
        konto.history = history
        self.smtp_client.send.return_value = send_result
        result = konto.send_history_to_email(email, self.smtp_client)
        self.assertEqual(result, send_result)
        self.smtp_client.send.assert_called_once_with(
            "Wyciąg z dnia 2024-12-10",
            f"Twoja historia konta to: {history}",
            email
        )