"""Common elements in two lists.

Finds the elements that appear in both of two lists entered by the user.

The program reads two lists of numbers (comma-separated), finds the values
that appear in both lists without duplicates, preserves the order from the
first list, and prints the result.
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


def common_elements(list1, list2):
    """Return a list of elements present in both lists, without duplicates,
    preserving the order from list1."""
    set2 = set(list2)
    result = []
    seen = set()
    for element in list1:
        if element in set2 and element not in seen:
            result.append(element)
            seen.add(element)
    return result


def main():
    """Run the common elements program."""
    print("Common Elements in Two Lists")

    list1 = read_list("Enter the first list of numbers (comma-separated): ")
    if list1 is None:
        print("Input ended. Goodbye!")
        return

    list2 = read_list("Enter the second list of numbers (comma-separated): ")
    if list2 is None:
        print("Input ended. Goodbye!")
        return

    result = common_elements(list1, list2)
    print(f"Common elements: {result}")


if __name__ == "__main__":
    main()
