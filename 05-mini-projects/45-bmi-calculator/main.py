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
