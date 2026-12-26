"""Reverse a number.

Reverses the digits of an integer entered by the user.

For example, 12345 becomes 54321, and -123 becomes -321. Trailing zeros in
the original number become leading zeros which are dropped (1200 becomes 21).
The program preserves the sign of negative numbers.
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


def reverse_number(number):
    """Return the integer obtained by reversing the digits of `number`."""
    negative = number < 0
    number = abs(number)
    reversed_number = 0
    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10
    return -reversed_number if negative else reversed_number


def main():
    """Run the reverse a number program."""
    print("Reverse a Number")

    number = read_integer("Enter a whole number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    reversed_number = reverse_number(number)
    print(f"The reverse of {number} is {reversed_number}.")


if __name__ == "__main__":
    main()
