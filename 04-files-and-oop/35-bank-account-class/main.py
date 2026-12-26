"""Bank account class.

Models a simple bank account with deposit, withdraw, and balance inquiry.

The BankAccount class stores the account holder's name and balance, and
provides methods to deposit money, withdraw money (without going negative),
and get the current balance. The main program demonstrates the class with
user input and invalid-input handling.
"""


class BankAccount:
    """A simple bank account with deposit and withdraw functionality."""

    def __init__(self, owner, balance=0.0):
        """Initialize the account with an owner name and optional balance."""
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Deposit `amount` into the account. Returns True if successful."""
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.balance += amount
        return True

    def withdraw(self, amount):
        """Withdraw `amount` from the account if sufficient funds exist.

        Returns True if successful, False if the amount is invalid or
        exceeds the balance.
        """
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.balance:
            print("Insufficient funds.")
            return False
        self.balance -= amount
        return True

    def get_balance(self):
        """Return the current balance."""
        return self.balance

    def __str__(self):
        """Return a readable summary of the account."""
        return f"Account owner: {self.owner}, Balance: {self.balance:.2f}"


def read_float(prompt):
    """Prompt for a number until a valid float is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            return float(line)
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """Run the bank account demonstration."""
    print("Bank Account Class")

    owner = input("Enter the account holder's name: ").strip()
    if owner == "":
        print("Name cannot be empty. Using 'Account Holder'.")
        owner = "Account Holder"

    account = BankAccount(owner)
    print(f"Created account for {owner} with initial balance 0.00.")

    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Check balance\n4. Exit")
        try:
            choice = input("Choose an option (1-4): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            amount = read_float("Enter deposit amount: ")
            if amount is None:
                print("Input ended. Goodbye!")
                return
            if account.deposit(amount):
                print(f"Deposited {amount:.2f}. New balance: {account.get_balance():.2f}")
        elif choice == "2":
            amount = read_float("Enter withdrawal amount: ")
            if amount is None:
                print("Input ended. Goodbye!")
                return
            if account.withdraw(amount):
                print(f"Withdrew {amount:.2f}. New balance: {account.get_balance():.2f}")
        elif choice == "3":
            print(f"Current balance: {account.get_balance():.2f}")
        elif choice == "4":
            print(account)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
