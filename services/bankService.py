from models.bankAccount import *
from payments.payment import *


class BankService: 
    def __init__(self,name):
        self.name = name
        self.accounts = []
        self.payments = [CashPayment(), CardPayment()]

    def createAccount(self, owner, accountNumber, balance=0):
        account = BankAccount(owner, accountNumber, balance)
        self.accounts.append(account)
        return account

    def showAllAccounts(self):
        for account in self.accounts:
            print(f"Account Number: {account.accountNumber}, Owner: {account.owner}, Balance: {account.balance}, Bank Name: {BankAccount.bankName}")

    def deposit(self, accountNumber, amount):
        account = self.findAccount(accountNumber)
        if account:
            account.deposit(amount)
        else:
            print("account not found")

    def withdraw(self, accountNumber, amount):
        account = self.findAccount(accountNumber)
        if account:
            account.withdraw(amount)
        else:
            print("account not found")

    def showBalance(self, accountNumber):
        account = self.findAccount(accountNumber)
        if account:
            print(f"Balance for {account.owner}: {account.balance}")
        else:
            print("account not found")

    def showTransactions(self, accountNumber):
        account = self.findAccount(accountNumber)
        if account:
            print(f"Transactions for {account.owner}:")
            for transaction in account.transactions:
                print(transaction)
        else:
            print("account not found")

    def changeBankName(self, name):
        BankAccount.changeBankName(name)

    def showTotalAccountCount(self):
        BankAccount.showAllAccountCount()


    def makePayment(self, accountNumber, amount, paymentType):
        account = self.findAccount(accountNumber)
        if account:
            if paymentType == "cash":
                payment = CashPayment()
            elif paymentType == "card":
                payment = CardPayment()
            else:
                print("invalid payment type")
                return

            processPayment(payment, amount)

    def findAccount(self, accountNumber):
        for account in self.accounts:
            if account.accountNumber == accountNumber:
                return account
        return None