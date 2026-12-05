from models.bankAccount import BankAccount
from payments.payment import CashPayment, CardPayment

class BankService:
    def __init__(self):
        self.accounts = []

    def createAccount(self, owner, accountNumber, balance=0):
        try:
            if not isinstance(accountNumber, str) or not accountNumber.strip():
                print("Invalid account number!")
                return None
            
            for account in self.accounts:
                if account.accountNumber == accountNumber.strip():
                    print("Account number already exists!")
                    return None

            account = BankAccount(owner, accountNumber, balance)
            self.accounts.append(account)

            print("Bank account created successfully!")
            return account

        except (ValueError, AttributeError) as error:
            print(f"Error: {error}")
            return None

    def showAllAccounts(self):
        if not self.accounts:
            print("No accounts available!")
            return

        for account in self.accounts:
            account.showBalance()
            print("-" * 30)

    def deposit(self, accountNumber, amount):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found!")
            return False

        return account.deposit(amount)

    def withdraw(self, accountNumber, amount):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found!")
            return False

        return account.withdraw(amount)

    def showBalance(self, accountNumber):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found!")
            return False

        account.showBalance()
        return True

    def showTransactions(self, accountNumber):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found!")
            return False

        account.showTransactions()
        return True

    def findAccount(self, accountNumber):
        if not isinstance(accountNumber, str) or not accountNumber.strip():
            return None

        for account in self.accounts:
            if account.accountNumber == accountNumber.strip():
                return account

        return None

    def makePayment(self, accountNumber, payment):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found!")
            return False

        if not isinstance(payment, (CashPayment, CardPayment)):
            print("Invalid payment type!")
            return False

        if payment.amount > account.balance:
            print("Insufficient balance!")
            return False

        if account.withdraw(payment.amount):
            return payment.pay()

        return False
