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
