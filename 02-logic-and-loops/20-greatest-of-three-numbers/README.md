# Greatest of Three Numbers

## 1. The problem

Given three whole numbers, we want to find the largest one. A beginner needs
a program that reads three numbers and prints the greatest of them, handling
ties correctly.

## 2. What the program does

This program asks the user for three whole numbers, validates each one, uses
Python's built-in `max()` to find the largest, and prints the result in the
form `The greatest of a, b, and c is result.`

## 3. The approach, step by step

1. Write `read_integer(prompt)` which loops until the user enters a valid
   integer, catching `ValueError` for non-integer input.
2. Write `greatest_of_three(a, b, c)` which returns `max(a, b, c)`.
3. In `main()`, print a header, read the three numbers, call
   `greatest_of_three()`, and print the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Greatest of three numbers.

Finds the largest of three whole numbers entered by the user.

The program reads three numbers, compares them, and prints the largest. It
handles ties by reporting the shared largest value.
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


def greatest_of_three(a, b, c):
    """Return the largest of three numbers."""
    return max(a, b, c)


def main():
    """Run the greatest of three numbers program."""
    print("Greatest of Three Numbers")

    first = read_integer("Enter the first number: ")
    if first is None:
        print("Input ended. Goodbye!")
        return

    second = read_integer("Enter the second number: ")
    if second is None:
        print("Input ended. Goodbye!")
        return

    third = read_integer("Enter the third number: ")
    if third is None:
        print("Input ended. Goodbye!")
        return

    result = greatest_of_three(first, second, third)
    print(f"The greatest of {first}, {second}, and {third} is {result}.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_integer(prompt)` — loops until `int(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `greatest_of_three(a, b, c)` — returns `max(a, b, c)`, Python's built-in
  function that returns the largest of its arguments. Ties are handled
  naturally since `max` returns the largest value.
- `main()` — prints the header, reads three numbers (each checked for `None`),
  computes the greatest, and prints the result.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/20-greatest-of-three-numbers/main.py
```

Sample run (user input shown in **bold**):

```
Greatest of Three Numbers
Enter the first number: 10
Enter the second number: 25
Enter the third number: 15
The greatest of 10, 25, and 15 is 25.
```

Real output captured from the terminal:

- `10`, `25`, `15` → `The greatest of 10, 25, and 15 is 25.`
- `7`, `7`, `7` → `The greatest of 7, 7, and 7 is 7.` (ties handled)
- `-5`, `0`, `5` → `The greatest of -5, 0, and 5 is 5.`
- Invalid text → `Invalid input. Please enter a whole number.`

## 7. Key concepts learned

- Reading multiple validated inputs.
- Built-in `max()` function for comparison.
- `try`/`except ValueError` for integer input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Generalize to any count of numbers. Ask the user how many numbers they want
to compare, read that many into a list, and use `max(numbers)` to find the
largest. Test with 2, 4, and 6 numbers.
