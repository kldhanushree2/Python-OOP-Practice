'''Payment System — Abstraction
Concept: Abstraction
Create an abstract class or interface Payment.
Implement CreditCardPayment, UPIPayment and CashPayment.
Each payment type must implement pay(amount).
The user should interact with the payment through the abstraction without depending on the internal payment
process.'''
from abc import ABC,abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class Creditcardpayment(payment):
    def pay(self,amount):
        print("paid using credit card")

class upipayment(payment):
    def pay(self,amount):
        print("paid using upi")
        
class cashpayment(payment):
    def pay(self,amount):
        print("paid using cash")
        
c=Creditcardpayment()
c.pay(15000)

u=upipayment()
u.pay(15000)

ca=cashpayment()
ca.pay(15000)