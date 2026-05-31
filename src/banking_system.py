from abc import ABC, abstractmethod # Used to create Abstract Class (Interface)
from datetime import datetime
import textwrap


def menu():
    menu_text = """
    === MENU =================================================
    [d]\tDeposit
    [w]\tWithdraw
    [s]\tStatement
    [na]\tNew Account
    [la]\tList Accounts
    [nu]\tNew User
    [q]\tQuit
    => """
    return input(textwrap.dedent(menu_text)).strip().lower()


# Represents a generic customer in the banking system
# It has common attributes and methods that can be shared by different types of customers (IndividualCustomer, BusinessCustomer)
class Customer:
    def __init__(
        self, 
        address: str
    ):

        # Using _ to declare private attributes, but in Python it is just a convention.
        # Encapsulation: The address and accounts attributes can only be accessed through the defined properties and methods.
        self._address = address
        self._accounts = []     # Each customer can have multiple accounts.

    # Allows read-only access to the address or accounts attributes
    # Prevents direct modification from outside the class.
    @property
    def address(self):
        return self._address

    @property
    def accounts(self):
        return self._accounts

    # Polymorphism: The make_transaction method can work with any type of Transaction (Deposit, Withdrawal, etc.) without needing to know the specific type of transaction.
    # Can execute different behaviors based on the type of transaction.
    def make_transaction(self, account, transaction):
        transaction.register(account)

    # Encapsulation: Allows adding accounts to the customer's list of accounts without exposing the internal structure of how accounts are stored.
    def add_account(self, account):
        self._accounts.append(account)

# Inheritance: IndividualCustomer inherits from Customer
# It can use all the attributes and methods defined in the Customer class
# It can also add specific attributes like name, ss, and birth_date
class IndividualCustomer(Customer):
    def __init__(
        self, 
        name: str, 
        ss: str, 
        birth_date: str, 
        address: str
    ):

        # Inheritance: IndividualCustomer class calls the constructor of the Customer class.
        # Without this call, the address attribute and accounts list would not be initialized for IndividualCustomer instances.
        super().__init__(address)
        
        # Using _ to declare private attributes, but in Python it is just a convention.
        # Encapsulation: The name, ss, and birth_date attributes can only be accessed through the defined properties and methods.
        self._name = name
        self._ss = ss
        self._birth_date = birth_date

    # Allows read-only access to the name, ss, and birth_date attributes
    # Prevents direct modification from outside the class.
    @property
    def name(self):
        return self._name

    @property
    def ss(self):
        return self._ss

    @property
    def birth_date(self):
        return self._birth_date

# Represents a generic bank account in the banking system
# It has common attributes and methods that can be shared by different types of accounts (CheckingAccount, SavingsAccount)
class Account:
    def __init__(
        self, 
        account_number: int, 
        customer: Customer, 
        balance: float = 0.0
    ):

        self._account_number = account_number
        self._account_agency = "0001"
        self._customer = customer
        self._balance = balance
        self._history = History()

    # Class method to create a new account for a customer
    # We use cls instead of self because no account object exists yet.
    @classmethod
    def create_account(cls, account_number: int, customer: Customer):
        return cls(account_number=account_number, customer=customer)

    @property
    def account_number(self):
        return self._account_number

    @property
    def account_agency(self):
        return self._account_agency

    @property
    def customer(self):
        return self._customer

    @property
    def balance(self):
        return self._balance

    @property
    def history(self):
        return self._history

    # The register() method uses the information (True or False) to know if it must add the transaction or not in the history
    def deposit(self, amount: float):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False

        self._balance += amount
        print(f"Deposit completed successfully. Current balance: ${self._balance:.2f}")
        return True

    # The register() use the information (True or False) to know if must add the transaction or not in the history
    def withdraw(self, amount: float):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False

        if amount > self._balance:
            print("Insufficient balance.")
            return False

        self._balance -= amount
        print(f"Withdrawal completed successfully. Current balance: ${self._balance:.2f}")
        return True

# Inheritance: CheckingAccount inherits from Account
# It can use all the attributes and methods defined in the Account class
class CheckingAccount(Account):
    def __init__(
        self,
        account_number: int,
        customer: Customer,
        withdrawal_limit_amount: float = 500.0,
        withdrawal_limit_quantity: int = 3
    ):

        # Inheritance: CheckingAccount class calls the constructor of the Account class.
        # Without this call, the account_number, account_agency, customer, and other attributes would not be initialized.
        super().__init__(account_number, customer)

        self._withdrawal_limit_amount = withdrawal_limit_amount
        self._withdrawal_limit_quantity = withdrawal_limit_quantity

    # Method overriding: The withdraw method in CheckingAccount overrides the withdraw method in Account to implement specific rules for withdrawals, like the limits on amount and quantity
    def withdraw(self, amount: float):
        withdrawals_today = [
            transaction
            for transaction in self.history.transactions
            if transaction["type"] == "Withdrawal"
        ]

        if amount > self._withdrawal_limit_amount:
            print(f"Withdrawal denied. Maximum amount per withdrawal is ${self._withdrawal_limit_amount:.2f}.")
            return False

        if len(withdrawals_today) >= self._withdrawal_limit_quantity:
            print("Withdrawal denied. Daily withdrawal limit exceeded.")
            return False

        return super().withdraw(amount)

    def __str__(self):
        return (
            f"Agency: {self.account_agency} | "
            f"Account: {self.account_number} | "
            f"Customer: {self.customer.name} | "
            f"Balance: ${self.balance:.2f}"
        )


