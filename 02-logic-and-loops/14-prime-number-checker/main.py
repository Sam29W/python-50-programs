"""Prime number checker.

Determines whether a whole number entered by the user is prime.

A prime number is greater than 1 and has no divisors other than 1 and itself.
The program checks divisibility up to the square root of the number for
efficiency and prints the result.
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


def is_prime(number):
    """Return True if the number is prime, otherwise False."""
    if number <= 1:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


def main():
    """Run the prime number checker program."""
    print("Prime Number Checker")

    number = read_integer("Enter a whole number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    if is_prime(number):
        print(f"{number} is prime.")
    else:
        print(f"{number} is not prime.")


if __name__ == "__main__":
    main()
