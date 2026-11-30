import os
import sys

sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.transaction import Transaction
from models.bankAccount import BankAccount
from payments.payment import Payment,CashPayment,CardPayment
from services.bankService import BankService


def main():
    bank = BankService()

    while True:
        print("""
===== ABB BANK SYSTEM =====

1. Create Bank Account
2. Show All Accounts
3. Deposit
4. Withdraw
5. Show Balance
6. Show Transactions
7. Change Bank Name
8. Show Total Account count
9. Make Payment

0. Exit
""")

        choice = input("Choose an option: ")

        if choice == "1":
            owner = input("Enter owner name: ")
            accountNumber = input("Enter account number: ")
            bank.createAccount(owner, accountNumber)

        elif choice == "2":
            bank.showAllAccounts()

        elif choice == "3":
            number = input("Enter account number: ")
            account = bank.findAccount(number)

            if account:
                amount = float(input("Enter amount: "))
                account.deposit(amount)
            else:
                print("Account not found!")

        elif choice == "4":
            number = input("Enter account number: ")
            account = bank.findAccount(number)

            if account:
                amount = float(input("Enter amount: "))
                account.withdraw(amount)
            else:
                print("Account not found!")

        elif choice == "5":
            number = input("Enter account number: ")
            account = bank.findAccount(number)

            if account:
                account.showBalance()
            else:
                print("Account not found!")

        elif choice == "6":
            number = input("Enter account number: ")
            account = bank.findAccount(number)

            if account:
                account.showTransactions()
            else:
                print("Account not found!")

        elif choice == "7":
            name = input("Enter new bank name: ")
            BankAccount.changeBankName(name)

        elif choice == "8":
            BankAccount.showAllAccountCount()

        elif choice == "9":
            number = input("Enter account number: ")
            account = bank.findAccount(number)

            if account:
                amount = float(input("Enter payment amount: "))

                print("1. Cash Payment")
                print("2. Card Payment")

                paymentChoice = input("Choose payment type: ")

                if paymentChoice == "1":
                    payment = CashPayment(account, amount)
                    payment.pay()

                elif paymentChoice == "2":
                    payment = CardPayment(account, amount)
                    payment.pay()

                else:
                    print("Invalid payment choice!")

            else:
                print("Account not found!")

        elif choice == "0":
            print("Thank you for using ABB Bank!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()