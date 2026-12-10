account = {"owner": "Priya", "balance": 100}

def deposit(acc, amount):
    acc["balance"] += amount

def withdraw(acc, amount):
    if amount > acc["balance"]:
        raise ValueError("Insufficient funds")
    acc["balance"] -= amount


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

a = BankAccount("Priya", 100)
b = BankAccount("Rahul")
a.deposit(50)
print(a.balance, b.balance)  # 150 0