# Banking System in Python

A simple command-line banking system developed in Python to practice Object-Oriented Programming concepts, Git, Docker, and VS Code.

## Project Overview

This project simulates a basic banking system where users can create customers, create checking accounts, make deposits, make withdrawals, view account statements, and list accounts by customer.

The project was built as a learning exercise focused on clean structure and core OOP concepts. (DIO Bootcamp)

## Features

- Create a new customer
- Create a new checking account for an existing customer
- List accounts by customer SS Number
- Make deposits
- Make withdrawals
- View account statement
- Store transaction history during program execution
- Apply withdrawal rules:
  - Maximum withdrawal amount: `$500.00`
  - Maximum number of withdrawals: `3`

## Technologies Used

- Python
- Docker
- Docker Compose
- Git
- GitHub
- VS Code

## Object-Oriented Programming Concepts Used

### Encapsulation

The project uses protected attributes with `_`, such as:

```python
_balance
_accounts
_history
_customer
```

This shows that these attributes should be handled internally by the class instead of being changed directly from outside.

For example, the account balance should not be changed directly. It should only be updated through methods such as:

```python
deposit()
withdraw()
```

### Properties

The project uses `@property` to allow controlled access to protected attributes.

Example:

```python
@property
def balance(self):
    return self._balance
```

This allows the program to read the balance using:

```python
account.balance
```

without directly accessing:

```python
account._balance
```

### Inheritance

The project uses inheritance to represent relationships between classes.

Examples:

```python
class IndividualCustomer(Customer)
class CheckingAccount(Account)
class Deposit(Transaction)
class Withdrawal(Transaction)
```

This means:

- `IndividualCustomer` is a type of `Customer`
- `CheckingAccount` is a type of `Account`
- `Deposit` is a type of `Transaction`
- `Withdrawal` is a type of `Transaction`

### Polymorphism

Polymorphism is used in the `make_transaction()` method:

```python
def make_transaction(self, account, transaction):
    transaction.register(account)
```

The same method can work with different transaction types, such as `Deposit` and `Withdrawal`.

Each transaction knows how to execute its own behavior.

### Abstract Class / Interface Concept

The `Transaction` class uses `ABC` and `abstractmethod`:

```python
class Transaction(ABC):
```

This makes `Transaction` an abstract class.

In this project, it works like an interface because it defines a contract that all transaction classes must follow.

Every transaction must implement:

```python
amount
register()
```

### Class Method

The `Account` class includes a class method:

```python
@classmethod
def create_account(cls, account_number: int, customer: Customer):
    return cls(account_number=account_number, customer=customer)
```

This method belongs to the class, not to an existing account object.

It uses `cls` instead of `self` because the account does not exist yet.

### Method Overriding

The `CheckingAccount` class overrides the `withdraw()` method from `Account`.

This allows the checking account to add specific withdrawal rules before calling the original withdraw behavior from the parent class.

## Project Structure

```text
banking-system-python/
│
├── README.md
├── Dockerfile
├── docker-compose.yml
└── src/
    └── main.py
```

## How to Run the Project with Docker

Make sure Docker Desktop is open and running.

Then, in the project root folder, run:

```bash
docker compose up --build
```

## How to Use the System

When the program starts, you will see this menu:

```text
================ MENU ================
[d]  Deposit
[w]  Withdraw
[s]  Statement
[na] New Account
[la] List Accounts
[nu] New User
[q]  Quit
```

Recommended test flow:

```text
1. Choose nu to create a new user
2. Choose na to create a new account for that user
3. Choose d to make a deposit
4. Choose w to make a withdrawal
5. Choose s to view the statement
6. Choose la to list accounts by customer
7. Choose q to quit
```

## Important Notes

This project stores data only in memory.

That means customers, accounts, balances, and transactions are lost when the program stops.

A future improvement would be to add a database or file storage.

## Possible Future Improvements

- Save data in a database
- Add login/authentication
- Add transfer between accounts
- Add savings account
- Improve error handling for invalid numeric inputs

## Learning Goal

The main goal of this project is to practice Python programming and Object-Oriented Programming concepts through a real-world inspired banking system.