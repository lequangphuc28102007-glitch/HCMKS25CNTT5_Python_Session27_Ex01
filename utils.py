from models import BaseAccount

def format_currency(amount):
    return f"{amount:,.0f} VND"

def format_name(name):
    return " ".join(name.strip().upper().split())

def validate_positive_amount(amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    
    return True

class VNPayGateway:
    def excute_pay(self, account, amount):
        print(
            f"[VNPay] Processing payment "
            f"for {account.account_number}"
            )
        
        account.withdraw(amount)

class ViettelMoneyGateway:
    def excute_pay(self, account, amount):
        print(
            f"[Viettel Money] Processing payment "
            f"for {account.account_number}"
            )
        
        account.withdraw(amount)

def process_payment(payment_gateway, account, amount):
        try:
            payment_gateway.excute_pay(
                account, amount
            )
        except AttributeError:
            print(
                "Invalid payment gateway "
            "or gateway not integrated."
            )