class History:
    def __init__(self):
        self._transactions = []

    @property
    def transactions(self):
        return self._transactions

    def add_transaction(self, transaction):
        self._transactions.append(
            {
                "type": transaction.__class__.__name__,
                "amount": transaction.amount,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        )

# Abstract class
# Interface: The Transaction class defines a common interface for all types of transactions (Deposit, Withdrawal, etc.) that can be performed on an account
# All classes that inherit from Transaction must implement the amount property and the register method.
class Transaction(ABC):

    # Abstract method
    # Amount and register must be implemented by any subclass of Transaction
    @property
    @abstractmethod
    def amount(self):
        pass

    @abstractmethod
    def register(self, account: Account):
        pass

# Inheritance: Withdrawal inherits from Transaction
# So it needs to implement the required methods and attributes.
class Withdrawal(Transaction):
    def __init__(self, amount: float):
        self._amount = amount

    @property
    def amount(self):
        return self._amount

    def register(self, account: Account):
        success = account.withdraw(self.amount)

        if success:
            account.history.add_transaction(self)

# Inheritance: Deposit inherits from Transaction
# So it needs to implement the required methods and attributes.
class Deposit(Transaction):
    def __init__(self, amount: float):
        self._amount = amount

    @property
    def amount(self):
        return self._amount

    def register(self, account: Account):
        success = account.deposit(self.amount)

        if success:
            account.history.add_transaction(self)

# Helper functions to find customer and account based on Social Security Number
def find_customer_by_ss(ss: str, customers: list):
    for customer in customers:
        if customer.ss == ss:
            return customer

    return None

def get_customer_account(customers: list):
    ss = input("Enter customer Social Security Number: ").strip()
    customer = find_customer_by_ss(ss, customers)

    if customer is None:
        print("Customer not found.")
        return None

    if not customer.accounts:
        print("This customer does not have an account yet.")
        return None

    print("\nCustomer accounts:")

    for account in customer.accounts:
        print(account)

    account_number = int(input("Enter account number: "))

    for account in customer.accounts:
        if account.account_number == account_number:
            return account

    print("Account not found for this customer.")
    return None

# Function to validate birth date input
def get_valid_birth_date():
    while True:
        birth_date = input("Enter birth date (MM/DD/YYYY): ").strip()

        try:
            datetime.strptime(birth_date, "%m/%d/%Y")
            return birth_date

        except ValueError:
            print("Invalid birth date. Please use MM/DD/YYYY format.")

# Function to create a new customer
def create_customer(customers: list):
    ss = input("Enter Social Security Number: ").strip()

    existing_customer = find_customer_by_ss(ss, customers)

    if existing_customer is not None:
        print("Customer already exists.")
        return

    name = input("Enter full name: ").strip()
    birth_date = get_valid_birth_date()
    address = input("Enter address: ").strip()

    customer = IndividualCustomer(
        name=name,
        ss=ss,
        birth_date=birth_date,
        address=address
    )

    customers.append(customer)

    print("Customer created successfully.")

# Function to create a new account for an existing customer
def create_account(customers: list, accounts: list):
    ss = input("Enter customer Social Security Number: ").strip()
    customer = find_customer_by_ss(ss, customers)

    if customer is None:
        print("Customer not found. Please create the customer first.")
        return

    account_number = len(accounts) + 1

    account = CheckingAccount(
        account_number=account_number,
        customer=customer
    )

    accounts.append(account)
    customer.add_account(account)

    print("Account created successfully.")
    print(account)

# Function to deposit money into a customer's account
def deposit(customers: list):
    account = get_customer_account(customers)

    if account is None:
        return

    amount = float(input("Enter deposit amount: "))

    transaction = Deposit(amount)

    # Polymorphism: The make_transaction method can have different behaviors based on the type of transaction (Deposit or Withdrawal)
    account.customer.make_transaction(account, transaction)

# Function to withdraw money from a customer's account
def withdraw(customers: list):
    account = get_customer_account(customers)

    if account is None:
        return

    amount = float(input("Enter withdrawal amount: "))

    transaction = Withdrawal(amount)
    account.customer.make_transaction(account, transaction)

# Function to show the transaction history (statement) of a customer's account
def show_statement(customers: list):
    account = get_customer_account(customers)

    if account is None:
        return

    print("\n=== STATEMENT ============================================")

    if not account.history.transactions:
        print("No transactions found.")
    else:
        for transaction in account.history.transactions:
            print(
                f"{transaction['date']} | "
                f"{transaction['type']} | "
                f"${transaction['amount']:.2f}"
            )

    print(f"\nCurrent balance: ${account.balance:.2f}")
    print("==========================================================")

# Function to list all accounts of a customer based on their Social Security Number
def list_accounts(customers: list):
    ss = input("Enter customer Social Security Number: ").strip()
    customer = find_customer_by_ss(ss, customers)

    if customer is None:
        print("Customer not found.")
        return

    if not customer.accounts:
        print("This customer does not have any accounts yet.")
        return

    print(f"\n===================== ACCOUNTS FOR {customer.name} =====================")

    for account in customer.accounts:
        print(account)

    print("==========================================================")


def main():
    customers = []
    accounts = []

    while True:
        option = menu()

        if option == "d":
            deposit(customers)

        elif option == "w":
            withdraw(customers)

        elif option == "s":
            show_statement(customers)

        elif option == "na":
            create_account(customers, accounts)

        elif option == "la":
            list_accounts(customers)

        elif option == "nu":
            create_customer(customers)

        elif option == "q":
            print("Exiting system.")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()