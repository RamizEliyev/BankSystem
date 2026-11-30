from models.bankAccount import BankAccount
class BankService:
    def __init__(self):
        self.accounts = []

    def createAccount(self, owner, accountNumber, balance=0):
        if any(a.accountNumber == accountNumber
               for a in self.accounts):
            print("Account number already exists!")
            return

        account = BankAccount(owner, accountNumber, balance)
        self.accounts.append(account)

        print("Account created successfully!")

    def findAccount(self, accountNumber):
        for account in self.accounts:
            if account.accountNumber == accountNumber:
                return account

        return None

    def transfer(self, senderNumber, receiverNumber, amount):
        sender = self.findAccount(senderNumber)
        receiver = self.findAccount(receiverNumber)

        if sender is None or receiver is None:
            print("Account not found!")
            return

        if sender == receiver:
            print("Cannot transfer to the same account!")
            return

        if sender.withdraw(amount):
            receiver.deposit(amount)
            print("Transfer completed successfully!")

    def showAllAccounts(self):
        if not self.accounts:
            print("No accounts found!")
            return

        for account in self.accounts:
            account.showBalance()