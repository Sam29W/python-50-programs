# Age in Days

## 1. The problem

We often know our age in years, but it can be fun to see it expressed in
days. A beginner needs a program that multiplies an age in years by the
number of days in a year and prints the result.

## 2. What the program does

This program asks the user for their age in years, validates that it is a
non-negative number, multiplies by 365, and prints the approximate number of
days. It notes that the result does not account for leap years.

## 3. The approach, step by step

1. Define a constant `DAYS_PER_YEAR = 365`.
2. Write `read_age(prompt)` which loops until the user enters a valid,
   non-negative number, catching `ValueError` for non-numeric input.
3. Write `age_in_days(age_years)` which returns `age_years × 365`.
4. In `main()`, print a header, read the age, compute days, and print the
   result rounded to whole days, plus the leap-year note.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Age in days converter.

Converts a person's age in years into an approximate number of days.

The program reads an age in years, validates it, multiplies by 365, and
prints the result. It notes that the result is approximate and does not
account for leap years.
"""

DAYS_PER_YEAR = 365


def read_age(prompt):
    """Prompt for an age until a valid non-negative number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            age = float(line)
        except ValueError:
            print("Invalid input. Please enter a numeric age.")
            continue
        if age < 0:
            print("Age cannot be negative. Please try again.")
            continue
        return age


def age_in_days(age_years):
    """Return the approximate number of days for the given age in years."""
    return age_years * DAYS_PER_YEAR


def main():
    """Run the age in days converter program."""
    print("Age in Days Converter")

    age = read_age("Enter your age in years: ")
    if age is None:
        print("Input ended. Goodbye!")
        return

    days = age_in_days(age)
    print(f"{age} years is approximately {days:.0f} days.")
    print("(This does not account for leap years.)")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `DAYS_PER_YEAR = 365` — the number of days used per year.
- `read_age(prompt)` — loops until `float(line)` succeeds and the value is
  non-negative; on `ValueError` it prints a message and asks again, and on a
  negative value it prints a message and asks again. Returns `None` if input
  ends.
- `age_in_days(age_years)` — returns `age_years × DAYS_PER_YEAR`.
- `main()` — prints the header, reads the age (checking for `None`),
  computes days, prints the result with `:.0f` formatting (no decimals), and
  prints the leap-year note.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/06-age-in-days/main.py
```

Sample run (user input shown in **bold**):

```
Age in Days Converter
Enter your age in years: 25
25.0 years is approximately 9125 days.
(This does not account for leap years.)
```

Real output captured from the terminal:

- `25` → `25.0 years is approximately 9125 days.` (25 × 365)
- Invalid text → `Invalid input. Please enter a numeric age.`
- `-5` → `Age cannot be negative. Please try again.`

## 7. Key concepts learned

- Named constants (`DAYS_PER_YEAR`).
- `try`/`except ValueError` for numeric input validation.
- Rejecting invalid domain values (negative age).
- `f-string` formatting with `:.0f` for whole-number output.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Improve the approximation by accounting for leap years: use 365.25 days per
year instead of 365. Update `DAYS_PER_YEAR`, test with age `25` (result
should be about `9131` days), and explain why this is still approximate.
