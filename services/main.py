import sys,os # Ilk 2 setri no module named "models" xetasi verdiyi ucun Ai den alib yazdim.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.bankAccount import *
from payments.payment import *
from services.bankService import *
from models.transaction import *


class BankApp:
        def __init__(self,name):
            self.bank = BankService(name)

        def menu(self):
            print(
                '''
        *************************  BANK SYSTEM   ***************************


        ________________________________________________________________________________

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


        ________________________________________________________________________________
                '''
            )
        def app(self):
            while True:
                self.menu()
                try:
                    
                        choice = int(input('enter your choice: '))

                        if choice == 1:
                            accountNumber = int(input('enter account number: '))
                            owner = input('enter account owner: ')
                            balance = float(input('enter initial balance: '))
                            self.bank.createAccount(owner, accountNumber, balance)


                        elif choice == 2:
                            self.bank.showAllAccounts()

                        elif choice == 3:
                            accountNumber = int(input("enter account number: "))
                            amount = float(input("enter deposit amount: "))
                            self.bank.deposit(accountNumber, amount)

                        elif choice == 4:
                            accountNumber = int(input("enter account number: "))
                            amount = float(input("enter withdrawal amount: "))
                            self.bank.withdraw(accountNumber, amount)

                        elif choice == 5:
                            accountNumber = int(input("enter account number: "))
                            self.bank.showBalance(accountNumber)

                        elif choice == 6:
                            accountNumber = int(input("enter account number: "))
                            self.bank.showTransactions(accountNumber)

                        elif choice == 7:
                            name = input("enter new bank name: ")
                            self.bank.changeBankName(name)

                        elif choice == 8:
                            self.bank.showTotalAccountCount()

                        elif choice == 9:
                            accountNumber = int(input("enter account number: "))
                            amount = float(input("enter payment amount: "))
                            paymentType = input("enter payment type (cash/card): ")
                            self.bank.makePayment(accountNumber, amount, paymentType)

                        elif choice == 0:
                            print('''
                *************************   CLOSED PROGRAM........!******************************
                *********************************************************************************************************************                      ***************************
                **********************************************************************************                        ***************************  
                            ''')
                            break
                except Exception as e:
                    print('ERROR!' ,e)


bankApp = BankApp("BANK SYSTEM")
bankApp.app()