import requests
from datetime import datetime
import os

class KontoForCompany:
    def __init__(self, nazwa, saldo, nip):
        self.nazwa = nazwa
        self.saldo = saldo
        if self.validate_nip(nip) == False:
            self.nip = f"Podano nieprawidłowy NIP: {nip}"
        elif self.validate_nip(nip) == True:
            if self.validate_nip_in_gov(nip) == True:
                self.nip = nip
            else:
                raise ValueError("Company not registered!!")
        self.history = []

    def validate_nip_in_gov(self, nip):
        mf_url = os.getenv('BANK_APP_MF_URL', 'https://wl-test.mf.gov.pl/api/search/nip/')
        response = requests.get(f"{mf_url}{nip}?date={datetime.now().strftime('%Y-%m-%d')}")
        if response.status_code == 200:
            print("NIP jest poprawny i zgodny z danymi z MF")
            return True
        else:
            print("NIP jest niezgodny z danymi z MF", response.status_code)
            return False

    def validate_nip(self, nip):
        if len(nip) != 10:
            print("NIP jest nieprawidłowy")
            return False
        else: 
            return True

    def transfer(self, kwota):
        nowe_saldo = self.saldo + kwota
        if nowe_saldo >= 0:
            self.saldo = nowe_saldo
            self.history.append(kwota)
        else:
            print("Przelew niemozliwy, brak środków")

    def fast_transfer(self, kwota):
        if kwota > 0:
            nowe_saldo = self.saldo - kwota - 5
            if nowe_saldo >= -5:
                self.saldo = nowe_saldo
                self.history.append(kwota * -1)
                self.history.append(-5)
                print("Nowe Saldo firma: ", nowe_saldo)
            else:
                print("Przelew ekspresowy niemozliwy, brak środków")
        else:
            print("Nie wykonano ekspresowego przelewu, saldo niezmienione")

    def zaciagnij_kredyt(self, kwota):
        if self.sprawdz_warunki_kredytu(kwota):
            self.saldo += kwota
            self.history.append(kwota)
            print("Kredyt został udzielony")
        else:
            print("Kredyt nie został udzielony")

    def sprawdz_warunki_kredytu(self, kwota):
        return self.wieksze_saldo_niz_kwota_kredytu(kwota) and self.przelew_do_zusu()
    
    def wieksze_saldo_niz_kwota_kredytu(self, kwota):
        return self.saldo > kwota * 2

    def przelew_do_zusu(self):
        return -1775 in self.history
    
    def send_history_to_email(self, email_address, smtp_client):
        subject = f"Wyciąg z dnia {datetime.now().strftime('%Y-%m-%d')}"
        text = f"Historia konta Twojej firmy to: {self.history}"
        return smtp_client.send(subject, text, email_address)