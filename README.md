# Python Banking Management System

## 1. Project Overview

The Python Banking Management System is an educational, menu-driven application developed using Object-Oriented Programming in Python.

It allows users to create bank accounts, deposit money, withdraw money, view account details and maintain transaction histories.

Account information and transaction records are stored permanently using JSON files.

## 2. Project Objectives

- Understand Object-Oriented Programming.
- Implement classes, objects and constructors.
- Apply encapsulation, inheritance, polymorphism and abstraction.
- Perform banking operations.
- Store account information using JSON.
- Maintain transaction histories.

## 3. Technologies Used

- Programming Language: Python
- Data Storage: JSON
- Editor: Visual Studio Code
- Version Control: Git and GitHub

## 4. Features

1. Create Savings and Current Accounts.
2. View all bank accounts.
3. Search for an account using its account number.
4. Deposit money.
5. Withdraw money.
6. View transaction history.
7. Automatically save account information.
8. Restore account information after restarting the application.

## 5. Object-Oriented Programming Concepts

| Concept | Implementation |
|---|---|
| Classes and Objects | Bank, BankAccount, SavingsAccount and CurrentAccount |
| Encapsulation | Private account attributes |
| Inheritance | SavingsAccount and CurrentAccount inherit from BankAccount |
| Polymorphism | Different withdrawal rules for account types |
| Abstraction | Abstract BankAccount class |
| Constructors | Initialise account information |
| Methods | Deposit, withdraw and transaction operations |

## 6. Account Rules

**Savings Account**
- Maintains a minimum balance of ₹500 after withdrawals.
- Does not allow withdrawals that violate the minimum balance.

**Current Account**
- Supports an overdraft limit of ₹2,000 in this educational simulation.

## 7. Project Structure

```text
PythonBankingSystem/
│
├── main.py
├── account.py
├── bank.py
├── storage.py
├── bank_data.json
├── README.md
├── .gitignore
└── .venv/
```

Note: `bank_data.json` is generated automatically when account data is first saved. It contains runtime account information and should not be publicly uploaded.

## 8. System Architecture

The application follows a modular architecture.

- `main.py` – Provides the menu and accepts user input.
- `bank.py` – Manages multiple bank accounts and banking operations.
- `account.py` – Defines the abstract bank account and its specialised account classes.
- `storage.py` – Handles JSON data loading and saving.
- `bank_data.json` – Stores account information and transaction history locally.

### Application Flow

```text
User
  |
  v
main.py
  |
  v
Bank Management
  |
  v
BankAccount
  |
  +------ SavingsAccount
  |
  +------ CurrentAccount
  |
  v
storage.py
  |
  v
bank_data.json
```

## 9. Class Diagram

```mermaid
classDiagram
    class BankAccount {
        <<abstract>>
        -account_number
        -account_holder
        -balance
        -transactions
        +deposit()
        +withdraw()
        +get_transaction_history()
        +to_dict()
    }

    class SavingsAccount {
        +minimum_balance
        +withdraw()
        +get_account_type()
    }

    class CurrentAccount {
        +overdraft_limit
        +withdraw()
        +get_account_type()
    }

    class Bank {
        +accounts
        +create_account()
        +get_account()
        +deposit()
        +withdraw()
        +view_accounts()
        +save_all_accounts()
    }

    BankAccount <|-- SavingsAccount
    BankAccount <|-- CurrentAccount
    Bank o-- BankAccount : manages
```

## 10. How to Run the Project

### Step 1: Install Python

Install Python on your computer.

### Step 2: Open the project folder

Open the PythonBankingSystem folder in Visual Studio Code.

### Step 3: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 4: Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Run the application

```powershell
python main.py
```

## 11. Testing

The following operations were tested:

- Account creation.
- Viewing bank accounts.
- Searching for accounts.
- Depositing money.
- Withdrawing money.
- Savings account minimum balance validation.
- Transaction history.
- Account data persistence after restarting the application.
- Python syntax compilation.

## 12. Learning Outcomes

Through this project, practical experience was gained in:

- Object-Oriented Programming.
- Abstract classes and methods.
- Encapsulation, inheritance and polymorphism.
- Python functions and modular programming.
- JSON file handling.
- Exception handling.
- Version control using Git.

## 13. Conclusion

The Python Banking Management System demonstrates the practical application of Object-Oriented Programming principles through a menu-driven banking simulation.

It provides hands-on experience in designing classes, managing objects, implementing banking operations and maintaining persistent data using JSON.

**Note:** This is an educational simulation and is not intended for real financial transactions.