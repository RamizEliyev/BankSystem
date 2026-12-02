from models.bankAccount import *

class Payment:
    def pay(self,amount):
        pass

class CashPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} in cash")

class CardPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} with card")

def processPayment(payment, amount):
    payment.pay(amount)

payments = [CashPayment(), CardPayment()]