"""Insertion sort.

Sorts a list of numbers in ascending order using the insertion sort algorithm.
It builds the sorted list one element at a time by inserting each new element
into its correct position among the already-sorted prefix.
"""


def insertion_sort(items):
    """Return a new list with all items sorted in ascending order.

    Creates a copy of the input list, then iterates through it starting from
    index 1. For each element, it shifts larger elements in the sorted prefix
    rightward to make space and inserts the current element in its correct position.
    """
    arr = list(items)  # Work on a copy
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Move elements greater than key one position to the right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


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
    """Run the insertion sort program."""
    print("Insertion Sort")
    numbers = _read_numbers("Enter numbers separated by spaces: ")
    if numbers is None:
        print("Goodbye!")
        return

    print(f"Original list: {numbers}")
    sorted_numbers = insertion_sort(numbers)
    print(f"Sorted list:   {sorted_numbers}")


if __name__ == "__main__":
    main()