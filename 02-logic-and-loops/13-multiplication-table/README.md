# Multiplication Table

## 1. The problem

A multiplication table shows the products of a number with the integers 1,
2, 3, and so on. A beginner needs a program that reads a number and a limit
and prints that many multiples.

## 2. What the program does

This program asks the user for a number and a limit (how many multiples to
print), validates both inputs, and prints the multiplication table in the
form `number × i = result` for each `i` from 1 to the limit.

## 3. The approach, step by step

1. Write `read_integer(prompt)` which loops until the user enters a valid
   integer, catching `ValueError` for non-integer input.
2. Write `read_positive_integer(prompt)` which uses `read_integer()` and
   rejects values ≤ 0.
3. Write `print_multiplication_table(number, limit)` which loops from 1 to
   `limit` and prints `number x i = number * i` for each `i`.
4. In `main()`, print a header, read the number and limit, and call
   `print_multiplication_table()`.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Multiplication table.

Prints the multiplication table for a number up to a given limit.

The program reads a number and a limit from the user, then prints the table
(number × 1, number × 2, ..., number × limit). Both inputs are validated.
"""


def read_integer(prompt):
    """Prompt for an integer until a valid whole number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            return int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_positive_integer(prompt):
    """Prompt for a positive integer until a valid one is entered."""
    while True:
        number = read_integer(prompt)
        if number is None:
            return None
        if number <= 0:
            print("Number must be positive. Please try again.")
            continue
        return number


def print_multiplication_table(number, limit):
    """Print the multiplication table for `number` up to `limit`."""
    print(f"Multiplication table for {number}:")
    for i in range(1, limit + 1):
        print(f"{number} x {i} = {number * i}")


def main():
    """Run the multiplication table program."""
    print("Multiplication Table")

    number = read_integer("Enter a number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    limit = read_positive_integer("Enter the limit (how many multiples): ")
    if limit is None:
        print("Input ended. Goodbye!")
        return

    print_multiplication_table(number, limit)


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_integer(prompt)` — loops until `int(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `read_positive_integer(prompt)` — calls `read_integer()`, then rejects
  values ≤ 0 with a message. Returns `None` if input ends.
- `print_multiplication_table(number, limit)` — prints a header, then loops
  `i` from 1 to `limit` and prints each product.
- `main()` — prints the header, reads the number and limit (each checked for
  `None`), and prints the table.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/13-multiplication-table/main.py
```

Sample run (user input shown in **bold**):

```
Multiplication Table
Enter a number: 5
Enter the limit (how many multiples): 4
Multiplication table for 5:
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
```

Real output captured from the terminal:

- `5`, `4` → prints the table for 5 up to 4 multiples (shown above)
- `7`, `3` → `7 x 1 = 7`, `7 x 2 = 14`, `7 x 3 = 21`
- Invalid text → `Invalid input. Please enter a whole number.`
- `0` or `-5` as the limit → `Number must be positive. Please try again.`

## 7. Key concepts learned

- Nested input validation (one validator built on another).
- `for` loops with `range(1, limit + 1)`.
- `try`/`except ValueError` for integer input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it Yourself

Right-align the numbers in the output so the equals signs line up, e.g. use
f-string formatting like `{number:>3} x {i:>2} = {result:>4}`. Test with
single-digit and double-digit numbers to confirm the alignment.
