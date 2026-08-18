'''Bank Account — Encapsulation
Concept: Encapsulation
Create a BankAccount class with accountNumber, holderName and balance.
Requirements:
• Balance must not be directly modifiable from outside the class.
• Implement deposit() and withdraw().
• Withdrawal must fail when the balance is insufficient.
• Do not allow negative deposit or withdrawal amounts.
• Create objects and perform multiple transactions.'''
class BankAccount:
    def __init__(self,accountNumber,holderName,balance):
       self.accno=accountNumber
       self.name=holderName
       self.__bal=balance

    def get_balance(self):
            return self.__bal
    
    def set_balance(self, balance):
        if balance >= 0:
            self.__bal = balance
        else:
            print("Balance cannot be negative")

    def deposit(self,amount):
        if amount<0:
            print("Invalid amount")
        else:
            self.set_balance(self.get_balance() + amount)
            print(amount,"added")
            print("Balance:", self.get_balance())
            
    def withdraw(self,amount):
        if amount<0:
            print("Invalid amount")
        elif(amount>self.__bal):
            print("Insufficient balance")
        else:
            self.set_balance(self.get_balance() - amount)
            print(amount, "withdrawn")
            print("Balance:", self.get_balance())

def main():
    c=BankAccount(1123,"Dhanu",10000)
    c.deposit(1000)
    c.withdraw(2000)
    print("Final Balance:", c.get_balance())
    c1=BankAccount(1129,"vidhun",1000)
    c1.deposit(3000)
    c1.withdraw(5000)
    print("Final Balance:", c1.get_balance())
    
if __name__=="__main__":
    main()