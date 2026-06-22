from models import *
from utils import *
class AccountDatabase:
    def __init__(self):
        self.accounts = [
        SavingsAccount(
            "0123456789",
            "HOANG VAN DUC",
            10_000_000,
            0.06
        ),

        SavingsAccount(
            "0987654321",
            "TRAN THI BINH",
            15_000_000,
            0.05
        ),

        CreditAccount(
            "1111111111",
            "NGUYEN VAN AN",
            0,
            20_000_000
        ),

        CreditAccount(
            "2222222222",
            "LE THI HOA",
            -5_000_000,
            30_000_000
        ),

        HybridAccount(
            "3333333333",
            "PHAM QUOC BAO",
            12_000_000,
            0.07
        )
    ]
        
        self.current_account = None

    def add_account(self, account):
        self.accounts.append(account)

    def find_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None
    
    def set_current_account(self, account_number):

        account = self.find_account(account_number)

        if account:
            self.current_account = account
            return True
        
        return False
    def get_all_accounts(self):
        return self.accounts
    
    
