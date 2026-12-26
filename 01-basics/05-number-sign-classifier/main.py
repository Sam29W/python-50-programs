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
