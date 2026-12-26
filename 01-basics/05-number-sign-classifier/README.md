# Number Sign Classifier

## 1. The problem

Given a number, we want to know whether it is positive, negative, or exactly
zero. A beginner needs a program that reads a number and classifies it using
simple comparisons.

## 2. What the program does

This program asks the user for a number and prints whether it is positive,
negative, or zero. It validates that the input is numeric and handles
non-numeric input with a friendly message.

## 3. The approach, step by step

1. Write `read_number(prompt)` which loops until the user enters a valid
   number, catching `ValueError` for non-numeric input.
2. Write `classify_number(number)` which returns `"positive"`, `"negative"`,
   or `"zero"` using `if`/`elif`/`else` comparisons.
3. In `main()`, print a header, read the number, call `classify_number()`,
   and print the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Number sign classifier.

Classifies a number as positive, negative, or zero.

The program reads a number from the user and prints whether it is positive,
negative, or zero. Non-numeric input is handled gracefully.
"""


def read_number(prompt):
    """Prompt for a number until a valid numeric value is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            return float(line)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def classify_number(number):
    """Return 'positive', 'negative', or 'zero' for the given number."""
    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"


def main():
    """Run the number sign classifier program."""
    print("Number Sign Classifier")

    number = read_number("Enter a number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    classification = classify_number(number)
    print(f"{number} is {classification}.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_number(prompt)` — loops until `float(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `classify_number(number)` — returns `"positive"` if `number > 0`,
  `"negative"` if `number < 0`, otherwise `"zero"`.
- `main()` — prints the header, reads the number (checking for `None`),
  calls `classify_number()`, and prints `number is classification`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/05-number-sign-classifier/main.py
```

Sample runs (user input shown in **bold**):

```
Number Sign Classifier
Enter a number: 42
42.0 is positive.
```

```
Number Sign Classifier
Enter a number: 0
0.0 is zero.
```

Real output captured from the terminal:

- `42` → `42.0 is positive.`
- `-7` → `-7.0 is negative.`
- `0` → `0.0 is zero.`
- Invalid text → `Invalid input. Please enter a numeric value.`

## 7. Key concepts learned

- Comparison operators `>`, `<`, and `==`.
- `if`/`elif`/`else` branching.
- `try`/`except ValueError` for numeric input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Extend the program to also tell the user whether the number is an integer
or a decimal (whole number vs. fractional). For example, `4` is a whole
number while `4.5` is a decimal. Test with both kinds of input.
