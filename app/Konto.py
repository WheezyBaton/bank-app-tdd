import re
import requests
from datetime import datetime

class Konto:
    def __init__(self, imie, nazwisko, PESEL, saldo=0,rabat=None):
        self.imie = imie
        self.nazwisko = nazwisko
        self.PESEL = str(PESEL)
        self.saldo = saldo
        self.rabat = rabat
        self.history = []
        self.validate_pesel()
        if rabat:
            self.apply_discount()
        

    def validate_pesel(self):
        if len(self.PESEL) != 11:
            self.PESEL = "Niepoprawny pesel!"

    def apply_discount(self):
        if self.rabat and re.search(r"PROM_", self.rabat):
            if int(self.PESEL[2]) != 0:
                if int(self.PESEL[0:2]) < 60:
                    self.saldo += 50
                else:
                    print("Kod rabatowy niedostępny")
            else:
                self.saldo += 50
        elif self.rabat:
            print("Nieprawidłowy kod rabatowy")

    def transfer(self, kwota):
        nowe_saldo = self.saldo + kwota
        if nowe_saldo >= 0:
            self.saldo = nowe_saldo
            self.history.append(kwota)
        else:
            print("Przelew niemozliwy, brak środków")

    def fast_transfer(self, kwota):
        if kwota > 0:
            nowe_saldo = self.saldo - kwota - 1
            if nowe_saldo >= -1:
                self.saldo = nowe_saldo
                self.history.append(kwota * -1)
                self.history.append(-1)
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
        return self.ostatnie_3_transakcje_wplaty() or self.suma_ostatnich_5_transakcji_wieksza_niz(kwota)

    def ostatnie_3_transakcje_wplaty(self):
        return len(self.history) >= 3 and all(t > 0 for t in self.history[-3:])

    def suma_ostatnich_5_transakcji_wieksza_niz(self, kwota):
        return len(self.history) >= 5 and sum(self.history[-5:]) > kwota
    
    def send_history_to_email(self, email_address, smtp_client):
        subject = f"Wyciąg z dnia {datetime.now().strftime('%Y-%m-%d')}"
        text = f"Twoja historia konta to: {self.history}"
        return smtp_client.send(subject, text, email_address)
    