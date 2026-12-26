"""Merge two lists.

Merges two lists of numbers entered by the user into a single list.

The program reads two lists of numbers (comma-separated), combines them into
one list (all elements of the first followed by all elements of the second),
and prints the result.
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


def merge_lists(list1, list2):
    """Return a new list containing all elements of list1 followed by list2."""
    return list1 + list2


def main():
    """Run the merge two lists program."""
    print("Merge Two Lists")

    list1 = read_list("Enter the first list of numbers (comma-separated): ")
    if list1 is None:
        print("Input ended. Goodbye!")
        return

    list2 = read_list("Enter the second list of numbers (comma-separated): ")
    if list2 is None:
        print("Input ended. Goodbye!")
        return

    merged = merge_lists(list1, list2)
    print(f"First list:  {list1}")
    print(f"Second list: {list2}")
    print(f"Merged list: {merged}")


if __name__ == "__main__":
    main()
