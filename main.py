from models.bankAccount import BankAccount
from services.bankService import BankService
from payments.payment import CashPayment, CardPayment

bank = BankService()

while True:

    print("""
========== ABB BANK SYSTEM ==========

1. Create Bank Account
2. Show All Accounts
3. Deposit
4. Withdraw
5. Show Balance
6. Show Transactions
7. Change Bank Name
8. Show Total Account Count
9. Make Payment

0. Exit

======================================
""")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        owner = input("Enter account owner name: ")
        accountNumber = input("Enter account number: ")
        balance = input("Enter initial balance (default 0): ").strip()

        if not balance:
            balance = 0

        bank.createAccount(owner, accountNumber, balance)

    elif choice == "2":
        bank.showAllAccounts()

    elif choice == "3":
        accountNumber = input("Enter account number: ")
        amount = input("Enter deposit amount: ")

        bank.deposit(accountNumber, amount)

    elif choice == "4":
        accountNumber = input("Enter account number: ")
        amount = input("Enter withdrawal amount: ")

        bank.withdraw(accountNumber, amount)

    elif choice == "5":
        accountNumber = input("Enter account number: ")

        bank.showBalance(accountNumber)

    elif choice == "6":
        accountNumber = input("Enter account number: ")

        bank.showTransactions(accountNumber)

    elif choice == "7":
        newBankName = input("Enter new bank name: ")

        BankAccount.changeBankName(newBankName)

    elif choice == "8":
        BankAccount.showAllAccountCount()

    elif choice == "9":
        accountNumber = input("Enter account number: ")

        print("""
        1. Cash Payment
        2. Card Payment
        """)

        paymentChoice = input("Choose payment method: ").strip()
        amount = input("Enter payment amount: ")

        try:
            if paymentChoice == "1":
                payment = CashPayment(amount)

            elif paymentChoice == "2":
                payment = CardPayment(amount)

            else:
                print("Invalid payment choice!")
                continue

            bank.makePayment(accountNumber, payment)

        except (ValueError, TypeError, OverflowError) as error:
            print(f"Payment Error: {error}")

    elif choice == "0":
        print("Thank you for using ABB Bank System!")
        break

    else:
        print("Invalid menu choice! Please try again.")