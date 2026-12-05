class Payment:
    def __init__(self, amount):
        if isinstance(amount, bool):
            raise ValueError("Invalid payment amount!")

        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError("Payment amount must be a number!")

        if amount <= 0 or amount == float("inf") or amount != amount:
            raise ValueError("Payment amount must be greater than zero!")

        self.amount = amount

    def pay(self):
        raise NotImplementedError("Subclasses must implement pay()")


class CashPayment(Payment):
    def pay(self):
        print(f"Cash payment of {self.amount:.2f} AZN completed successfully!")
        return True


class CardPayment(Payment):
    def pay(self):
        print(f"Card payment of {self.amount:.2f} AZN completed successfully!")
        return True
