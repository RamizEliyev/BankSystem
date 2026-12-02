class BankAccount:
    bankName = "ABB"
    countOfUsers = 0

    def __init__(self, owner, accountNumber, balance=0):
        self.owner = owner
        self.accountNumber = accountNumber
        self.balance = balance


        BankAccount.countOfUsers += 1
        self.transactions = []

    @staticmethod
    def validateAmount(amount):
        return amount > 0 

    def deposit(self,amount):
        if self.validateAmount(amount):
            self.balance += amount
            self.transactions.append(f"Deposited: {amount}")


    def withdraw(self,amount):
        if self.validateAmount(amount) and amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"withdraw: {amount}")

    def showBalance(self):
        print(f"Balance for {self.owner}: {self.balance}")

    def showTransactions(self):
        for transaction in self.transactions:
            print(transaction)

    @classmethod
    def showAllAccountCount(cls):
        print(f"Total number of accounts: {cls.countOfUsers}")

    @classmethod
    def changeBankName(cls, name):
        cls.bankName = name