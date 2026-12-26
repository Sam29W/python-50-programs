# Factorial Calculator

## 1. The problem

The factorial of a non-negative integer n (written n!) is the product of all
positive integers from 1 to n. For example, 5! = 5 × 4 × 3 × 2 × 1 = 120.
By definition, 0! = 1. A beginner needs a program that reads a number and
prints its factorial.

## 2. What the program does

This program asks the user for a non-negative integer, validates that it is
not negative, computes its factorial using a loop, and prints the result in
the form `n! = result`.

## 3. The approach, step by step

1. Write `read_non_negative_integer(prompt)` which loops until the user
   enters a valid non-negative integer, catching `ValueError` for non-integer
   input and rejecting negative values.
2. Write `factorial(n)` which starts `result` at 1 and multiplies it by every
   integer from 2 to n using a `for` loop.
3. In `main()`, print a header, read the integer, call `factorial()`, and
   print the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Factorial calculator.

Computes the factorial of a non-negative integer entered by the user.

The factorial of n (written n!) is the product of all positive integers
from 1 to n. By definition, 0! = 1. The program validates the input and
prints the result.
"""


def read_non_negative_integer(prompt):
    """Prompt for a non-negative integer until a valid one is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            number = int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if number < 0:
            print("Number must be non-negative. Please try again.")
            continue
        return number


def factorial(n):
    """Return the factorial of a non-negative integer n."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def main():
    """Run the factorial calculator program."""
    print("Factorial Calculator")

    n = read_non_negative_integer("Enter a non-negative integer: ")
    if n is None:
        print("Input ended. Goodbye!")
        return

    result = factorial(n)
    print(f"{n}! = {result}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_non_negative_integer(prompt)` — loops until `int(line)` succeeds and
  the value is ≥ 0; on `ValueError` it prints a message and asks again, and
  on a negative value it prints a message and asks again. Returns `None` if
  input ends.
- `factorial(n)` — initializes `result` to 1, then multiplies it by each
  integer from 2 to n (inclusive). For n = 0 or 1, the loop does not run and
  the result stays 1.
- `main()` — prints the header, reads the integer (checking for `None`),
  computes the factorial, and prints `n! = result`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/11-factorial-calculator/main.py
```

Sample run (user input shown in **bold**):

```
Factorial Calculator
Enter a non-negative integer: 5
5! = 120
```

Real output captured from the terminal:

- `5` → `5! = 120`
- `0` → `0! = 1`
- `1` → `1! = 1`
- `10` → `10! = 3628800`
- Invalid text → `Invalid input. Please enter a whole number.`
- `-3` → `Number must be non-negative. Please try again.`

## 7. Key concepts learned

- `for` loops with `range()`.
- Accumulating a product in a variable.
- `try`/`except ValueError` for integer input validation.
- Rejecting invalid domain values (negative factorial).
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Print the full calculation, e.g. `5! = 5 × 4 × 3 × 2 × 1 = 120`, by building
a string of the factors as the loop runs. Test with several values including
0 and 1.
