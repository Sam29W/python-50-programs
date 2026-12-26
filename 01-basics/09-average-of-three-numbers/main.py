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
