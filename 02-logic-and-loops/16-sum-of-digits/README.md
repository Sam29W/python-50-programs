# Sum of Digits

## 1. The problem

Given a whole number, we want to add up all its digits. For example, the sum
of the digits of 12345 is 1 + 2 + 3 + 4 + 5 = 15. A beginner needs a program
that reads a number and prints the sum of its digits.

## 2. What the program does

This program asks the user for a whole number, handles negative numbers by
using their absolute value, repeatedly extracts the last digit with modulo
10 and removes it with integer division by 10, and prints the sum.

## 3. The approach, step by step

1. Write `read_integer(prompt)` which loops until the user enters a valid
   integer, catching `ValueError` for non-integer input.
2. Write `sum_of_digits(number)`:
   - Take the absolute value so negative numbers work.
   - Initialize `total` to 0.
   - While the number is greater than 0, add `number % 10` to `total` and
     set `number = number // 10`.
   - Return `total`.
3. In `main()`, print a header, read the number, call `sum_of_digits()`,
   and print the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Sum of digits.

Computes the sum of the digits of a whole number entered by the user.

For example, the sum of digits of 12345 is 1+2+3+4+5 = 15. The program
handles negative numbers by summing the digits of their absolute value.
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


def sum_of_digits(number):
    """Return the sum of the digits of `number`."""
    number = abs(number)
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total


def main():
    """Run the sum of digits program."""
    print("Sum of Digits")

    number = read_integer("Enter a whole number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    result = sum_of_digits(number)
    print(f"The sum of the digits of {number} is {result}.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_integer(prompt)` — loops until `int(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `sum_of_digits(number)` — takes `abs(number)`, then loops extracting the
  last digit (`number % 10`) and adding it to `total`, shrinking `number`
  with `number //= 10` until nothing remains.
- `main()` — prints the header, reads the number (checking for `None`),
  computes the sum, and prints the result.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/16-sum-of-digits/main.py
```

Sample run (user input shown in **bold**):

```
Sum of Digits
Enter a whole number: 12345
The sum of the digits of 12345 is 15.
```

Real output captured from the terminal:

- `12345` → `The sum of the digits of 12345 is 15.`
- `100` → `The sum of the digits of 100 is 1.`
- `-45` → `The sum of the digits of -45 is 9.` (absolute value used)
- `0` → `The sum of the digits of 0 is 0.`
- Invalid text → `Invalid input. Please enter a whole number.`

## 7. Key concepts learned

- Modulo `%` and integer division `//` to extract and remove digits.
- Accumulating a sum in a variable.
- `abs()` to handle negative numbers.
- `while` loop that runs while a value is greater than zero.
- `try`/`except ValueError` for integer input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Extend the program to repeat the process until the result is a single digit
(the digital root). For example, 9875 → 9+8+7+5 = 29 → 2+9 = 11 → 1+1 = 2.
Reuse `sum_of_digits()` in a loop and test with several numbers.
