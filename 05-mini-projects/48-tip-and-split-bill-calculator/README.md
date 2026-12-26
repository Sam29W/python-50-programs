# Tip and Split Bill Calculator

## 1. The problem

When dining out with friends, you often need to add a tip and divide the
total among several people. A beginner needs a program that reads the bill
amount and tip percentage, computes the tip and total, then splits the total
by the number of people.

## 2. What the program does

This program:

- Asks for the bill amount (non-negative).
- Asks for the tip percentage (non-negative).
- Asks for the number of people (positive).
- Computes `tip = bill × (tip_percent / 100)`, `total = bill + tip`, and
  `per_person = total / people`.
- Prints the tip amount, total bill, and per-person share, each formatted to
  two decimal places.

## 3. The approach, step by step

1. Write `read_non_negative_float(prompt)` which loops until the user enters
   a valid non-negative number.
2. Write `read_positive_integer(prompt)` which loops until the user enters a
   valid positive integer.
3. In `main()`, print a header, read the bill, tip percentage, and number of
   people, compute the three values, and print them formatted to two decimal
   places.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Tip and split bill calculator.

Computes the tip, total bill, and per-person share.

The program reads the bill amount and the tip percentage, computes the tip
amount and the total, then asks how many people are splitting the bill and
prints the per-person share. Invalid input (negative bill, negative tip
percentage, zero or negative people) is handled gracefully.
"""


def read_non_negative_float(prompt):
    """Prompt for a non-negative number until a valid one is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            value = float(line)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if value < 0:
            print("Value cannot be negative. Please try again.")
            continue
        return value


def read_positive_integer(prompt):
    """Prompt for a positive integer until a valid one is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            value = int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if value <= 0:
            print("Value must be positive. Please try again.")
            continue
        return value


def main():
    """Run the tip and split bill calculator program."""
    print("Tip and Split Bill Calculator")

    bill = read_non_negative_float("Enter the bill amount: ")
    if bill is None:
        print("Input ended. Goodbye!")
        return

    tip_percent = read_non_negative_float("Enter the tip percentage: ")
    if tip_percent is None:
        print("Input ended. Goodbye!")
        return

    people = read_positive_integer("Enter the number of people: ")
    if people is None:
        print("Input ended. Goodbye!")
        return

    tip_amount = bill * (tip_percent / 100)
    total = bill + tip_amount
    per_person = total / people

    print(f"Tip amount: {tip_amount:.2f}")
    print(f"Total bill: {total:.2f}")
    print(f"Per person ({people} people): {per_person:.2f}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_non_negative_float(prompt)` — loops until `float(line)` succeeds and
  the value is ≥ 0; on `ValueError` prints a message and asks again, and on
  a negative value prints a message and asks again. Returns `None` if input
  ends.
- `read_positive_integer(prompt)` — loops until `int(line)` succeeds and the
  value is > 0; prints an error otherwise. Returns `None` if input ends.
- `main()` — reads bill, tip percentage, and people (each checked for
  `None`), computes `tip_amount`, `total`, and `per_person`, and prints each
  with `:.2f` formatting for two decimal places.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/48-tip-and-split-bill-calculator/main.py
```

Sample run (user input shown in **bold**):

```
Tip and Split Bill Calculator
Enter the bill amount: 100
Enter the tip percentage: 15
Enter the number of people: 4
Tip amount: 15.00
Total bill: 115.00
Per person (4 people): 28.75
```

Real output captured from the terminal:

- `100`, `15`, `4` → `Tip amount: 15.00`, `Total bill: 115.00`,
  `Per person (4 people): 28.75`
- `50`, `20`, `2` → `Tip amount: 10.00`, `Total bill: 60.00`,
  `Per person (2 people): 30.00`
- Negative bill → `Value cannot be negative. Please try again.`
- `0` people → `Value must be positive. Please try again.`

## 7. Key concepts learned

- `float()` and `int()` for reading different numeric types.
- Arithmetic: multiplication, division, and addition.
- `:.2f` f-string formatting for currency (two decimal places).
- `try`/`except ValueError` for input validation.
- Rejecting invalid domain values (negative money, zero people).
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add an option to round the per-person share up to the next whole currency
unit (so the group never underpays) using `math.ceil()`. Import `math` and
test with bills that don't divide evenly.
