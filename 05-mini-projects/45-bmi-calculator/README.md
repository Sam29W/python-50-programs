# BMI Calculator

## 1. The problem

Body Mass Index (BMI) is a measure of body fat based on weight and height.
It is calculated as weight (kg) divided by height squared (m²). A beginner
needs a program that reads weight and height, computes BMI, and classifies
the result into standard categories.

## 2. What the program does

This program:

- Asks for weight in kilograms and height in meters.
- Validates that both are positive numbers.
- Computes `BMI = weight / (height × height)`.
- Classifies the BMI using the standard WHO categories:
  - Under 18.5 → Underweight
  - 18.5 to under 25 → Normal weight
  - 25 to under 30 → Overweight
  - 30 and over → Obese
- Prints the BMI and the category.

## 3. The approach, step by step

1. Write `read_positive_float(prompt)` which loops until the user enters a
   valid positive number, catching `ValueError` for non-numeric input.
2. Write `calculate_bmi(weight, height)` which returns
   `weight / (height * height)`.
3. Write `bmi_category(bmi)` which returns the WHO category using
   `if`/`elif`/`else`.
4. In `main()`, print a header, read weight and height, compute BMI, get the
   category, and print the result.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""BMI calculator.

Computes the Body Mass Index (BMI) from weight and height and reports the
category.

The program reads the user's weight in kilograms and height in meters,
calculates BMI = weight / height², and classifies the result as underweight,
normal weight, overweight, or obese using the standard WHO categories.
Invalid input is handled gracefully.
"""


def read_positive_float(prompt):
    """Prompt for a positive number until a valid one is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            value = float(line)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if value <= 0:
            print("Value must be positive. Please try again.")
            continue
        return value


def calculate_bmi(weight, height):
    """Return the BMI given weight in kg and height in meters."""
    return weight / (height * height)


def bmi_category(bmi):
    """Return the WHO category for a BMI value."""
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal weight"
    if bmi < 30:
        return "Overweight"
    return "Obese"


def main():
    """Run the BMI calculator program."""
    print("BMI Calculator")

    weight = read_positive_float("Enter your weight in kilograms: ")
    if weight is None:
        print("Input ended. Goodbye!")
        return

    height = read_positive_float("Enter your height in meters: ")
    if height is None:
        print("Input ended. Goodbye!")
        return

    bmi = calculate_bmi(weight, height)
    category = bmi_category(bmi)

    print(f"Your BMI is {bmi:.1f} — {category}.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_positive_float(prompt)` — loops until `float(line)` succeeds and the
  value is greater than 0; on `ValueError` prints a message and asks again,
  and on a non-positive value prints a message and asks again. Returns
  `None` if input ends.
- `calculate_bmi(weight, height)` — returns `weight / (height * height)`.
- `bmi_category(bmi)` — returns `"Underweight"` for `< 18.5`, `"Normal
  weight"` for `< 25`, `"Overweight"` for `< 30`, and `"Obese"` otherwise.
- `main()` — prints the header, reads weight and height (each checked for
  `None`), computes BMI and category, and prints `Your BMI is X — Category.`
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/45-bmi-calculator/main.py
```

Sample run (user input shown in **bold**):

```
BMI Calculator
Enter your weight in kilograms: 70
Enter your height in meters: 1.75
Your BMI is 22.9 — Normal weight.
```

Real output captured from the terminal:

- `70`, `1.75` → `Your BMI is 22.9 — Normal weight.`
- `50`, `1.70` → `Your BMI is 17.3 — Underweight.` (50 / 2.89 ≈ 17.3)
- `90`, `1.70` → `Your BMI is 31.1 — Obese.` (90 / 2.89 ≈ 31.1)
- Invalid text → `Invalid input. Please enter a number.`
- `0` or `-5` → `Value must be positive. Please try again.`

## 7. Key concepts learned

- `float()` for reading decimal numbers.
- Arithmetic: division and exponentiation via multiplication.
- `if`/`elif`/`else` for range-based classification.
- `try`/`except ValueError` for numeric input validation.
- Rejecting invalid domain values (non-positive weight/height).
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add support for imperial units: let the user choose metric (kg/m) or
imperial (lbs/in), convert imperial to metric (`1 lb = 0.453592 kg`,
`1 inch = 0.0254 m`), then compute BMI as usual. Test with both systems.
