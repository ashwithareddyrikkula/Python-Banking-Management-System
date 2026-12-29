from account import SavingsAccount, CurrentAccount
from storage import load_accounts, save_accounts


class Bank:

    def __init__(self):
        self.accounts = {}
        self.load_saved_accounts()

    # Restore saved accounts
    def load_saved_accounts(self):

        records = load_accounts()

        for record in records:

            account_type = record["account_type"]

            account_classes = {
                "savings": SavingsAccount,
                "current": CurrentAccount
            }

            account_class = account_classes.get(account_type)

            if account_class is None:
                continue

            account = account_class(
                record["account_number"],
                record["account_holder"],
                record["balance"],
                record.get("transactions", [])
            )

            self.accounts[account.account_number] = account

    # Save all accounts
    def save_all_accounts(self):

        records = [
            account.to_dict()
            for account in self.accounts.values()
        ]

        save_accounts(records)

    # Create account
    def create_account(self, account_number, name,
                       account_type, balance):

        account_number = str(account_number).strip()
        name = str(name).strip()
        account_type = str(account_type).lower().strip()

        if account_number in self.accounts:
            raise ValueError("Account number already exists.")

        if not name:
            raise ValueError("Account holder name is required.")

        try:
            balance = float(balance)
        except (TypeError, ValueError):
            raise ValueError("Enter a valid initial balance.")

        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        if account_type == "savings":

            account = SavingsAccount(
                account_number, name, balance
            )

        elif account_type == "current":

            account = CurrentAccount(
                account_number, name, balance
            )

        else:
            raise ValueError("Invalid account type.")

        self.accounts[account_number] = account
        self.save_all_accounts()

        return account

    # Find account
    def get_account(self, account_number):

        return self.accounts.get(str(account_number).strip())

    # View all accounts
    def view_accounts(self):

        return list(self.accounts.values())

    # Deposit money
    def deposit(self, account_number, amount):

        account = self.get_account(account_number)

        if account is None:
            return False

        if account.deposit(amount):
            self.save_all_accounts()
            return True

        return False

    # Withdraw money
    def withdraw(self, account_number, amount):

        account = self.get_account(account_number)

        if account is None:
            return False

        if account.withdraw(amount):
            self.save_all_accounts()
            return True

        return False

    # Get transaction history
    def view_transaction_history(self, account_number):

        account = self.get_account(account_number)

        if account is None:
            return None

        return account.get_transaction_history()