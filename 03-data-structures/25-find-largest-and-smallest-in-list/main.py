"""Find largest and smallest in a list.

Reads a list of numbers from the user and reports the largest and smallest
values, along with their positions.

The program uses Python's built-in min() and max() and list.index() to find
the values and their first positions.
"""


def read_list(prompt):
    """Read a comma-separated list of numbers and return a list of ints."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        if line.strip() == "":
            print("Please enter some numbers separated by commas.")
            continue
        parts = [part.strip() for part in line.split(",")]
        numbers = []
        valid = True
        for part in parts:
            if part == "":
                print("Invalid input. Please enter numbers separated by commas.")
                valid = False
                break
            try:
                numbers.append(int(part))
            except ValueError:
                print(f"Invalid input: '{part}' is not a whole number.")
                valid = False
                break
        if valid:
            return numbers


def main():
    """Run the find largest and smallest program."""
    print("Find Largest and Smallest in a List")

    numbers = read_list("Enter numbers (comma-separated): ")
    if numbers is None:
        print("Input ended. Goodbye!")
        return

    largest = max(numbers)
    smallest = min(numbers)
    largest_position = numbers.index(largest)
    smallest_position = numbers.index(smallest)

    print(f"List: {numbers}")
    print(f"Largest: {largest} at position {largest_position}")
    print(f"Smallest: {smallest} at position {smallest_position}")


if __name__ == "__main__":
    main()
