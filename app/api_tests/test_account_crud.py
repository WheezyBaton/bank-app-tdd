"""import unittest
import json
from app.api import app
from app.AccountsRegistry import AccountsRegistry

class TestAccountCRUD(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        AccountsRegistry.accounts = []

    def tearDown(self):
        AccountsRegistry.accounts = []

    def test_create_account(self):
        response = self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json, {"message": "Account created"})

    def test_get_account_by_pesel(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')
        
        response = self.app.get('/api/accounts/89092909825')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825",
            "saldo": 0
        })

    def test_get_account_by_pesel_not_found(self):
        response = self.app.get('/api/accounts/00000000000')
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json, {"message": "Account not found"})

    def test_update_account(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')
        
        response = self.app.patch('/api/accounts/89092909825', data=json.dumps({
            "imie": "James",
            "nazwisko": "Hetfield",
            "pesel": "89092909824",
            "saldo": 1000
        }), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"message": "Account updated"})
        
        response = self.app.get('/api/accounts/89092909824')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {
            "imie": "James",
            "nazwisko": "Hetfield",
            "pesel": "89092909824",
            "saldo": 1000
        })

        response = self.app.patch('/api/accounts/00000000000', data=json.dumps({
            "imie": "John",
            "nazwisko": "Doe",
            "pesel": "00000000001",
            "saldo": 500
        }), content_type='application/json')
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json, {"message": "Account not found"})

    def test_delete_account(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')
        
        response = self.app.delete('/api/accounts/89092909825')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"message": "Account deleted"})
        
        response = self.app.get('/api/accounts/89092909825')
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json, {"message": "Account not found"})

        response = self.app.delete('/api/accounts/00000000000')
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json, {"message": "Account not found"})

    def test_same_PESEL(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')

        response = self.app.post('/api/accounts', data=json.dumps({
            "imie": "james2",
            "nazwisko": "hetfield2",
            "pesel": "89092909825"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.json, {"message": "Account not created, this PESEL exists in another account"})

    def test_incoming_transfer(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')
        
        response = self.app.post('/api/accounts/89092909825/transfer', data=json.dumps({
            "amount": 500,
            "type": "incoming"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"message": "Zlecenie przyjęto do realizacji"})
        
        response = self.app.get('/api/accounts/89092909825')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["saldo"], 500)

        response = self.app.post('/api/accounts/00000000000/transfer', data=json.dumps({
            "amount": 50,
            "type": "outgoing"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json, {"message": "Account not found"})

    def test_outgoing_transfer_success(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')
        
        self.app.post('/api/accounts/89092909825/transfer', data=json.dumps({
            "amount": 1000,
            "type": "incoming"
        }), content_type='application/json')
        
        response = self.app.post('/api/accounts/89092909825/transfer', data=json.dumps({
            "amount": 500,
            "type": "outgoing"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"message": "Zlecenie przyjęto do realizacji"})
        
        response = self.app.get('/api/accounts/89092909825')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["saldo"], 500)

    def test_outgoing_transfer_failure(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')
        
        response = self.app.post('/api/accounts/89092909825/transfer', data=json.dumps({
            "amount": 500,
            "type": "outgoing"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json, {"message": "Niewystarczające środki"})

    def test_express_transfer(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "saldo": 500,
            "pesel": "89092909825",
        }), content_type='application/json')
        
        response = self.app.post('/api/accounts/89092909825/transfer', data=json.dumps({
            "amount": 500,
            "type": "express"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"message": "Zlecenie przyjęto do realizacji"})
        
        response = self.app.get('/api/accounts/89092909825')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["saldo"], -1)

        response = self.app.post('/api/accounts/89092909825/transfer', data=json.dumps({
            "amount": 600,
            "type": "express"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json, {"message": "Niewystarczające środki"})

    def test_unknown_transfer_type(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')
        
        response = self.app.post('/api/accounts/89092909825/transfer', data=json.dumps({
            "amount": 500,
            "type": "unknown"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json, {"message": "Nieznany typ przelewu"})

    def test_account_count(self):
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        }), content_type='application/json')
        self.app.post('/api/accounts', data=json.dumps({
            "imie": "lars",
            "nazwisko": "ulrich",
            "pesel": "89092909826"
        }), content_type='application/json')
        response = self.app.get('/api/accounts/count')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"count": 2})"""


