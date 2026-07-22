from datetime import datetime


class AccountHolder:

    def __init__(self, name, address, phone):
        self.name = name
        self.address = address
        self.phone = phone
        self.accounts:list[BankAccount] = []

    def open_account(self, account_type):
        account = BankAccount(self, account_type)
        self.accounts.append(account)

        return account

    def close_account(self, account):
        if account not in self.accounts:
            raise ValueError("Account does not belong to this account holder")

        if account.get_balance() != 0:
            raise ValueError("Cannot close an account with a non-zero balance")

        self.accounts.remove(account)

    def get_accounts(self):
        return self.accounts
    
class Transaction:
    def __init__(
        self,
        amount: float,
        type: str,
        timestamp: datetime
    ):
        self.type = type
        self.amount = amount
        self.timestamp = timestamp
        
class BankAccount:

    ACCOUNT_TYPES = ["savings", "current"]

    def __init__(self, account_holder, account_type):
        if account_type not in self.ACCOUNT_TYPES:
            raise ValueError(f"Invalid account type: {account_type}")

        self.account_holder = account_holder
        self.account_type = account_type
        self.account_number = self.generate_account_number()
        self.balance = 0
        self.transactions:list[Transaction] = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero")

        self.balance += amount

        self.transactions.append(Transaction("deposit", amount, datetime.now()))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero")

        if amount > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= amount
        
        self.transactions.append(Transaction("withdrawal", amount, datetime.now()))


    def get_balance(self):
        return self.balance

    def generate_account_number(self):
        # Simplified for this exercise.
        # A real application would use a proper ID generation strategy.
        return f"ACC-{id(self)}"

    def get_transactions(self):
        return self.transactions


# Create an account holder
aoife = AccountHolder(
    "Monty Python",
    "London",
    "0871234567"
)

# Open a bank account
account = aoife.open_account("current")

print(f"Account number: {account.account_number}")
print(f"Account holder: {account.account_holder.name}")
print(f"Balance: €{account.get_balance()}")

# Deposit money
account.deposit(500)

print(f"Balance after deposit: €{account.get_balance()}")

# Withdraw money
account.withdraw(100)

print(f"Balance after withdrawal: €{account.get_balance()}")

# View transactions
for transaction in account.get_transactions():
    print(
        transaction.type,
        transaction.amount,
        transaction.timestamp
    )

# View the account holder's accounts
print(f"Number of accounts: {len(aoife.get_accounts())}")

