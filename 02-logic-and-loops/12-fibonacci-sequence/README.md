# Fibonacci Sequence Generator

## 1. The problem

The Fibonacci sequence is a famous series of numbers where each number is the
sum of the two preceding ones: 0, 1, 1, 2, 3, 5, 8, 13, ... It starts with 0
and 1. A beginner needs a program that prints the first n terms of the
sequence.

## 2. What the program does

This program asks the user how many terms they want, validates that the
number is positive, generates the first n Fibonacci numbers, and prints them
as a comma-separated list.

## 3. The approach, step by step

1. Write `read_positive_integer(prompt)` which loops until the user enters a
   valid positive integer, catching `ValueError` for non-integer input and
   rejecting values ≤ 0.
2. Write `fibonacci_sequence(terms)` which uses two variables `a` and `b`
   (starting at 0 and 1) and appends `a` to a list `terms` times, updating
   `a, b = b, a + b` each iteration.
3. In `main()`, print a header, read the number of terms, generate the
   sequence, and print it joined by commas.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Fibonacci sequence generator.

Prints the first n terms of the Fibonacci sequence.

The Fibonacci sequence starts with 0 and 1, and each subsequent term is the
sum of the two preceding ones: 0, 1, 1, 2, 3, 5, 8, ... The program reads
how many terms the user wants, validates the input, and prints the sequence.
"""


def read_positive_integer(prompt):
    """Prompt for a positive integer until a valid one is entered."""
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
        if number <= 0:
            print("Number must be positive. Please try again.")
            continue
        return number


def fibonacci_sequence(terms):
    """Return a list containing the first `terms` Fibonacci numbers."""
    sequence = []
    a, b = 0, 1
    for _ in range(terms):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def main():
    """Run the Fibonacci sequence program."""
    print("Fibonacci Sequence Generator")

    terms = read_positive_integer("How many terms do you want? ")
    if terms is None:
        print("Input ended. Goodbye!")
        return

    sequence = fibonacci_sequence(terms)
    print("Fibonacci sequence:", ", ".join(str(num) for num in sequence))


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_positive_integer(prompt)` — loops until `int(line)` succeeds and the
  value is > 0; on `ValueError` it prints a message and asks again, and on a
  non-positive value it prints a message and asks again. Returns `None` if
  input ends.
- `fibonacci_sequence(terms)` — starts `a = 0, b = 1`, appends `a` to the
  list each iteration, then shifts `a, b = b, a + b`. After `terms`
  iterations the list holds the first `terms` Fibonacci numbers.
- `main()` — prints the header, reads the number of terms (checking for
  `None`), generates the sequence, and prints it joined by `", "`.
- `", ".join(str(num) for num in sequence)` — converts each number to a
  string and joins them with commas.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/12-fibonacci-sequence/main.py
```

Sample run (user input shown in **bold**):

```
Fibonacci Sequence Generator
How many terms do you want? 6
Fibonacci sequence: 0, 1, 1, 2, 3, 5
```

Real output captured from the terminal:

- `6` → `Fibonacci sequence: 0, 1, 1, 2, 3, 5`
- `1` → `Fibonacci sequence: 0`
- `10` → `Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34`
- Invalid text → `Invalid input. Please enter a whole number.`
- `0` or `-5` → `Number must be positive. Please try again.`

## 7. Key concepts learned

- `for` loops with `range()`.
- Tuple unpacking to update two variables at once (`a, b = b, a + b`).
- Building a list with `.append()`.
- `str.join()` to create a comma-separated string.
- `try`/`except ValueError` for integer input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Print each term on its own line with its position (1-based), e.g. `Term 1:
0`, `Term 2: 1`, etc. Use `enumerate()` starting at 1. Test with several
term counts.
