# Armstrong Number Checker

## 1. The problem

An Armstrong number (also called a narcissistic number) is a number that is
equal to the sum of its own digits, each raised to the power of the number of
digits. For example, 153 is an Armstrong number because it has 3 digits and
1³ + 5³ + 3³ = 1 + 125 + 27 = 153. A beginner needs a program that reads a
number and reports whether it is an Armstrong number.

## 2. What the program does

This program asks the user for a non-negative integer, validates the input,
computes the sum of each digit raised to the power of the digit count, and
prints whether the number is an Armstrong number.

## 3. The approach, step by step

1. Write `read_non_negative_integer(prompt)` which loops until the user
   enters a valid non-negative integer, catching `ValueError` for non-integer
   input and rejecting negative values.
2. Write `is_armstrong(number)`:
   - Convert the number to a string to get its digits and count them.
   - The power is the number of digits.
   - Sum each digit raised to that power.
   - Return `True` if the sum equals the original number.
3. In `main()`, print a header, read the integer, call `is_armstrong()`,
   and print the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Armstrong number checker.

Determines whether a whole number entered by the user is an Armstrong number.

An Armstrong number (narcissistic number) is a number that equals the sum of
its own digits each raised to the power of the number of digits. For example,
153 is an Armstrong number because 1^3 + 5^3 + 3^3 = 153.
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


def is_armstrong(number):
    """Return True if `number` is an Armstrong number, otherwise False."""
    digits = str(number)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return total == number


def main():
    """Run the Armstrong number checker program."""
    print("Armstrong Number Checker")

    number = read_non_negative_integer("Enter a non-negative integer: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    if is_armstrong(number):
        print(f"{number} is an Armstrong number.")
    else:
        print(f"{number} is not an Armstrong number.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_non_negative_integer(prompt)` — loops until `int(line)` succeeds and
  the value is ≥ 0; on `ValueError` it prints a message and asks again, and
  on a negative value it prints a message and asks again. Returns `None` if
  input ends.
- `is_armstrong(number)` — converts the number to a string to get its digits
  and their count; the power is the digit count; it sums
  `int(digit) ** power` for each digit using a generator expression and
  `sum()`, then compares to the original number.
- `main()` — prints the header, reads the integer (checking for `None`),
  calls `is_armstrong()`, and prints whether the number is an Armstrong
  number.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/19-armstrong-number-checker/main.py
```

Sample runs (user input shown in **bold**):

```
Armstrong Number Checker
Enter a non-negative integer: 153
153 is an Armstrong number.
```

```
Armstrong Number Checker
Enter a non-negative integer: 123
123 is not an Armstrong number.
```

Real output captured from the terminal:

- `153` → `153 is an Armstrong number.` (1³ + 5³ + 3³ = 153)
- `9474` → `9474 is an Armstrong number.` (9⁴ + 4⁴ + 7⁴ + 4⁴ = 9474)
- `123` → `123 is not an Armstrong number.` (1³ + 2³ + 3³ = 36 ≠ 123)
- `0` → `0 is an Armstrong number.` (0¹ = 0)
- `5` → `5 is an Armstrong number.` (any single digit is)
- Invalid text → `Invalid input. Please enter a whole number.`
- `-5` → `Number must be non-negative. Please try again.`

## 7. Key concepts learned

- Converting a number to a string to iterate over its digits.
- `len()` to count digits.
- Exponentiation with `**` and `sum()` with a generator expression.
- `try`/`except ValueError` for integer input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it Yourself

Print all Armstrong numbers up to a limit the user enters. Loop from 0 to
the limit, test each with `is_armstrong()`, collect the matches in a list,
and print them. Test with limit 10000 (should find 0, 1, 2, 3, 4, 5, 6, 7,
8, 9, 153, 370, 371, 407, 1634, 8208, 9474).
