# Swap Two Numbers

## 1. The problem

Given two numbers, we want to exchange their values so that the first
variable holds what the second held, and vice versa. A beginner needs a
program that shows the values before and after the swap.

## 2. What the program does

This program asks the user for two numbers, prints them, swaps them, and
prints the swapped values. It validates that both inputs are numeric.

## 3. The approach, step by step

1. Write `read_number(prompt)` which loops until the user enters a valid
   number, catching `ValueError` for non-numeric input.
2. In `main()`, print a header, read the first number, then the second
   number.
3. Print the values before swapping.
4. Swap the two variables using Python's tuple unpacking: `first, second =
   second, first`.
5. Print the values after swapping.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Swap two numbers.

Swaps the values of two variables and displays them before and after.

The program reads two numbers from the user, prints them, swaps them using
tuple unpacking, and prints the swapped values. Non-numeric input is handled
gracefully.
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


def main():
    """Run the swap two numbers program."""
    print("Swap Two Numbers")

    first = read_number("Enter the first number: ")
    if first is None:
        print("Input ended. Goodbye!")
        return

    second = read_number("Enter the second number: ")
    if second is None:
        print("Input ended. Goodbye!")
        return

    print(f"Before swapping: first = {first}, second = {second}")

    # Pythonic swap using tuple unpacking.
    first, second = second, first

    print(f"After swapping:  first = {first}, second = {second}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_number(prompt)` — loops until `float(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `main()` — prints the header, reads two numbers (each checked for `None`),
  prints them before swapping, swaps them with `first, second = second,
  first`, and prints them after swapping.
- `first, second = second, first` — Python's tuple unpacking swaps the two
  values in a single line without needing a temporary variable.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/07-swap-two-numbers/main.py
```

Sample run (user input shown in **bold**):

```
Swap Two Numbers
Enter the first number: 10
Enter the second number: 20
Before swapping: first = 10.0, second = 20.0
After swapping:  first = 20.0, second = 10.0
```

Real output captured from the terminal:

- `10`, `20` → `Before swapping: first = 10.0, second = 20.0` then
  `After swapping: first = 20.0, second = 10.0`
- Invalid text → `Invalid input. Please enter a numeric value.`

## 7. Key concepts learned

- Reading multiple inputs.
- Tuple unpacking to swap values without a temporary variable.
- `try`/`except ValueError` for numeric input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Extend the program to swap three numbers in a cycle (first → second → third
→ first). For example, `1, 2, 3` becomes `3, 1, 2`. Use tuple unpacking and
test with different values.
