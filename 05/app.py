class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
        
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            
    def withdraw(self, amount):
        if self.__balance - amount >= 0 and amount > 0:
            self.__balance -= amount
            
    def get_balance(self):
        return self.__balance
    

account = BankAccount("Jan Kowalski", 1000)

print(account.get_balance())

account.deposit(-10)
print(account.get_balance())

account.withdraw(2000)
print(account.get_balance())

account.withdraw(-100)
print(account.get_balance())

account.deposit(500)
print(account.get_balance())

account.withdraw(10)
print(account.get_balance())    