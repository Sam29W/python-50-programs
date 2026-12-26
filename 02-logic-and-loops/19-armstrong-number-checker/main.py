"""Armstrong number checker.

Determines whether a whole number entered by the user is an Armstrong number.

An Armstrong number (narcissistic number) is a number that equals the sum of
its own digits each raised to the power of the number of digits. For example,
153 is an Armstrong number because 1^3 + 5^3 + 3^3 = 153.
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


def is_armstrong(number):
    """Return True if `number` is an Armstrong number, otherwise False."""
    digits = str(number)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return total == number


def main():
    """Run the Armstrong number checker program."""
    print("Armstrong Number Checker")

    number = read_non_negative_integer("Enter a non-negative integer: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    if is_armstrong(number):
        print(f"{number} is an Armstrong number.")
    else:
        print(f"{number} is not an Armstrong number.")


if __name__ == "__main__":
    main()