""""import unittest
import requests

BASE_URL = "http://127.0.0.1:5000/api"

class TestAccountCRUD(unittest.TestCase):
    def test_create_account(self):
        response = requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), {"message": "Account created"})

    def test_get_account_by_pesel(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        
        response = requests.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825",
            "saldo": 0
        })

    def test_get_account_by_pesel_not_found(self):
        response = requests.get(f"{BASE_URL}/accounts/00000000000")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

    def test_update_account(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        
        response = requests.patch(f"{BASE_URL}/accounts/89092909825", json={
            "imie": "James",
            "nazwisko": "Hetfield",
            "pesel": "89092909824",
            "saldo": 1000
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Account updated"})
        
        response = requests.get(f"{BASE_URL}/accounts/89092909824")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "imie": "James",
            "nazwisko": "Hetfield",
            "pesel": "89092909824",
            "saldo": 1000
        })

        response = requests.patch(f"{BASE_URL}/accounts/00000000000", json={
            "imie": "John",
            "nazwisko": "Doe",
            "pesel": "00000000001",
            "saldo": 500
        })
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

    def test_delete_account(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        
        response = requests.delete(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Account deleted"})
        
        response = requests.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

        response = requests.delete(f"{BASE_URL}/accounts/00000000000")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

    def test_same_PESEL(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })

        response = requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james2",
            "nazwisko": "hetfield2",
            "pesel": "89092909825"
        })
        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.json(), {"message": "Account not created, this PESEL exists in another account"})

    def test_incoming_transfer(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        
        response = requests.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "incoming"
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Zlecenie przyjęto do realizacji"})
        
        response = requests.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["saldo"], 500)

        response = requests.post(f"{BASE_URL}/accounts/00000000000/transfer", json={
            "amount": 50,
            "type": "outgoing"
        })
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

    def test_outgoing_transfer_success(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        
        requests.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 1000,
            "type": "incoming"
        })
        
        response = requests.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "outgoing"
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Zlecenie przyjęto do realizacji"})
        
        response = requests.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["saldo"], 500)

    def test_outgoing_transfer_failure(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        
        response = requests.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "outgoing"
        })
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json(), {"message": "Niewystarczające środki"})

    def test_express_transfer(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "saldo": 500,
            "pesel": "89092909825",
        })
        
        response = requests.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "express"
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Zlecenie przyjęto do realizacji"})
        
        response = requests.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["saldo"], -1)

        response = requests.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 600,
            "type": "express"
        })
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json(), {"message": "Niewystarczające środki"})

    def test_unknown_transfer_type(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        
        response = requests.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "unknown"
        })
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"message": "Nieznany typ przelewu"})

    def test_account_count(self):
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        requests.post(f"{BASE_URL}/accounts", json={
            "imie": "lars",
            "nazwisko": "ulrich",
            "pesel": "89092909826"
        })
        response = requests.get(f"{BASE_URL}/accounts/count")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"count": 2})"""

import unittest
import requests

BASE_URL = "http://127.0.0.1:5000/api"

class TestAccountCRUD(unittest.TestCase):
    def setUp(self):
        self.app = requests
        # Tworzenie kont przed każdym testem
        self.app.post(f"{BASE_URL}/accounts", json={
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825"
        })
        self.app.post(f"{BASE_URL}/accounts", json={
            "imie": "lars",
            "nazwisko": "ulrich",
            "pesel": "89092909826"
        })

    def tearDown(self):
        # Usuwanie kont po każdym teście
        self.app.delete(f"{BASE_URL}/accounts/89092909825")
        self.app.delete(f"{BASE_URL}/accounts/89092909826")

    def test_create_account(self):
        response = self.app.post(f"{BASE_URL}/accounts", json={
            "imie": "kirk",
            "nazwisko": "hammett",
            "pesel": "89092909827"
        })
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), {"message": "Account created"})

    def test_get_account_by_pesel(self):
        response = self.app.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "imie": "james",
            "nazwisko": "hetfield",
            "pesel": "89092909825",
            "saldo": 0
        })

    def test_get_account_by_pesel_not_found(self):
        response = self.app.get(f"{BASE_URL}/accounts/00000000000")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

    def test_update_account(self):
        response = self.app.patch(f"{BASE_URL}/accounts/89092909825", json={
            "imie": "James",
            "nazwisko": "Hetfield",
            "pesel": "89092909824",
            "saldo": 1000
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Account updated"})
        
        response = self.app.get(f"{BASE_URL}/accounts/89092909824")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "imie": "James",
            "nazwisko": "Hetfield",
            "pesel": "89092909824",
            "saldo": 1000
        })

        response = self.app.patch(f"{BASE_URL}/accounts/00000000000", json={
            "imie": "John",
            "nazwisko": "Doe",
            "pesel": "00000000001",
            "saldo": 500
        })
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

    def test_delete_account(self):
        response = self.app.delete(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Account deleted"})
        
        response = self.app.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

        response = self.app.delete(f"{BASE_URL}/accounts/00000000000")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

    def test_same_PESEL(self):
        response = self.app.post(f"{BASE_URL}/accounts", json={
            "imie": "james2",
            "nazwisko": "hetfield2",
            "pesel": "89092909825"
        })
        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.json(), {"message": "Account not created, this PESEL exists in another account"})

    def test_incoming_transfer(self):
        response = self.app.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "incoming"
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Zlecenie przyjęto do realizacji"})
        
        response = self.app.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["saldo"], 500)

        response = self.app.post(f"{BASE_URL}/accounts/00000000000/transfer", json={
            "amount": 50,
            "type": "outgoing"
        })
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Account not found"})

    def test_outgoing_transfer_success(self):
        self.app.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 1000,
            "type": "incoming"
        })
        
        response = self.app.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "outgoing"
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Zlecenie przyjęto do realizacji"})
        
        response = self.app.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["saldo"], 500)

    def test_outgoing_transfer_failure(self):
        response = self.app.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "outgoing"
        })
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json(), {"message": "Niewystarczające środki"})

    def test_express_transfer(self):
        self.app.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "incoming"
        })
        
        response = self.app.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "express"
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Zlecenie przyjęto do realizacji"})
        
        response = self.app.get(f"{BASE_URL}/accounts/89092909825")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["saldo"], -1)

        response = self.app.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 600,
            "type": "express"
        })
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json(), {"message": "Niewystarczające środki"})

    def test_unknown_transfer_type(self):
        response = self.app.post(f"{BASE_URL}/accounts/89092909825/transfer", json={
            "amount": 500,
            "type": "unknown"
        })
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"message": "Nieznany typ przelewu"})

    def test_account_count(self):
        response = self.app.get(f"{BASE_URL}/accounts/count")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"count": 2})

