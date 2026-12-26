# Kilometer to Miles Converter

## 1. The problem

Distances are measured in kilometers in most countries and in miles in a few
others (such as the United States). A beginner needs a program that converts
a distance from kilometers to miles using the conversion factor
1 mile = 1.60934 kilometers.

## 2. What the program does

This program asks the user for a distance in kilometers, validates that it is
non-negative, divides by 1.60934, and prints the result in miles rounded to
two decimal places.

## 3. The approach, step by step

1. Define a constant `KILOMETERS_PER_MILE = 1.60934`.
2. Write `read_distance(prompt)` which loops until the user enters a valid,
   non-negative number, catching `ValueError` for non-numeric input.
3. Write `kilometers_to_miles(kilometers)` which returns
   `kilometers / KILOMETERS_PER_MILE`.
4. In `main()`, print a header, read the distance, convert it, and print the
   result formatted to two decimal places.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Kilometer to miles converter.

Converts a distance in kilometers to miles.

The program reads a distance in kilometers, validates it, multiplies by the
conversion factor, and prints the result in miles.
"""

KILOMETERS_PER_MILE = 1.60934


def read_distance(prompt):
    """Prompt for a distance until a valid non-negative number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            distance = float(line)
        except ValueError:
            print("Invalid input. Please enter a numeric distance.")
            continue
        if distance < 0:
            print("Distance cannot be negative. Please try again.")
            continue
        return distance


def kilometers_to_miles(kilometers):
    """Convert a distance from kilometers to miles."""
    return kilometers / KILOMETERS_PER_MILE


def main():
    """Run the kilometer to miles converter program."""
    print("Kilometer to Miles Converter")

    kilometers = read_distance("Enter distance in kilometers: ")
    if kilometers is None:
        print("Input ended. Goodbye!")
        return

    miles = kilometers_to_miles(kilometers)
    print(f"{kilometers} kilometers = {miles:.2f} miles")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `KILOMETERS_PER_MILE = 1.60934` — the number of kilometers in one mile.
- `read_distance(prompt)` — loops until `float(line)` succeeds and the value
  is non-negative; on `ValueError` it prints a message and asks again, and
  on a negative value it prints a message and asks again. Returns `None` if
  input ends.
- `kilometers_to_miles(kilometers)` — returns `kilometers / KILOMETERS_PER_MILE`.
- `main()` — prints the header, reads the distance (checking for `None`),
  converts to miles, and prints `kilometers kilometers = miles miles` with
  `:.2f` formatting.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/08-kilometer-to-miles/main.py
```

Sample run (user input shown in **bold**):

```
Kilometer to Miles Converter
Enter distance in kilometers: 10
10.0 kilometers = 6.21 miles
```

Real output captured from the terminal:

- `10` → `10.0 kilometers = 6.21 miles` (10 ÷ 1.60934 ≈ 6.2137)
- Invalid text → `Invalid input. Please enter a numeric distance.`
- `-5` → `Distance cannot be negative. Please try again.`

## 7. Key concepts learned

- Named constants for conversion factors.
- `try`/`except ValueError` for numeric input validation.
- Rejecting invalid domain values (negative distance).
- `f-string` formatting with `:.2f` for two decimal places.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a reverse option: convert miles to kilometers. Add a menu asking which
direction the user wants, write a `miles_to_kilometers()` function, and test
both directions with different distances.
