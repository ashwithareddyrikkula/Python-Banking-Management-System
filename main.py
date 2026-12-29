from bank import Bank


def display_menu():

    print("\n===== PYTHON BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. View All Accounts")
    print("3. Search Account")
    print("4. Deposit Money")
    print("5. Withdraw Money")
    print("6. Transaction History")
    print("7. Exit")


def create_account(bank):

    print("\n===== CREATE ACCOUNT =====")

    account_number = input("Enter Account Number: ")
    name = input("Enter Account Holder Name: ")

    print("1. Savings Account")
    print("2. Current Account")

    choice = input("Choose Account Type: ")

    account_types = {
        "1": "savings",
        "2": "current"
    }

    account_type = account_types.get(choice)

    if account_type is None:
        print("Invalid account type.")
        return

    balance = input("Enter Initial Balance: ")

    try:
        account = bank.create_account(
            account_number,
            name,
            account_type,
            balance
        )

        print("\nAccount created successfully!")
        print("Account Number:", account.account_number)
        print("Account Holder:", account.account_holder)
        print("Account Type:", account.get_account_type())
        print("Balance:", account.balance)

    except ValueError as error:
        print("Error:", error)


def view_accounts(bank):

    print("\n===== ALL BANK ACCOUNTS =====")

    accounts = bank.view_accounts()

    if not accounts:
        print("No accounts found.")
        return

    for account in accounts:

        print("\nAccount Number:", account.account_number)
        print("Account Holder:", account.account_holder)
        print("Account Type:", account.get_account_type())
        print("Balance:", account.balance)
        print("------------------------------")


def search_account(bank):

    account_number = input("Enter Account Number: ")

    account = bank.get_account(account_number)

    if account is None:
        print("Account not found.")
        return

    print("\nAccount Found!")
    print("Account Number:", account.account_number)
    print("Account Holder:", account.account_holder)
    print("Account Type:", account.get_account_type())
    print("Balance:", account.balance)


def deposit_money(bank):

    account_number = input("Enter Account Number: ")
    amount = input("Enter Deposit Amount: ")

    if bank.deposit(account_number, amount):
        print("Money deposited successfully!")
    else:
        print("Deposit failed. Check account and amount.")


def withdraw_money(bank):

    account_number = input("Enter Account Number: ")
    amount = input("Enter Withdrawal Amount: ")

    if bank.withdraw(account_number, amount):
        print("Money withdrawn successfully!")
    else:
        print("Withdrawal failed. Check balance and account rules.")


def transaction_history(bank):

    account_number = input("Enter Account Number: ")

    transactions = bank.view_transaction_history(account_number)

    if transactions is None:
        print("Account not found.")
        return

    print("\n===== TRANSACTION HISTORY =====")

    if not transactions:
        print("No transactions found.")
        return

    for transaction in transactions:

        print("\nTransaction Type:", transaction["type"])
        print("Amount:", transaction["amount"])
        print("Balance:", transaction["balance"])
        print("Date:", transaction.get("timestamp", "Unavailable"))


def main():

    try:
        bank = Bank()
    except (ValueError, KeyError, TypeError) as error:
        print("Unable to load bank data:", error)
        return

    while True:

        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_account(bank)

        elif choice == "2":
            view_accounts(bank)

        elif choice == "3":
            search_account(bank)

        elif choice == "4":
            deposit_money(bank)

        elif choice == "5":
            withdraw_money(bank)

        elif choice == "6":
            transaction_history(bank)

        elif choice == "7":
            print("Thank you for using Python Banking System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()