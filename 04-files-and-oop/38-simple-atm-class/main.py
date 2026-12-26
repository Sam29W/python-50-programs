"""Simple ATM class.

Models a simple ATM that works with one bank account: check balance,
deposit, withdraw, and exit.

The ATM class holds a reference to a BankAccount and provides a menu-driven
interface. The main program creates an account and runs the ATM.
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
            return False
        self.balance += amount
        return True

    def withdraw(self, amount):
        """Withdraw `amount` if sufficient funds exist. Returns True if ok."""
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True

    def get_balance(self):
        """Return the current balance."""
        return self.balance


class ATM:
    """A simple ATM that operates on a single bank account."""

    def __init__(self, account):
        """Initialize the ATM with the account it serves."""
        self.account = account

    def run(self):
        """Run the ATM menu loop until the user chooses to exit."""
        print(f"\nWelcome to the ATM, {self.account.owner}!")
        while True:
            print("\n1. Check balance\n2. Deposit\n3. Withdraw\n4. Exit")
            try:
                choice = input("Choose an option (1-4): ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return

            if choice == "1":
                print(f"Your balance is: {self.account.get_balance():.2f}")
            elif choice == "2":
                amount = self._read_amount("Enter deposit amount: ")
                if amount is None:
                    print("Input ended. Goodbye!")
                    return
                if self.account.deposit(amount):
                    print(f"Deposited {amount:.2f}. New balance: {self.account.get_balance():.2f}")
                else:
                    print("Deposit amount must be positive.")
            elif choice == "3":
                amount = self._read_amount("Enter withdrawal amount: ")
                if amount is None:
                    print("Input ended. Goodbye!")
                    return
                if self.account.withdraw(amount):
                    print(f"Withdrew {amount:.2f}. New balance: {self.account.get_balance():.2f}")
                else:
                    print("Invalid amount or insufficient funds.")
            elif choice == "4":
                print("Thank you for using the ATM. Goodbye!")
                break
            else:
                print("Invalid choice. Please select 1-4.")

    def _read_amount(self, prompt):
        """Read a numeric amount from the user, or None on EOF."""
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
    """Run the simple ATM demonstration."""
    print("Simple ATM Class")

    owner = input("Enter the account holder's name: ").strip()
    if owner == "":
        print("Name cannot be empty. Using 'Account Holder'.")
        owner = "Account Holder"

    account = BankAccount(owner)
    atm = ATM(account)
    atm.run()


if __name__ == "__main__":
    main()
