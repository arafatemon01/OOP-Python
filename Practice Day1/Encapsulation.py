class BankAccount:
    def __init__(self, name, balance):
        self.name = name  # public
        self._account_type = "Savings"  #protected
        self.__balance = balance  # private

    def deposit (self, amount):
        if amount > 0:
            self.__balance += amount
            print ("Deposite successful!")
        else:
            print("Invalid amount")

    def withdraw (self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print ("Withdrawal successful!")
        else:
            print ("Insufficient balance")

    def show_balance (self):
        print (f"Balance : {self.__balance}")

account = BankAccount ("Arafat", 5000)
print (account.name)

account.deposit (2000)
account.withdraw (1000)

account.show_balance ()