# Simple Calculator

## 1. The problem

A beginner needs a program that takes two numbers and an arithmetic operator
from the user and prints the result. The program must not crash when the user
types something unexpected, such as a non-numeric value, an invalid operator,
or zero as the divisor.

## 2. What the program does

This program:

1. Asks for the first number.
2. Asks for an operator (`+`, `-`, `*`, or `/`).
3. Asks for the second number.
4. Performs the operation and prints the result, e.g. `25.0 * 4.0 = 100.0`.

It handles these error cases with friendly messages instead of crashing:
- Non-numeric input for a number → asks again.
- An operator that isn't `+`, `-`, `*`, or `/` → asks again.
- Division by zero → prints an error message and exits cleanly.

## 3. The approach, step by step

1. Write four small functions: `add`, `subtract`, `multiply`, and `divide`.
   `divide` raises `ZeroDivisionError` when the divisor is zero.
2. Write `read_input(prompt)` which reads a line and returns `None` when
   input ends (so piped input never crashes the program).
3. Write `read_number(prompt)` which loops until the user enters a valid
   number, catching `ValueError` for non-numeric input.
4. Write `read_operator()` which loops until the user enters one of `+`, `-`,
   `*`, `/`.
5. Write `calculate(a, operator, b)` which maps each operator symbol to its
   function using a dictionary and returns the result.
6. In `main()`, read the two numbers and operator, call `calculate()` inside
   a `try`/`except ZeroDivisionError`, and print the result.
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Simple calculator.

Performs basic arithmetic (+, -, *, /) on two numbers entered by the user.

The program reads two numbers and an operator, performs the operation, and
prints the result. Invalid operators, non-numeric input, and division by
zero are all handled with friendly error messages.
"""


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference of a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return the quotient of a divided by b.

    Raises:
        ZeroDivisionError: if b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def read_input(prompt):
    """Read a line of input, returning None when input ends (e.g. piped input)."""
    try:
        return input(prompt)
    except EOFError:
        return None


def read_number(prompt):
    """Prompt for a number until a valid numeric value is entered."""
    while True:
        line = read_input(prompt)
        if line is None:
            return None
        try:
            return float(line)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def read_operator():
    """Prompt for an operator until one of +, -, *, / is entered."""
    valid_operators = ("+", "-", "*", "/")
    while True:
        line = read_input("Enter operator (+, -, *, /): ")
        if line is None:
            return None
        operator = line.strip()
        if operator in valid_operators:
            return operator
        print("Invalid operator. Please choose from +, -, *, /.")


def calculate(a, operator, b):
    """Apply the operator to a and b and return the result."""
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }
    return operations[operator](a, b)


def main():
    """Run the simple calculator program."""
    print("Simple Calculator")
    print("Enter two numbers and an operator (+, -, *, /).")

    a = read_number("Enter first number: ")
    if a is None:
        print("Input ended. Goodbye!")
        return

    operator = read_operator()
    if operator is None:
        print("Input ended. Goodbye!")
        return

    b = read_number("Enter second number: ")
    if b is None:
        print("Input ended. Goodbye!")
        return

    try:
        result = calculate(a, operator, b)
    except ZeroDivisionError as error:
        print(f"Error: {error}")
        return

    print(f"{a} {operator} {b} = {result}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `add`, `subtract`, `multiply`, `divide` — four small functions that perform
  the basic arithmetic operations. `divide` checks for zero and raises
  `ZeroDivisionError` with a clear message.
- `read_input(prompt)` — wraps `input()` so that when piped input runs out it
  returns `None` instead of raising `EOFError`.
- `read_number(prompt)` — loops until `float(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `read_operator()` — loops until the user's stripped input is one of `+`,
  `-`, `*`, `/`; otherwise prints an error and asks again. Returns `None` if
  input ends.
- `calculate(a, operator, b)` — uses a dictionary mapping operator symbols to
  functions, looks up the right one, and calls it with `a` and `b`.
- `main()` — prints a header, reads the first number, operator, and second
  number (each checked for `None`), calls `calculate()` inside a
  `try`/`except ZeroDivisionError`, and prints `a operator b = result`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/02-simple-calculator/main.py
```

Sample run (user input shown in **bold**):

```
Simple Calculator
Enter two numbers and an operator (+, -, *, /).
Enter first number: 25
Enter operator (+, -, *, /): *
Enter second number: 4
25.0 * 4.0 = 100.0
```

Real output captured from the terminal:

- `25`, `*`, `4` → `25.0 * 4.0 = 100.0`
- `100`, `/`, `4` → `100.0 / 4.0 = 25.0`
- `10`, `/`, `0` → `Error: Cannot divide by zero.`
- `xyz` as a number → `Invalid input. Please enter a numeric value.` then asks again
- `%` as an operator → `Invalid operator. Please choose from +, -, *, /.` then asks again

## 7. Key concepts learned

- Functions with parameters and return values.
- `try`/`except ValueError` and `try`/`except ZeroDivisionError`.
- A dictionary mapping symbols to functions (dispatch table).
- Input validation loops and graceful handling of ended input.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a modulo operator `%` and an exponent operator `**`. Add them to
`read_operator()`, add `modulo` and `power` functions, update the dispatch
dictionary, and test each with different inputs. Make sure modulo by zero is
handled like division by zero.
