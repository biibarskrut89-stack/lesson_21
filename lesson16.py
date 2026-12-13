class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Недостаточно средств")
        else:
            self.balance = self.balance - amount

# проверка как работает
acc = BankAccount("Вася", 100)
acc.deposit(50)
print(acc.balance)
acc.withdraw(200)
acc.withdraw(30)
print(acc.balance)
