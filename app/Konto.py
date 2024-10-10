import re

class Konto:
    def __init__(self, imie, nazwisko, PESEL, rabat = None):
        self.imie = imie
        self.nazwisko = nazwisko
        self.saldo = 0
        self.PESEL = PESEL
        self.rabat = rabat
        if re.search(r"PROM_", rabat):
            if PESEL[2] != 0:
                if PESEL[0:1] > 60:
                    self.saldo + 50
                else:
                    print("Kod rabatowy niedostępny")
            else:
                self.saldo + 50
        else:
            print("Nieprawidłowy kod rabatowy")
        