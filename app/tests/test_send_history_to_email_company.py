import unittest
from unittest.mock import MagicMock, patch
from parameterized import parameterized
from datetime import datetime
from app.KontoForCompany import KontoForCompany

class TestSendHistoryToEmailCompany(unittest.TestCase):
    def setUp(self):
        self.smtp_client = MagicMock()

    @parameterized.expand([
        ("JanuszeX", 1000, "8461627563", [100, -1, 500], "januszex@example.com", True),
        ("JanuszeX", 1000, "8461627563", [100, -1, 500], "januszex@example.com", False),
        ("TechCorp", 5000, "1234567890", [500, -100, 700], "techcorp@example.com", True),
        ("TechCorp", 5000, "1234567890", [500, -100, 700], "techcorp@example.com", False)
    ])
    @patch('app.KontoForCompany.requests.get')
    @patch('app.KontoForCompany.datetime', wraps=datetime)
    def test_send_history_to_email(self, name, balance, identifier, history, email, send_result, mock_datetime, mock_get):
        mock_get.return_value.status_code = 200
        mock_datetime.now.return_value = datetime(2024, 12, 10)
        konto = KontoForCompany(name, balance, identifier)
        konto.history = history
        self.smtp_client.send.return_value = send_result
        result = konto.send_history_to_email(email, self.smtp_client)
        self.assertEqual(result, send_result)
        self.smtp_client.send.assert_called_once_with(
            "Wyciąg z dnia 2024-12-10",
            f"Historia konta Twojej firmy to: {history}",
            email
        )