class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def __add__(self, other):
        return BankAccount(self.balance + other.balance)

    def __str__(self):
        return f"BankAccount: {self.balance}"

a = BankAccount(670)
b = BankAccount(500)
print(a + b)
