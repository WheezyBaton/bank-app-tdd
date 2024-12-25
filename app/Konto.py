import re
import requests
from datetime import datetime
import os

class Konto:
    def __init__(self, imie, nazwisko, saldo, PESEL, rabat=None):
        self.imie = imie
        self.nazwisko = nazwisko
        self.saldo = saldo
        self.PESEL = PESEL
        self.rabat = rabat
        self.history = []
        self.apply_discount()

    def apply_discount(self):
        if self.rabat and re.search(r"PROM_", self.rabat):
            if int(self.PESEL[2]) != 0:
                if int(self.PESEL[0:2]) < 60:
                    self.saldo += 50
                else:
                    print("Kod rabatowy niedostępny, kod błędu: 1")
            else:
                self.saldo += 50
        elif self.rabat:
            print("Nieprawidłowy kod rabatowy, kod błędu: 2")

    def transfer(self, kwota):
        nowe_saldo = self.saldo + kwota
        if nowe_saldo >= 0:
            self.saldo = nowe_saldo
            self.history.append(kwota)
        else:
            print("Przelew niemozliwy, brak środków, kod błędu: 3")

    def fast_transfer(self, kwota):
        if kwota > 0:
            nowe_saldo = self.saldo - kwota - 1
            if nowe_saldo >= -1:
                self.saldo = nowe_saldo
                self.history.append(kwota * -1)
                self.history.append(-1)
                print("Nowe Saldo firma: ", nowe_saldo)
            else:
                print("Przelew ekspresowy niemozliwy, brak środków, kod błędu: 4")
        else:
            print("Nie wykonano ekspresowego przelewu, saldo niezmienione, kod błędu: 5")

    def zaciagnij_kredyt(self, kwota):
        if self.sprawdz_warunki_kredytu(kwota):
            self.saldo += kwota
            self.history.append(kwota)
            print("Kredyt został udzielony, kod błędu: 6")
        else:
            print("Kredyt nie został udzielony, kod błędu: 7")

    def sprawdz_warunki_kredytu(self, kwota):
        return self.ostatnie_3_transakcje_wplaty() or self.suma_ostatnich_5_transakcji_wieksza_niz(kwota)

    def ostatnie_3_transakcje_wplaty(self):
        return len(self.history) >= 3 and all(t > 0 for t in self.history[-3:])

    def suma_ostatnich_5_transakcji_wieksza_niz(self, kwota):
        return len(self.history) >= 5 and sum(self.history[-5:]) > kwota
    
    def send_history_to_email(self, email_address, smtp_client):
        subject = f"Wyciąg z dnia {datetime.now().strftime('%Y-%m-%d')}"
        text = f"Twoja historia konta to: {self.history}"
        return smtp_client.send(subject, text, email_address)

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
            print("NIP jest niezgodny z danymi z MF, kod błędu: 14", response.status_code)
            return False

    def validate_nip(self, nip):
        if len(nip) != 10:
            print("NIP jest nieprawidłowy, kod błędu: 13")
            return False
        else: 
            return True

    def transfer(self, kwota):
        nowe_saldo = self.saldo + kwota
        if nowe_saldo >= 0:
            self.saldo = nowe_saldo
            self.history.append(kwota)
        else:
            print("Przelew niemozliwy, brak środków, kod błędu: 8")

    def fast_transfer(self, kwota):
        if kwota > 0:
            nowe_saldo = self.saldo - kwota - 5
            if nowe_saldo >= -5:
                self.saldo = nowe_saldo
                self.history.append(kwota * -1)
                self.history.append(-5)
                print("Nowe Saldo firma: ", nowe_saldo)
            else:
                print("Przelew ekspresowy niemozliwy, brak środków, kod błędu: 9")
        else:
            print("Nie wykonano ekspresowego przelewu, saldo niezmienione, kod błędu: 10")

    def zaciagnij_kredyt(self, kwota):
        if self.sprawdz_warunki_kredytu(kwota):
            self.saldo += kwota
            self.history.append(kwota)
            print("Kredyt został udzielony, kod błędu: 11")
        else:
            print("Kredyt nie został udzielony, kod błędu: 12")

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
    
class AccountsRegistry:
    accounts = []

    @classmethod
    def add_account(cls, account):
        cls.accounts.append(account)

    @classmethod
    def find_account_by_pesel(cls, pesel):
        for account in cls.accounts:
            if account.PESEL == pesel:
                return account
        return None

    @classmethod
    def get_accounts_count(cls):
        return len(cls.accounts)
    
class SMTPClient: # pragma: no cover
    def send(subject, text, email_address) -> bool:
        #implementacja ktorej jeszcze nie mamy
        # return True jezeli wyslanie sie powiodło
        # return False jezeli wyslanie sie nie powiodło
        return False