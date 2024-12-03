import unittest
import json
from app.api import app
from app.Konto import AccountsRegistry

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
            "saldo": 1000
        }), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"message": "Account updated"})
        
        response = self.app.get('/api/accounts/89092909825')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {
            "imie": "James",
            "nazwisko": "hetfield",
            "pesel": "89092909825",
            "saldo": 1000
        })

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
            "pesel": "89092909825"
        }), content_type='application/json')
        
        response = self.app.post('/api/accounts/89092909825/transfer', data=json.dumps({
            "amount": 500,
            "type": "express"
        }), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"message": "Zlecenie przyjęto do realizacji"})
        
        response = self.app.get('/api/accounts/89092909825')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["saldo"], 500)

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