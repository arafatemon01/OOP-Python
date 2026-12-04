class BankAccount :
    def __init__ (self, balance):
        self.__balance = balance

    #getter
    def get_balance (self):
        return self.__balance

    def set_balance (self, new_balance):
        if new_balance >= 0:
            self.__balance = new_balance
        else:
            print("Invalid balance")

account = BankAccount (50000)
print ("Old balance: ", account.get_balance())

account.set_balance(8000)

print ("New Balance : ", account.get_balance())