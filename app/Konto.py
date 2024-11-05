import re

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
                print("Nowe Saldo: ", nowe_saldo)
            else:
                print("Przelew ekspresowy niemozliwy, brak środków")
        else:
            print("Nie wykonano ekspresowego przelewu, saldo niezmienione")

class KontoForCompany:
    def __init__(self, nazwa, saldo, nip):
        self.nazwa = nazwa
        self.saldo = saldo
        self.nip = self.validate_nip(nip)
        self.history = []

    def validate_nip(self, nip):
        if len(nip) != 10:
            return -1
        else: 
            return nip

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