"""Set operations.

Demonstrates union, intersection, and difference on two sets of numbers.

The program reads two lists of numbers (comma-separated), converts them to
sets, and prints the union (all elements), intersection (common elements),
and difference (elements in the first set but not the second).
"""


def read_set(prompt):
    """Read a comma-separated list of numbers and return a set of ints."""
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
            return set(numbers)


def main():
    """Run the set operations program."""
    print("Set Operations")

    set1 = read_set("Enter the first set of numbers (comma-separated): ")
    if set1 is None:
        print("Input ended. Goodbye!")
        return

    set2 = read_set("Enter the second set of numbers (comma-separated): ")
    if set2 is None:
        print("Input ended. Goodbye!")
        return

    union = set1 | set2
    intersection = set1 & set2
    difference = set1 - set2

    print(f"First set:  {sorted(set1)}")
    print(f"Second set: {sorted(set2)}")
    print(f"Union:           {sorted(union)}")
    print(f"Intersection:    {sorted(intersection)}")
    print(f"Difference (1-2): {sorted(difference)}")


if __name__ == "__main__":
    main()
