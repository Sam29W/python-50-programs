# Reverse a Number

## 1. The problem

Given an integer, we want to reverse its digits. For example, 12345 becomes
54321, and -123 becomes -321. Trailing zeros in the original number are
dropped when reversed (1200 becomes 21). A beginner needs a program that
reads a number and prints its digit-reversed form, preserving the sign.

## 2. What the program does

This program asks the user for a whole number, reverses its digits using
arithmetic (modulo and integer division), and prints the result. Negative
numbers keep their minus sign.

## 3. The approach, step by step

1. Write `read_integer(prompt)` which loops until the user enters a valid
   integer, catching `ValueError` for non-integer input.
2. Write `reverse_number(number)`:
   - Remember whether the number is negative, then work with its absolute
     value.
   - Repeatedly take the last digit (`number % 10`), append it to the
     reversed result (`reversed_number * 10 + digit`), and remove the last
     digit (`number //= 10`) until nothing remains.
   - Restore the negative sign if needed.
3. In `main()`, print a header, read the number, call `reverse_number()`,
   and print the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Reverse a number.

Reverses the digits of an integer entered by the user.

For example, 12345 becomes 54321, and -123 becomes -321. Trailing zeros in
the original number become leading zeros which are dropped (1200 becomes 21).
The program preserves the sign of negative numbers.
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


def reverse_number(number):
    """Return the integer obtained by reversing the digits of `number`."""
    negative = number < 0
    number = abs(number)
    reversed_number = 0
    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10
    return -reversed_number if negative else reversed_number


def main():
    """Run the reverse a number program."""
    print("Reverse a Number")

    number = read_integer("Enter a whole number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    reversed_number = reverse_number(number)
    print(f"The reverse of {number} is {reversed_number}.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_integer(prompt)` — loops until `int(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `reverse_number(number)` — records the sign, takes the absolute value, then
  loops extracting digits from the right (`number % 10`) and building the
  reversed number (`reversed_number * 10 + digit`), shrinking `number` with
  `number //= 10`. Restores the sign at the end.
- `main()` — prints the header, reads the number (checking for `None`),
  calls `reverse_number()`, and prints the result.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/15-reverse-a-number/main.py
```

Sample runs (user input shown in **bold**):

```
Reverse a Number
Enter a whole number: 12345
The reverse of 12345 is 54321.
```

```
Reverse a Number
Enter a whole number: -123
The reverse of -123 is -321.
```

Real output captured from the terminal:

- `12345` → `The reverse of 12345 is 54321.`
- `-123` → `The reverse of -123 is -321.`
- `1200` → `The reverse of 1200 is 21.` (trailing zeros dropped)
- `0` → `The reverse of 0 is 0.`
- Invalid text → `Invalid input. Please enter a whole number.`

## 7. Key concepts learned

- Modulo `%` and integer division `//` to extract and remove digits.
- Building a reversed number digit by digit.
- Preserving the sign of negative numbers.
- `while` loop that runs while a value is greater than zero.
- `try`/`except ValueError` for integer input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Check whether a number is a palindrome by comparing it to its reverse (treat
the sign appropriately). For example, 121 reversed is 121, so it is a
palindrome; 123 reversed is 321, so it is not. Reuse `reverse_number()` and
test with several numbers.
