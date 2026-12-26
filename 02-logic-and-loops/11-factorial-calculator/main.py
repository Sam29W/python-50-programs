"""Factorial calculator.

Computes the factorial of a non-negative integer entered by the user.

The factorial of n (written n!) is the product of all positive integers
from 1 to n. By definition, 0! = 1. The program validates the input and
prints the result.
"""


def read_non_negative_integer(prompt):
    """Prompt for a non-negative integer until a valid one is entered."""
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
        if number < 0:
            print("Number must be non-negative. Please try again.")
            continue
        return number


def factorial(n):
    """Return the factorial of a non-negative integer n."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def main():
    """Run the factorial calculator program."""
    print("Factorial Calculator")

    n = read_non_negative_integer("Enter a non-negative integer: ")
    if n is None:
        print("Input ended. Goodbye!")
        return

    result = factorial(n)
    print(f"{n}! = {result}")


if __name__ == "__main__":
    main()
