# Expense Tracker

## 1. The problem

Tracking spending by category helps us understand where money goes. A
beginner needs a program that records expenses (amount + category), groups
them by category, shows subtotals and a grand total, and saves everything to
a file so it persists between runs.

## 2. What the program does

This program keeps a dictionary mapping categories to lists of amounts. On
startup it loads existing expenses from `expenses.txt` (if present). The user
can:

1. Add an expense — enter an amount and a category; saved to the file.
2. View expenses — print all expenses grouped by category with subtotals and
   a grand total.
3. Exit — end the program.

Expenses persist in `expenses.txt`, so they are still there the next time
the program runs.

## 3. The approach, step by step

1. Import `os` to check whether the file exists.
2. Define `EXPENSE_FILENAME = "expenses.txt"`.
3. Write `load_expenses(filename)` which returns an empty dictionary if the
   file does not exist, otherwise reads each line as `category|amount` and
   builds a dictionary mapping categories to lists of amounts.
4. Write `save_expenses(filename, expenses)` which writes every expense as
   `category|amount` on its own line.
5. Write `read_non_empty(prompt)` and `read_amount(prompt)` for validated
   input.
6. In `main()`, load expenses, then present a menu loop for add, view, and
   exit. Save after each addition.
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Expense tracker.

Tracks expenses in categories and saves them to a file.

The program keeps a dictionary mapping categories to lists of amounts. On
startup it loads existing expenses from a file (if present). The user can add
an expense (amount + category), view all expenses with category totals, or
exit. Expenses are saved back to the file after each change so they persist.
"""

import os

EXPENSE_FILENAME = "expenses.txt"


def load_expenses(filename):
    """Load expenses from the file.

    Each line is expected to be: category|amount
    Returns a dictionary mapping category to a list of amounts.
    """
    expenses = {}
    if not os.path.exists(filename):
        return expenses
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.rstrip("\n")
                if line == "":
                    continue
                parts = line.split("|")
                if len(parts) != 2:
                    continue
                category, amount_str = parts
                try:
                    amount = float(amount_str)
                except ValueError:
                    continue
                expenses.setdefault(category, []).append(amount)
    except OSError:
        print(f"Warning: could not read '{filename}'. Starting with no expenses.")
    return expenses


def save_expenses(filename, expenses):
    """Save all expenses to the file, one per line as category|amount."""
    with open(filename, "w", encoding="utf-8") as file:
        for category, amounts in expenses.items():
            for amount in amounts:
                file.write(f"{category}|{amount}\n")


def read_non_empty(prompt):
    """Prompt for input until a non-empty string is entered."""
    while True:
        try:
            value = input(prompt).strip()
        except EOFError:
            return None
        if value == "":
            print("Input cannot be empty. Please try again.")
            continue
        return value


def read_amount(prompt):
    """Prompt for a non-negative amount until a valid number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            amount = float(line)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if amount < 0:
            print("Amount cannot be negative. Please try again.")
            continue
        return amount


def main():
    """Run the expense tracker program."""
    print("Expense Tracker")

    expenses = load_expenses(EXPENSE_FILENAME)
    total_categories = len(expenses)
    print(f"Loaded expenses for {total_categories} category(ies) from '{EXPENSE_FILENAME}'.")

    while True:
        print("\n1. Add an expense\n2. View expenses\n3. Exit")
        try:
            choice = input("Choose an option (1-3): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            amount = read_amount("Enter the amount: ")
            if amount is None:
                print("Input ended. Goodbye!")
                return
            category = read_non_empty("Enter the category: ")
            if category is None:
                print("Input ended. Goodbye!")
                return
            expenses.setdefault(category, []).append(amount)
            save_expenses(EXPENSE_FILENAME, expenses)
            print(f"Added expense: {category} — {amount:.2f}")
        elif choice == "2":
            if not expenses:
                print("No expenses recorded.")
                continue
            print("Expenses by category:")
            grand_total = 0.0
            for category in sorted(expenses):
                amounts = expenses[category]
                category_total = sum(amounts)
                grand_total += category_total
                print(f"  {category}:")
                for amount in amounts:
                    print(f"    - {amount:.2f}")
                print(f"    Subtotal: {category_total:.2f}")
            print(f"Grand total: {grand_total:.2f}")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-3.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import os` — brings in the `os` module so we can use `os.path.exists()`.
- `EXPENSE_FILENAME = "expenses.txt"` — the file where expenses are stored.
- `load_expenses(filename)` — returns `{}` if the file does not exist,
  otherwise reads each line, splits on `"|"`, and groups amounts by category
  using `expenses.setdefault(category, []).append(amount)`. Catches `OSError`
  and prints a warning.
- `save_expenses(filename, expenses)` — loops over the dictionary and writes
  each expense as `category|amount`.
- `read_non_empty(prompt)` — loops until the user enters a non-empty string;
  prints a message and asks again otherwise. Returns `None` if input ends.
- `read_amount(prompt)` — loops until the user enters a non-negative number;
  rejects negatives and non-numeric input. Returns `None` if input ends.
- `main()` — loads expenses, prints how many categories were loaded, and
  loops through the menu:
  - add: reads amount and category, appends, saves.
  - view: iterates categories in sorted order, prints each amount, the
    subtotal, and the grand total.
  - exit: breaks.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/40-expense-tracker/main.py
```

Sample run (user input shown in **bold**):

```
Expense Tracker
Loaded expenses for 0 category(ies) from 'expenses.txt'.

1. Add an expense
2. View expenses
3. Exit
Choose an option (1-3): 1
Enter the amount: 12.50
Enter the category: Food
Added expense: Food — 12.50

1. Add an expense
2. View expenses
3. Exit
Choose an option (1-3): 1
Enter the amount: 5.00
Enter the category: Transport
Added expense: Transport — 5.00

1. Add an expense
2. View expenses
3. Exit
Choose an option (1-3): 2
Expenses by category:
  Food:
    - 12.50
    Subtotal: 12.50
  Transport:
    - 5.00
    Subtotal: 5.00
Grand total: 17.50

1. Add an expense
2. View expenses
3. Exit
Choose an option (1-3): 3
Goodbye!
```

Real output captured from the terminal:

- `12.50`, `Food` → `Added expense: Food — 12.50`
- `5.00`, `Transport` → `Added expense: Transport — 5.00`
- View → Food subtotal `12.50`, Transport subtotal `5.00`, Grand total `17.50`
- Negative amount → `Amount cannot be negative. Please try again.`
- `expenses.txt` is created in the folder where you run the command; run the
  program again and the expenses are still loaded.

## 7. Key concepts learned

- Dictionaries mapping categories to lists (`expenses.setdefault(category, []).append(amount)`).
- Persistent storage with `open()` in read and write modes.
- `os.path.exists()` to check whether the file exists before reading.
- `sorted(expenses)` to iterate categories in alphabetical order.
- `sum(amounts)` for category subtotals and a running `grand_total`.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it Yourself

Add an option to delete an entire category (remove its key from the
dictionary and save). Test by adding expenses in two categories, viewing,
deleting one category, and viewing again to confirm it is gone.
