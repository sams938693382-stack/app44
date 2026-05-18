class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, money):
        self.balance += money
        self.history.append(f"+{money}")

    def withdraw(self, money):
        if self.balance >= money:
            self.balance -= money
            self.history.append(f"-{money}")
        else:
            print("Yetarli pul yoq")

    def transfer(self, other, money):
        if self.balance >= money:
            self.balance -= money
            other.balance += money
            print("Transfer boldi")

    def show(self):
        print(self.owner, self.balance)

    def show_history(self):
        for i in self.history:
            print(i)

    def bonus(self):
        self.balance += 1000

    def reset(self):
        self.balance = 0


a = BankAccount("Ali", 1000)
b = BankAccount("Vali", 500)

a.deposit(200)
a.withdraw(100)
a.transfer(b, 150)
a.show()
a.show_history()