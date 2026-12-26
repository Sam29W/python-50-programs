# Odd or Even Checker

## 1. The problem

Given a whole number, we want to know whether it is odd or even. A number is
even if it divides by 2 with no remainder; otherwise it is odd. A beginner
needs a program that reads a number and reports which it is.

## 2. What the program does

This program asks the user for a whole number, checks the remainder when
divided by 2 using the modulo operator `%`, and prints whether the number is
odd or even. Non-integer input is handled gracefully.

## 3. The approach, step by step

1. Write `read_integer(prompt)` which loops until the user enters a valid
   whole number, catching `ValueError` for non-integer input.
2. Write `is_even(number)` which returns `True` if `number % 2 == 0`,
   otherwise `False`.
3. In `main()`, print a header, read the number, call `is_even()`, and print
   whether the number is odd or even.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Odd or even checker.

Determines whether a whole number entered by the user is odd or even.

The program reads an integer, checks the remainder when divided by two, and
prints whether the number is odd or even. Non-integer input is handled
gracefully.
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


def is_even(number):
    """Return True if the number is even, otherwise False."""
    return number % 2 == 0


def main():
    """Run the odd or even checker program."""
    print("Odd or Even Checker")

    number = read_integer("Enter a whole number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    if is_even(number):
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_integer(prompt)` — loops until `int(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `is_even(number)` — returns `True` when `number % 2 == 0` (no remainder
  when divided by 2), otherwise `False`.
- `main()` — prints the header, reads the number (checking for `None`),
  calls `is_even()`, and prints whether the number is even or odd.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/10-odd-or-even/main.py
```

Sample run (user input shown in **bold**):

```
Odd or Even Checker
Enter a whole number: 6
6 is even.
```

Real output captured from the terminal:

- `6` → `6 is even.`
- `7` → `7 is odd.`
- `-5` → `-5 is odd.` (negative numbers work too: -5 % 2 == 1)
- `0` → `0 is even.`
- Invalid text → `Invalid input. Please enter a whole number.`

## 7. Key concepts learned

- Modulo operator `%` for finding remainders.
- `if`/`else` branching.
- `try`/`except ValueError` for integer input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Extend the program to also check whether the number is divisible by 3, 5, or
10, and print a message for each divisor that divides it evenly. Test with
numbers like 15 (divisible by 3 and 5) and 20 (divisible by 5 and 10).
