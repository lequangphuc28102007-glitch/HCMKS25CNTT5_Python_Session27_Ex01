from models import *
from main import *

acc = SavingsAccount(
    "0123456789",
    "HOANG VAN DUC",
    9_000_000,
    0.06
)

print(acc.balance)

acc.apply_interest()

print(acc.balance)


