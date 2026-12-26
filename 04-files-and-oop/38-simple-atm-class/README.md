# Simple ATM Class

## 1. The problem

An ATM lets a customer check their balance, deposit money, and withdraw money
from a bank account. A beginner needs a program that models this interaction
with two classes: a `BankAccount` that holds the money, and an `ATM` that
presents the menu and operates on the account.

## 2. What the program does

This program defines:

- `BankAccount` — owner, balance, `deposit()`, `withdraw()`, `get_balance()`.
- `ATM` — holds a reference to a `BankAccount` and runs a menu loop:
  1. Check balance
  2. Deposit
  3. Withdraw
  4. Exit

The main program reads the account holder's name, creates an account and an
ATM, and runs the ATM. Invalid amounts and insufficient funds are handled
with friendly messages.

## 3. The approach, step by step

1. Write a `BankAccount` class:
   - `__init__(self, owner, balance=0.0)` — stores owner and balance.
   - `deposit(self, amount)` — returns `False` for `amount <= 0`, otherwise
     adds and returns `True`.
   - `withdraw(self, amount)` — returns `False` for `amount <= 0` or
     `amount > balance`, otherwise subtracts and returns `True`.
   - `get_balance(self)` — returns the balance.
2. Write an `ATM` class:
   - `__init__(self, account)` — stores the account.
   - `run(self)` — prints the menu loop and calls the account's methods.
   - `_read_amount(self, prompt)` — reads a number, returning `None` on EOF.
3. In `main()`, read the owner's name, create a `BankAccount`, create an
   `ATM` with it, and call `atm.run()`.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `class BankAccount:` — blueprint for account objects with `owner` and
  `balance`.
- `deposit(self, amount)` — returns `False` if `amount <= 0`, otherwise adds
  to `self.balance` and returns `True`.
- `withdraw(self, amount)` — returns `False` if `amount <= 0` or
  `amount > self.balance`, otherwise subtracts and returns `True`.
- `class ATM:` — blueprint for ATM objects that hold a reference to one
  `BankAccount` (`self.account`).
- `run(self)` — prints a welcome message, then loops: shows the menu, reads
  the choice, and calls the appropriate account method. Exits on choice `"4"`.
- `_read_amount(self, prompt)` — a helper (private by convention) that reads
  a float, printing an error on invalid input and returning `None` on EOF.
- `main()` — reads the owner's name, creates `BankAccount` and `ATM`, calls
  `atm.run()`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/38-simple-atm-class/main.py
```

Sample run (user input shown in **bold**):

```
Simple ATM Class
Enter the account holder's name: Sam

Welcome to the ATM, Sam!

1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 2
Enter deposit amount: 100
Deposited 100.00. New balance: 100.00

1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 3
Enter withdrawal amount: 50
Withdrew 50.00. New balance: 50.00

1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 1
Your balance is: 50.00

1. Check balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 4
Thank you for using the ATM. Goodbye!
```

Real output captured from the terminal:

- Deposit `100` → `Deposited 100.00. New balance: 100.00`
- Withdraw `50` → `Withdrew 50.00. New balance: 50.00`
- Check balance → `Your balance is: 50.00`
- Withdraw more than balance → `Invalid amount or insufficient funds.`
- Deposit `0` or negative → `Deposit amount must be positive.`

## 7. Key concepts learned

- Two cooperating classes (`BankAccount` and `ATM`).
- One object holding a reference to another (`ATM.account`).
- Private-by-convention helper method (`_read_amount`).
- `try`/`except ValueError` and `try`/`except EOFError` for input handling.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a PIN check at the start of `run()`: ask the user for a PIN and only
proceed if it matches a stored value (give three attempts). Test with the
correct PIN and with wrong PINs.
