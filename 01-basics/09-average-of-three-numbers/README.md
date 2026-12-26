# Average of Three Numbers

## 1. The problem

Given three numbers, we want to find their average (mean). A beginner needs a
program that reads three numbers, adds them, divides by three, and prints the
result.

## 2. What the program does

This program asks the user for three numbers, validates each one, computes
their average `(a + b + c) / 3`, and prints the result rounded to two
decimal places.

## 3. The approach, step by step

1. Write `read_number(prompt)` which loops until the user enters a valid
   number, catching `ValueError` for non-numeric input.
2. Write `average_of_three(a, b, c)` which returns `(a + b + c) / 3`.
3. In `main()`, print a header, read the three numbers, call
   `average_of_three()`, and print the result formatted to two decimal places.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Average of three numbers.

Computes the average of three numbers entered by the user.

The program reads three numbers, validates each one, adds them up, divides by
three, and prints the result. Non-numeric input is handled gracefully.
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


def average_of_three(a, b, c):
    """Return the average of three numbers."""
    return (a + b + c) / 3


def main():
    """Run the average of three numbers program."""
    print("Average of Three Numbers")

    first = read_number("Enter the first number: ")
    if first is None:
        print("Input ended. Goodbye!")
        return

    second = read_number("Enter the second number: ")
    if second is None:
        print("Input ended. Goodbye!")
        return

    third = read_number("Enter the third number: ")
    if third is None:
        print("Input ended. Goodbye!")
        return

    result = average_of_three(first, second, third)
    print(f"The average of {first}, {second}, and {third} is {result:.2f}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_number(prompt)` — loops until `float(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `average_of_three(a, b, c)` — returns `(a + b + c) / 3`.
- `main()` — prints the header, reads three numbers (each checked for `None`),
  computes the average, and prints `The average of a, b, and c is result` with
  `:.2f` formatting.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/09-average-of-three-numbers/main.py
```

Sample run (user input shown in **bold**):

```
Average of Three Numbers
Enter the first number: 10
Enter the second number: 20
Enter the third number: 30
The average of 10.0, 20.0, and 30.0 is 20.00
```

Real output captured from the terminal:

- `10`, `20`, `30` → `The average of 10.0, 20.0, and 30.0 is 20.00`
- Invalid text → `Invalid input. Please enter a numeric value.`

## 7. Key concepts learned

- Reading multiple validated inputs.
- Arithmetic: sum and division.
- `try`/`except ValueError` for numeric input validation.
- `f-string` formatting with `:.2f` for two decimal places.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Generalize the program to average any count of numbers. Ask the user how
many numbers they want to average, read that many, store them in a list, and
use `sum(numbers) / len(numbers)`. Test with 2, 4, and 5 numbers.
