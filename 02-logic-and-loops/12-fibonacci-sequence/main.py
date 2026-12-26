"""Fibonacci sequence generator.

Prints the first n terms of the Fibonacci sequence.

The Fibonacci sequence starts with 0 and 1, and each subsequent term is the
sum of the two preceding ones: 0, 1, 1, 2, 3, 5, 8, ... The program reads
how many terms the user wants, validates the input, and prints the sequence.
"""


def read_positive_integer(prompt):
    """Prompt for a positive integer until a valid one is entered."""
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
        if number <= 0:
            print("Number must be positive. Please try again.")
            continue
        return number


def fibonacci_sequence(terms):
    """Return a list containing the first `terms` Fibonacci numbers."""
    sequence = []
    a, b = 0, 1
    for _ in range(terms):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def main():
    """Run the Fibonacci sequence program."""
    print("Fibonacci Sequence Generator")

    terms = read_positive_integer("How many terms do you want? ")
    if terms is None:
        print("Input ended. Goodbye!")
        return

    sequence = fibonacci_sequence(terms)
    print("Fibonacci sequence:", ", ".join(str(num) for num in sequence))


if __name__ == "__main__":
    main()
