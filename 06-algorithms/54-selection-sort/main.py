"""Selection sort.

Sorts a list of numbers in ascending order using the selection sort algorithm.
It repeatedly finds the minimum element from the unsorted part and swaps it
into its correct position at the beginning of the unsorted part.
"""


def selection_sort(items):
    """Return a new list with all items sorted in ascending order.

    Creates a copy of the input list, then iterates through it.
    For each position i (starting at 0), find the minimum element in the
    unsorted part (i to end) and swap it with the element at position i.
    """
    arr = list(items)  # Work on a copy
    n = len(arr)
    for i in range(n):
        # Assume the minimum is at position i
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # Swap the found minimum element with the element at position i
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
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
    """Run the selection sort program."""
    print("Selection Sort")
    numbers = _read_numbers("Enter numbers separated by spaces: ")
    if numbers is None:
        print("Goodbye!")
        return

    print(f"Original list: {numbers}")
    sorted_numbers = selection_sort(numbers)
    print(f"Sorted list:   {sorted_numbers}")


if __name__ == "__main__":
    main()