# Binary to Decimal Converter

## 1. The problem

Computers represent numbers in binary (base 2), using only the digits 0 and
1. A beginner needs a program that reads a binary number and converts it to
decimal (base 10) using positional notation.

## 2. What the program does

This program:

- Asks the user for a binary number (a string of 0s and 1s).
- Validates that the input contains only 0s and 1s and is not empty.
- Converts the binary string to decimal by processing each digit from left
  to right: `decimal = decimal * 2 + digit`.
- Prints the result as `Binary X = Decimal Y`.

## 3. The approach, step by step

1. Write `read_binary(prompt)` which loops until the user enters a
   non-empty string containing only `0` and `1`.
2. Write `binary_to_decimal(binary)` which initializes `decimal = 0` and,
   for each character in the string, computes
   `decimal = decimal * 2 + int(char)`.
3. In `main()`, print a header, read the binary string, convert it, and
   print the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Binary to decimal converter.

Converts a binary number (base 2) entered by the user into decimal (base 10).

The program reads a binary string, validates that it contains only 0s and
1s, computes the decimal value using positional notation, and prints the
result.
"""


def read_binary(prompt):
    """Prompt for a binary string until a valid one is entered."""
    while True:
        try:
            text = input(prompt)
        except EOFError:
            return None
        text = text.strip()
        if text == "":
            print("Please enter a binary number.")
            continue
        if all(char in "01" for char in text):
            return text
        print("Invalid input. A binary number contains only 0s and 1s.")


def binary_to_decimal(binary):
    """Return the decimal value of a binary string."""
    decimal = 0
    for char in binary:
        decimal = decimal * 2 + int(char)
    return decimal


def main():
    """Run the binary to decimal converter program."""
    print("Binary to Decimal Converter")

    binary = read_binary("Enter a binary number: ")
    if binary is None:
        print("Input ended. Goodbye!")
        return

    decimal = binary_to_decimal(binary)
    print(f"Binary {binary} = Decimal {decimal}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_binary(prompt)` — strips the input, rejects empty strings, and uses
  `all(char in "01" for char in text)` to confirm every character is 0 or 1.
  Returns `None` if input ends.
- `binary_to_decimal(binary)` — starts `decimal` at 0; for each digit it
  multiplies the current value by 2 and adds the digit. This is positional
  notation: for `1010`, it computes `((1×2+0)×2+1)×2+0 = 10`.
- `main()` — prints the header, reads the binary string (checking for
  `None`), converts it, and prints `Binary X = Decimal Y`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/47-binary-to-decimal-converter/main.py
```

Sample run (user input shown in **bold**):

```
Binary to Decimal Converter
Enter a binary number: 1010
Binary 1010 = Decimal 10
```

Real output captured from the terminal:

- `1010` → `Binary 1010 = Decimal 10` (1×8 + 0×4 + 1×2 + 0×1 = 10)
- `1111` → `Binary 1111 = Decimal 15`
- `0` → `Binary 0 = Decimal 0`
- `100` → `Binary 100 = Decimal 4`
- Invalid text → `Invalid input. A binary number contains only 0s and 1s.`
- Empty input → `Please enter a binary number.`

## 7. Key concepts learned

- String validation with `all()` and a generator expression.
- Positional notation: converting base 2 to base 10 by multiplying by 2.
- `int(char)` to convert a digit character to its integer value.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a reverse converter: decimal to binary. Repeatedly divide the number by
2, collect the remainders, and reverse them to get the binary string. Add a
menu so the user can choose which direction to convert, and test both ways.
