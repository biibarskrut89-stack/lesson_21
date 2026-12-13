class BankAccount:
    def __init__(self,balance):
        self.balance = balance
    def deposit(self,amount):
        self.balance +=amount
        print(f"Пополнени на {amount} сом.Новый баланс: {self.balance} сом.")
bank = BankAccount(5000)
bank.deposit(2000)
