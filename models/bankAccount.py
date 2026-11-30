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
        return isinstance(amount, (int, float)) and not isinstance(amount, bool) and amount > 0

    def deposit(self, amount):
        if BankAccount.validateAmount(amount):
            self.balance += amount
            self.transactions.append(f"Deposited: {amount} AZN")
            print(f"{amount} AZN successfully deposited.")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if not BankAccount.validateAmount(amount):
            print("Invalid amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn: {amount} AZN")
            print(f"{amount} AZN successfully withdrawn.")

    def showBalance(self):
        print(f"Current balance: {self.balance} AZN")

    def showTransactions(self):
        if not self.transactions:
            print("No transactions yet.")
        else:
            for transaction in self.transactions:
                print(transaction)

    @classmethod
    def showAllAccountCount(cls):
        print(f"Total accounts: {cls.countOfUsers}")

    @classmethod
    def changeBankName(cls, name):
        cls.bankName = name
        print(f"Bank name changed to: {cls.bankName}")

