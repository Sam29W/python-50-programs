"""Sum of digits.

Computes the sum of the digits of a whole number entered by the user.

For example, the sum of digits of 12345 is 1+2+3+4+5 = 15. The program
handles negative numbers by summing the digits of their absolute value.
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


def sum_of_digits(number):
    """Return the sum of the digits of `number`."""
    number = abs(number)
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total


def main():
    """Run the sum of digits program."""
    print("Sum of Digits")

    number = read_integer("Enter a whole number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    result = sum_of_digits(number)
    print(f"The sum of the digits of {number} is {result}.")


if __name__ == "__main__":
    main()
