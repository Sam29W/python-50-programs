"""Merge sort.

Sorts a list of numbers in ascending order using the merge sort algorithm,
a divide-and-conquer method that recursively splits the list in half,
sorts each half, then merges the two sorted halves back together.
"""


def merge_sort(items):
    """Return a new list with all items sorted in ascending order.

    Uses recursion: split the list into two halves, sort each half, then
    merge the two sorted halves into one sorted result.
    """
    # Base case: a list with 0 or 1 element is already sorted.
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    return _merge(left, right)


def _merge(left, right):
    """Merge two sorted lists into one sorted list."""
    merged = []
    i = 0
    j = 0

    # Walk through both lists, always taking the smaller front element.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # One of the lists may still have leftover items; append them all.
    while i < len(left):
        merged.append(left[i])
        i += 1
    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged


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
    """Run the merge sort program."""
    print("Merge Sort")
    numbers = _read_numbers("Enter numbers separated by spaces: ")
    if numbers is None:
        print("Goodbye!")
        return

    print(f"Original list: {numbers}")
    sorted_numbers = merge_sort(numbers)
    print(f"Sorted list:   {sorted_numbers}")


if __name__ == "__main__":
    main()
