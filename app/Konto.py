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