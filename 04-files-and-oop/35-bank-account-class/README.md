# Bank Account Class

## 1. The problem

A bank account holds money for an owner and supports deposits, withdrawals,
and balance checks. A beginner needs a program that models this with a class,
keeping the balance from going negative and rejecting invalid amounts.

## 2. What the program does

This program defines a `BankAccount` class with:

- an owner name and a balance,
- `deposit(amount)` — adds money if the amount is positive,
- `withdraw(amount)` — removes money if the amount is positive and does not
  exceed the balance,
- `get_balance()` — returns the current balance.

The main program creates an account from user input and presents a menu to
deposit, withdraw, check the balance, or exit. Invalid amounts and
insufficient funds are handled with friendly messages.

## 3. The approach, step by step

1. Write a `BankAccount` class:
   - `__init__(self, owner, balance=0.0)` — stores the owner and balance.
   - `deposit(self, amount)` — rejects amounts ≤ 0, otherwise adds to the
     balance and returns `True`.
   - `withdraw(self, amount)` — rejects amounts ≤ 0 or amounts greater than
     the balance, otherwise subtracts and returns `True`.
   - `get_balance(self)` — returns the balance.
   - `__str__(self)` — returns a readable summary.
2. Write `read_float(prompt)` which loops until the user enters a valid
   number.
3. In `main()`, read the owner's name, create a `BankAccount`, and present a
   menu loop for deposit, withdraw, check balance, and exit.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `class BankAccount:` — defines a blueprint for bank account objects.
- `self.owner` and `self.balance` — instance attributes that hold data
  specific to each account object.
- `deposit(self, amount)` — checks `amount <= 0` (rejects invalid deposits),
  otherwise adds to `self.balance` and returns `True`.
- `withdraw(self, amount)` — checks `amount <= 0` and `amount > self.balance`
  (rejects invalid withdrawals and overdrafts), otherwise subtracts and
  returns `True`.
- `get_balance(self)` — returns `self.balance`.
- `__str__(self)` — defines how the account is printed; returns an f-string
  with the owner and balance formatted to two decimals.
- `read_float(prompt)` — loops until `float(line)` succeeds; on `ValueError`
  prints a message and asks again. Returns `None` if input ends.
- `main()` — reads the owner, creates the account, and loops through a menu
  calling `deposit()`, `withdraw()`, and `get_balance()`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/35-bank-account-class/main.py
```

Sample run (user input shown in **bold**):

```
Bank Account Class
Enter the account holder's name: Sam
Created account for Sam with initial balance 0.00.

1. Deposit
2. Withdraw
3. Check balance
4. Exit
Choose an option (1-4): 1
Enter deposit amount: 100
Deposited 100.00. New balance: 100.00

1. Deposit
2. Withdraw
3. Check balance
4. Exit
Choose an option (1-4): 2
Enter withdrawal amount: 50
Withdrew 50.00. New balance: 50.00

1. Deposit
2. Withdraw
3. Check balance
4. Exit
Choose an option (1-4): 3
Current balance: 50.00

1. Deposit
2. Withdraw
3. Check balance
4. Exit
Choose an option (1-4): 4
Account owner: Sam, Balance: 50.00
Goodbye!
```

Real output captured from the terminal:

- `Sam`, deposit `100`, withdraw `50`, balance, exit → as shown above
- Deposit `0` → `Deposit amount must be positive.`
- Withdraw more than balance → `Insufficient funds.`
- Withdraw `-20` → `Withdrawal amount must be positive.`

## 7. Key concepts learned

- Classes and objects (`class`, `self`, instances).
- `__init__()` to initialize instance attributes.
- Methods that modify object state (`self.balance += amount`).
- `__str__()` for a readable object representation.
- `try`/`except ValueError` for numeric input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add an `account_number` attribute and a `transfer(target_account, amount)`
method that moves money from this account to another if sufficient funds
exist. Create two accounts in `main()` and test a transfer between them.
