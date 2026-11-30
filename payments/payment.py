class Payment:
    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        pass


class CashPayment(Payment):
    def pay(self):
        print(f"Cash payment: {self.amount} AZN")


class CardPayment(Payment):
    def pay(self):
        print(f"Card payment: {self.amount} AZN")