"""Multiplication table.

Prints the multiplication table for a number up to a given limit.

The program reads a number and a limit from the user, then prints the table
(number × 1, number × 2, ..., number × limit). Both inputs are validated.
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


def read_positive_integer(prompt):
    """Prompt for a positive integer until a valid one is entered."""
    while True:
        number = read_integer(prompt)
        if number is None:
            return None
        if number <= 0:
            print("Number must be positive. Please try again.")
            continue
        return number


def print_multiplication_table(number, limit):
    """Print the multiplication table for `number` up to `limit`."""
    print(f"Multiplication table for {number}:")
    for i in range(1, limit + 1):
        print(f"{number} x {i} = {number * i}")


def main():
    """Run the multiplication table program."""
    print("Multiplication Table")

    number = read_integer("Enter a number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    limit = read_positive_integer("Enter the limit (how many multiples): ")
    if limit is None:
        print("Input ended. Goodbye!")
        return

    print_multiplication_table(number, limit)


if __name__ == "__main__":
    main()
