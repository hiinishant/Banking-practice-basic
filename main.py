from datetime import datetime

time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

class Bank:
    account_counter=1000
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        Bank.account_counter+=1
        self.account_number=Bank.account_counter

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Enter valid amount")

        self.balance += amount

        with open("transaction.txt", "a") as f:
            f.write(f"{time} | {self.owner} deposited {amount}. Balance: {self.balance}\n")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            raise ValueError("Invalid amount")

        self.balance -= amount

        with open("transaction.txt", "a") as f:
            f.write(f"{time} | {self.owner} withdrew {amount}. Balance: {self.balance}\n")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.balance:
            raise ValueError("Invalid amount")

        self.withdraw(amount)
        other.deposit(amount)

        with open("transaction.txt", "a") as f:
            f.write(f"{time} | {self.owner} transferred {amount} to {other.owner}. Balance: {self.balance}\n")


b1 = Bank("Nishant",1000)
b1.deposit(500)

b2 = Bank("Rishabh",2000)
b2.deposit(200)
b2.withdraw(100)

b2.transfer(b1,500)