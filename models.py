from abc import ABC, abstractmethod

class BaseAccount(ABC):

    bank_name = "Vietcombank"
    
    def __init__(self, account_number, owner_name, balance: float = 0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance
    
    def set_balance(self, amount):
        self.__balance = amount

    @property
    def owner_name(self):
        return self._owner_name
    
    @owner_name.setter
    def owner_name(self, value):
        self._owner_name = " ".join(value.upper().split())

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def deposit(self, amount):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        
        return self.balance + other.__balance
    
    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        
        return self.balance < other.balance
    
    @staticmethod
    def _validate_account_number(account_number):
        return(account_number.isdigit() and len(account_number) == 10)
    
    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name


class SavingsAccount(BaseAccount):
    def __init__(self, account_number, owner_name, interest_rate, balance = 0):
        super().__init__(account_number, owner_name, balance)
        
        self.interest_rate = interest_rate

    def deposit(self, amount):
        self.set_balance(self.balance + amount)

    def withdraw(self, amount):
        fee = amount * 0.02
        total = amount + fee

        if total > self.balance:
            raise ValueError("insufficient balance")
        
        self.set_balance(self.balance - total)

        return fee 
    
    def apply_interest(self):
        interest = (self.balance * self.interest_rate)
        self.set_balance(self.balance + interest)
        return interest
    


class CreditAccount(BaseAccount):
    def __init__(self, account_number, owner_name, credit_limit, balance = 0):
        super().__init__(account_number, owner_name, balance)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        self.set_balanc(self.balance + amount)

    def withdraw(self, amount):
        new_balance = (self.balance - amount)

        if new_balance < -self.credit_limit:
            raise ValueError("Exceeding the allowed overdraft limit")
        
        self.set_balance(new_balance)

class DigitalPremiumMixin:
    
    def cashback_reward(self, amount):

        if amount <= 0:
            raise ValueError("amount must be positive")
        
        if amount > 5000000:
            reward = amount * 0.01

            self.set_balance(self.balance + reward)

            return reward
        
        return 0
    

class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    pass    

