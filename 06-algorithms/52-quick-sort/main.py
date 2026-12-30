"""Quick sort.

Sorts a list of numbers in ascending order using the quick sort algorithm,
a divide-and-conquer method that picks a pivot, partitions the list into
elements less than, equal to, and greater than the pivot, then recursively
sorts the less-than and greater-than parts.
"""


def quick_sort(items):
    """Return a new list with all items sorted in ascending order.

    Picks the middle element as the pivot, splits the list into three parts
    (less than pivot, equal to pivot, greater than pivot), recursively sorts
    the less-than and greater-than parts, then concatenates them.
    """
    # Base case: a list with 0 or 1 element is already sorted.
    if len(items) <= 1:
        return list(items)

    pivot = items[len(items) // 2]

    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]

    return quick_sort(less) + equal + quick_sort(greater)


def _read_numbers(prompt):
    """Read a line of space-separated numbers, validating each one."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            print("Input ended.")
            return None
        line = line.strip()
        if line == "":
            print("Input cannot be empty. Please enter space-separated numbers.")
            continue
        parts = line.split()
        try:
            numbers = [int(part) for part in parts]
        except ValueError:
            print("Invalid input. Please enter integers separated by spaces.")
            continue
        return numbers


def main():
    """Run the quick sort program."""
    print("Quick Sort")
    numbers = _read_numbers("Enter numbers separated by spaces: ")
    if numbers is None:
        print("Goodbye!")
        return

    print(f"Original list: {numbers}")
    sorted_numbers = quick_sort(numbers)
    print(f"Sorted list:   {sorted_numbers}")


if __name__ == "__main__":
    main()
