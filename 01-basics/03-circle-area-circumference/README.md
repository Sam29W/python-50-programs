# Circle Area and Circumference

## 1. The problem

Given the radius of a circle, we want to find its area and the distance
around it (circumference). The formulas are:

- Area: `A = π × r²`
- Circumference: `C = 2 × π × r`

A beginner needs a program that reads a radius, checks it is valid, and
prints both results.

## 2. What the program does

This program asks the user for the radius of a circle, then calculates and
prints:

- The area (`π × r²`)
- The circumference (`2 × π × r`)

It validates the input: non-numeric text is rejected with a friendly
message, and a negative radius is rejected because a radius cannot be
negative. Results are rounded to two decimal places.

## 3. The approach, step by step

1. Define a constant `PI = 3.141592653589793`.
2. Write `read_radius(prompt)` which loops until the user enters a valid,
   non-negative number, catching `ValueError` for non-numeric input.
3. Write `circle_area(radius)` which returns `PI × radius × radius`.
4. Write `circle_circumference(radius)` which returns `2 × PI × radius`.
5. In `main()`, print a header, read the radius, compute area and
   circumference, and print both formatted to two decimal places.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Circle area and circumference calculator.

Computes the area and circumference of a circle from its radius.

The program reads a radius from the user, validates that it is a non-negative
number, then prints the area and circumference using the math constant pi.
"""

PI = 3.141592653589793


def read_radius(prompt):
    """Prompt for a radius until a valid non-negative number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            radius = float(line)
        except ValueError:
            print("Invalid input. Please enter a numeric radius.")
            continue
        if radius < 0:
            print("Radius cannot be negative. Please try again.")
            continue
        return radius


def circle_area(radius):
    """Return the area of a circle with the given radius."""
    return PI * radius * radius


def circle_circumference(radius):
    """Return the circumference of a circle with the given radius."""
    return 2 * PI * radius


def main():
    """Run the circle area and circumference program."""
    print("Circle Area and Circumference Calculator")

    radius = read_radius("Enter the radius of the circle: ")
    if radius is None:
        print("Input ended. Goodbye!")
        return

    area = circle_area(radius)
    circumference = circle_circumference(radius)

    print(f"Radius: {radius}")
    print(f"Area: {area:.2f}")
    print(f"Circumference: {circumference:.2f}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `PI = 3.141592653589793` — the value of pi used in both formulas.
- `read_radius(prompt)` — loops until `float(line)` succeeds and the value is
  non-negative; on `ValueError` it prints a message and asks again, and on a
  negative value it prints a message and asks again. Returns `None` if input
  ends.
- `circle_area(radius)` — applies `A = π × r²` and returns the result.
- `circle_circumference(radius)` — applies `C = 2 × π × r` and returns the
  result.
- `main()` — prints the header, reads the radius (checking for `None`),
  computes area and circumference, and prints them with `:.2f` formatting
  for two decimal places.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/03-circle-area-circumference/main.py
```

Sample run (user input shown in **bold**):

```
Circle Area and Circumference Calculator
Enter the radius of the circle: 7
Radius: 7.0
Area: 153.94
Circumference: 43.98
```

Real output captured from the terminal:

- Radius `7` → `Area: 153.94`, `Circumference: 43.98`
- Invalid text `abc` → `Invalid input. Please enter a numeric radius.`
- Negative value `-5` → `Radius cannot be negative. Please try again.`

## 7. Key concepts learned

- Named constants (`PI`).
- `try`/`except ValueError` for numeric input validation.
- Rejecting invalid domain values (negative radius).
- `f-string` formatting with `:.2f` for two decimal places.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a third output: the diameter (`2 × r`). Add a `circle_diameter()`
function, print it in `main()`, and test with radius `7` (diameter should
be `14.0`).
