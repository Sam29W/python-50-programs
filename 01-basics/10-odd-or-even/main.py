"""Odd or even checker.

Determines whether a whole number entered by the user is odd or even.

The program reads an integer, checks the remainder when divided by two, and
prints whether the number is odd or even. Non-integer input is handled
gracefully.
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


def is_even(number):
    """Return True if the number is even, otherwise False."""
    return number % 2 == 0


def main():
    """Run the odd or even checker program."""
    print("Odd or Even Checker")

    number = read_integer("Enter a whole number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    if is_even(number):
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")


if __name__ == "__main__":
    main()
