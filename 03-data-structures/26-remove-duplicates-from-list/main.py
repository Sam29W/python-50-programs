"""Remove duplicates from a list.

Removes duplicate values from a list entered by the user while preserving
the order of first appearance.

The program reads a list of numbers (comma-separated), builds a new list
containing each value only once (the first time it appears), and prints the
result.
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


def remove_duplicates(numbers):
    """Return a new list with duplicates removed, preserving first-seen order."""
    result = []
    seen = set()
    for number in numbers:
        if number not in seen:
            result.append(number)
            seen.add(number)
    return result


def main():
    """Run the remove duplicates program."""
    print("Remove Duplicates from a List")

    numbers = read_list("Enter numbers (comma-separated): ")
    if numbers is None:
        print("Input ended. Goodbye!")
        return

    result = remove_duplicates(numbers)
    print(f"Original list: {numbers}")
    print(f"Without duplicates: {result}")


if __name__ == "__main__":
    main()
