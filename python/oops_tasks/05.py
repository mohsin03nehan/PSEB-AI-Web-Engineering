# Bank account with history

class BankAccount:
    def __init__(self):
        self.balance = 0
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return
        self.balance += amount
        self.history.append(f"Deposited: Rs. {amount}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance for withdrawal.")
            return
        self.balance -= amount
        self.history.append(f"Withdrew: Rs. {amount}")

    def get_balance(self):
        return self.balance

    def show_history(self):
        print("Transaction History:")
        for entry in self.history:
            print(entry)

account = BankAccount()
account.deposit(1000)
account.deposit(-500)
account.withdraw(500)
account.withdraw(600)
balance = ("Balance :" , account.get_balance())

account.show_history()




