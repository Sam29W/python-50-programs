"""Greatest of three numbers.

Finds the largest of three whole numbers entered by the user.

The program reads three numbers, compares them, and prints the largest. It
handles ties by reporting the shared largest value.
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


def greatest_of_three(a, b, c):
    """Return the largest of three numbers."""
    return max(a, b, c)


def main():
    """Run the greatest of three numbers program."""
    print("Greatest of Three Numbers")

    first = read_integer("Enter the first number: ")
    if first is None:
        print("Input ended. Goodbye!")
        return

    second = read_integer("Enter the second number: ")
    if second is None:
        print("Input ended. Goodbye!")
        return

    third = read_integer("Enter the third number: ")
    if third is None:
        print("Input ended. Goodbye!")
        return

    result = greatest_of_three(first, second, third)
    print(f"The greatest of {first}, {second}, and {third} is {result}.")


if __name__ == "__main__":
    main()
