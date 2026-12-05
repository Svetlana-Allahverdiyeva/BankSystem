from dataclasses import dataclass

@dataclass
class Transaction:
    transactionID: int
    transactionType: str
    amount: float
    accountNumber: str