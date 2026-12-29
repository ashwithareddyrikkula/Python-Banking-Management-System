from abc import ABC, abstractmethod
from datetime import datetime
import math


class BankAccount(ABC):

    allow_negative_balance = False

    def __init__(self, account_number, account_holder,
                 initial_balance=0, transactions=None):

        account_number = str(account_number).strip()
        account_holder = str(account_holder).strip()

        if not account_number:
            raise ValueError("Account number is required.")

        if not account_holder:
            raise ValueError("Account holder name is required.")

        try:
            initial_balance = float(initial_balance)
        except (TypeError, ValueError):
            raise ValueError("Invalid initial balance.")

        if not math.isfinite(initial_balance):
            raise ValueError("Invalid initial balance.")

        if initial_balance < 0 and not self.allow_negative_balance:
            raise ValueError("Initial balance cannot be negative.")

        self.__account_number = account_number
        self.__account_holder = account_holder
        self.__balance = round(initial_balance, 2)

        if transactions is None:
            self.__transactions = []

            self._record_transaction(
                initial_balance, "Account Created"
            )
        else:
            self.__transactions = [
                item.copy() for item in transactions
            ]

    @property
    def account_number(self):
        return self.__account_number

    @property
    def account_holder(self):
        return self.__account_holder

    @property
    def balance(self):
        return self.__balance

    @staticmethod
    def valid_amount(amount):
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            return None

        if not math.isfinite(amount) or amount <= 0:
            return None

        return round(amount, 2)

    def _record_transaction(self, amount, transaction_type):

        self.__balance = round(self.__balance + amount, 2)

        self.__transactions.append({
            "type": transaction_type,
            "amount": round(abs(amount), 2),
            "balance": self.__balance,
            "timestamp": datetime.now().isoformat(
                timespec="seconds"
            )
        })

    def deposit(self, amount):

        amount = self.valid_amount(amount)

        if amount is None:
            return False

        self._record_transaction(amount, "Deposit")
        return True

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def get_account_type(self):
        pass

    @abstractmethod
    def account_type_key(self):
        pass

    def get_transaction_history(self):
        return [
            transaction.copy()
            for transaction in self.__transactions
        ]

    def to_dict(self):

        return {
            "account_number": self.__account_number,
            "account_holder": self.__account_holder,
            "balance": self.__balance,
            "account_type": self.account_type_key(),
            "transactions": self.get_transaction_history()
        }


class SavingsAccount(BankAccount):

    minimum_balance = 500

    def get_account_type(self):
        return "Savings Account"

    def account_type_key(self):
        return "savings"

    def withdraw(self, amount):

        amount = self.valid_amount(amount)

        if amount is None:
            return False

        if self.balance - amount < self.minimum_balance:
            return False

        self._record_transaction(-amount, "Withdrawal")
        return True


class CurrentAccount(BankAccount):

    overdraft_limit = 2000
    allow_negative_balance = True

    def get_account_type(self):
        return "Current Account"

    def account_type_key(self):
        return "current"

    def withdraw(self, amount):

        amount = self.valid_amount(amount)

        if amount is None:
            return False

        if amount > self.balance + self.overdraft_limit:
            return False

        self._record_transaction(-amount, "Withdrawal")
        return True