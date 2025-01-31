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