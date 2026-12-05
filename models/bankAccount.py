from models.transaction import Transaction

class BankAccount:
    bankName = "ABB"
    countOfUsers = 0

    def __init__(self, owner, accountNumber, balance=0):
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Owner name cannot be empty!")

        if not isinstance(accountNumber, str) or not accountNumber.strip():
            raise ValueError("Account number cannot be empty!")

        if isinstance(balance, bool):
            raise ValueError("Balance must be a number!")
        
        try:
            balance = float(balance)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("Balance must be a number!")

        if balance < 0 or balance == float("inf") or balance != balance:
            raise ValueError("Invalid balance!")

        self.owner = owner.strip()
        self.accountNumber = accountNumber.strip()
        self.balance = balance

        BankAccount.countOfUsers += 1
        self.transactions = []

    @staticmethod
    def validateAmount(amount):
        if isinstance(amount, bool):
            return False

        try:
            amount = float(amount)
            return amount > 0 and amount < float("inf")
        except (ValueError, TypeError, OverflowError):
            return False

    def deposit(self, amount):
        if not self.validateAmount(amount):
            print("Invalid amount!")
            return False

        amount = float(amount)

        if self.balance + amount == float("inf"):
            print("Amount is too large!")
            return False

        self.balance += amount

        transaction = Transaction(
            len(self.transactions) + 1,
            "Deposit",
            amount,
            self.accountNumber
        )

        self.transactions.append(transaction)

        print(f"{amount:.2f} AZN deposited successfully!")
        return True

    def withdraw(self, amount):
        if not self.validateAmount(amount):
            print("Invalid amount!")
            return False

        amount = float(amount)

        if amount > self.balance:
            print("Insufficient balance!")
            return False

        self.balance -= amount

        transaction = Transaction(
            len(self.transactions) + 1,
            "Withdraw",
            amount,
            self.accountNumber
        )

        self.transactions.append(transaction)

        print(f"{amount:.2f} AZN withdrawn successfully!")
        return True

    def showBalance(self):
        print(f"""
        Owner: {self.owner}
        Account Number: {self.accountNumber}
        Balance: {self.balance:.2f} AZN
        """)

    def showTransactions(self):
        if not self.transactions:
            print("No transactions available!")
            return

        for transaction in self.transactions:
            print(transaction)

    @classmethod
    def showAllAccountCount(cls):
        print(f"Total Account Count: {cls.countOfUsers}")

    @classmethod
    def changeBankName(cls, name):
        if not isinstance(name, str) or not name.strip():
            print("Invalid bank name!")
            return False

        cls.bankName = name.strip()
        print(f"Bank name changed successfully: {cls.bankName}")
        return True
