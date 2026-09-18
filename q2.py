class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)

print("Initial Balance:", account.get_balance())

account.deposit(2000)
print("Balance:", account.get_balance())

account.withdraw(1000)
print("Balance:", account.get_balance())