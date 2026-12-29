class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)

    def show_balance(self):
        print("Current Balance:", self.balance)

acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(2000)
acc.withdraw(300)
acc.show_balance()
