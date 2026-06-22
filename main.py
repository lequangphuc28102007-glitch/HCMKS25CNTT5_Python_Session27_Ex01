from models import *
from database import *
from utils import *

db = AccountDatabase()

def payment_menu(db):

    account = db.current_account

    if account is None:
        print("No account.")
        return

    print("1. VNPay")
    print("2. Viettel Money")

    choice = input(
        "Choose gateway: "
    )

    amount = float(
        input("Bill amount: ")
    )

    if choice == "1":

        gateway = VNPayGateway()

    else:

        gateway = ViettelMoneyGateway()

    process_payment(
        gateway,
        account,
        amount
    )

def compare_accounts(db):

    accounts = db.get_all_accounts()

    if len(accounts) < 2:
        print(
            "Need at least "
            "2 accounts."
        )
        return

    account_a = db.current_account

    for i, account in enumerate(accounts):

        print(
            f"{i + 1}. "
            f"{account.owner_name}"
        )

    index = int(
        input(
            "Choose account: "
        )
    ) - 1

    account_b = accounts[index]

    print(
        f"A < B : "
        f"{account_a < account_b}"
    )

    print(
        f"Total balance : "
        f"{account_a + account_b:,.0f}"
    )

def apply_interest(db):

    account = db.current_account

    if isinstance(
        account,
        SavingsAccount
    ):

        account.apply_interest()

        print(
            "Interest applied."
        )

    else:

        print(
            "This account "
            "does not support interest."
        )

def transaction(db):

    account = db.current_account

    if account is None:
        print("No account.")
        return

    print("1. Deposit")
    print("2. Withdraw")

    choice = input("Choose: ")

    amount = float(
        input("Amount: ")
    )

    if choice == "1":

        account.deposit(amount)

        if isinstance(
            account,
            DigitalPremiumMixin
        ):
            reward = account.cashback_reward(
                amount
            )

            if reward > 0:
                account.deposit(reward)

        print("Deposit successful.")

    if choice == "2":

        account.withdraw(amount)

        print("Withdraw successful.")

def show_info():
    account = db.current_account
    if account is None:
        print("chưa có tài khoản nào!")
        return
    
    
    
    print("\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
    
    print(
        f"loại tài khoản: "
        f"{type(account).__name__}"
    )

    print(
        f"chủ tài khoản: "
        f"{account.owner_name}"
    )

    print(
        f"số dư:"
        f"{format_currency(account.balance)}"
    )

    if isinstance(account, SavingsAccount):
        print(
            f"Lãi suất: {account.interest_rate:.2f}% / năm"
        )

    if isinstance(account, CreditAccount):
        print(
            f"Hạn mức tín dụng: "
            f"{format_currency(account.credit_limit)}"
        )

    print("\nMRO:")

    for cls in account.__class__.__mro__:
        print(cls.__name__)


def create_new_account():
    print("\n--- CHỌN LOẠI TÀI KHOẢN ---")
    print("1.Saving Account")
    print("2.Credit Account")
    print("3.Hybrid Account")

    acc_type = input("hãy lựa chọn loại:")

    account_number = input("hãy nhập vào id có 10 số: ")

    if not account_number.isdigit() and len(account_number) == 10(account_number):
        print("mã tài khoản không hợp lệ")

    name = format_name(input("hãy nhập tên chủ:"))
    match acc_type:
        case "1":
            interest_money = float(input("hãy nhập lãi suất năm:"))
            account = SavingsAccount(account_number, name, interest_money, 0)

        case "2":
            interest_money = float(input("hãy nhập lãi suất năm:"))
            account = CreditAccount(account_number, name, interest_money, 0)
        case "3":
            interest_money = float(input("hãy nhập lãi suất năm:"))
            account = HybridAccount(account_number, name, interest_money, 0)
        case _:
            print("lựa chọn sai")
            return

    db.add_account(account)
    db.current_account = account
    print("đã tạo thành công")

while True:

    print("\n===== VIETCOMBANK DIGIBANK PRO =====")
    print("1. Open Account")
    print("2. View Account")
    print("3. Deposit / Withdraw")
    print("4. Apply Interest")
    print("5. Compare Accounts")
    print("6. Payment Gateway")
    print("7. Exit")

    choice = input(
        "Choose (1-7): "
    )
    match choice:
        case "1":
            create_new_account()

        case "2":
            show_info()

        case "3":
            transaction(db)

        case "4":
            apply_interest(db)

        case "5":
            compare_accounts(db)

        case "6":
            payment_menu(db)

        case "7":
            print("Goodbye!")
            break

        case _:
            print("Invalid choice.")