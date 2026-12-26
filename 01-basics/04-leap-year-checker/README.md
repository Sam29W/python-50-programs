# Leap Year Checker

## 1. The problem

A year is a leap year if it has 366 days instead of the usual 365. The rules
are:

- A year divisible by 4 is a leap year.
- But if it is divisible by 100, it is NOT a leap year, unless…
- It is also divisible by 400, in which case it IS a leap year.

So 2000 was a leap year, but 1900 was not. A beginner needs a program that
applies these rules correctly.

## 2. What the program does

This program asks the user for a year and prints whether it is a leap year.
It validates that the year is a positive whole number, then applies the
leap-year rules in the correct order:

1. Divisible by 400 → leap year.
2. Divisible by 100 → not a leap year.
3. Divisible by 4 → leap year.
4. Otherwise → not a leap year.

## 3. The approach, step by step

1. Write `read_year(prompt)` which loops until the user enters a valid
   positive integer, catching `ValueError` for non-integer input and
   rejecting years ≤ 0.
2. Write `is_leap_year(year)` which applies the three rules in order and
   returns `True` or `False`.
3. In `main()`, print a header, read the year, call `is_leap_year()`, and
   print the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Leap year checker.

Determines whether a year entered by the user is a leap year.

A leap year is divisible by 4, except for end-of-century years which must
also be divisible by 400. For example, 2000 was a leap year but 1900 was not.
"""


def read_year(prompt):
    """Prompt for a year until a valid positive integer is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            year = int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number for the year.")
            continue
        if year <= 0:
            print("Year must be a positive number. Please try again.")
            continue
        return year


def is_leap_year(year):
    """Return True if the year is a leap year, otherwise False."""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False


def main():
    """Run the leap year checker program."""
    print("Leap Year Checker")

    year = read_year("Enter a year: ")
    if year is None:
        print("Input ended. Goodbye!")
        return

    if is_leap_year(year):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_year(prompt)` — loops until `int(line)` succeeds and the value is
  positive; on `ValueError` it prints a message and asks again, and on a
  non-positive year it prints a message and asks again. Returns `None` if
  input ends.
- `is_leap_year(year)` — checks divisibility by 400 first (leap year), then
  by 100 (not a leap year), then by 4 (leap year), otherwise returns `False`.
- `main()` — prints the header, reads the year (checking for `None`),
  calls `is_leap_year()`, and prints whether the year is a leap year.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/04-leap-year-checker/main.py
```

Sample runs (user input shown in **bold**):

```
Leap Year Checker
Enter a year: 2000
2000 is a leap year.
```

```
Leap Year Checker
Enter a year: 1900
1900 is not a leap year.
```

Real output captured from the terminal:

- `2000` → `2000 is a leap year.` (divisible by 400)
- `1900` → `1900 is not a leap year.` (divisible by 100 but not 400)
- `2024` → `2024 is a leap year.` (divisible by 4)
- `2023` → `2023 is not a leap year.` (not divisible by 4)
- Invalid text → `Invalid input. Please enter a whole number for the year.`
- `0` or `-5` → `Year must be a positive number. Please try again.`

## 7. Key concepts learned

- Modulo operator `%` for divisibility checks.
- Ordering of conditions matters (400 before 100 before 4).
- `try`/`except ValueError` for integer input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Write a program that prints all leap years in a range the user specifies
(for example, from 1900 to 2100). Reuse `is_leap_year()` and test it against
known cases like 1900 (not leap) and 2000 (leap).
