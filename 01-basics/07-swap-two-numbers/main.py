"""Swap two numbers.

Swaps the values of two variables and displays them before and after.

The program reads two numbers from the user, prints them, swaps them using
tuple unpacking, and prints the swapped values. Non-numeric input is handled
gracefully.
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


def main():
    """Run the swap two numbers program."""
    print("Swap Two Numbers")

    first = read_number("Enter the first number: ")
    if first is None:
        print("Input ended. Goodbye!")
        return

    second = read_number("Enter the second number: ")
    if second is None:
        print("Input ended. Goodbye!")
        return

    print(f"Before swapping: first = {first}, second = {second}")

    # Pythonic swap using tuple unpacking.
    first, second = second, first

    print(f"After swapping:  first = {first}, second = {second}")


if __name__ == "__main__":
    main()
