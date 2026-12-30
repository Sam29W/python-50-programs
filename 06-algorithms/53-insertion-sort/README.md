# Insertion Sort

## 1. The problem

Sorting is one of the most common tasks in programming. Given a list of
numbers, we want them in ascending order. Insertion sort is a simple
algorithm that builds the sorted list one element at a time by inserting each
new element into its correct position among the already-sorted prefix.

## 2. What the program does

This program:

- Reads a line of space-separated integers from the user.
- Validates that every token is an integer (rejects letters and empty input).
- Sorts the numbers in ascending order using insertion sort.
- Prints the original list and the sorted list.

## 3. The approach, step by step

1. Read a line of input and split it on whitespace.
2. Convert each token to an integer; if any token is not an integer, print an
   error message and ask again.
3. `insertion_sort(items)` handles the sorting:
   - Base case: the list is already sorted (we start with the first element).
   - Iterate through the list starting from index 1 (the second element).
   - For each element, shift larger elements in the sorted prefix rightward to
     make space, then insert the current element in its correct position.
4. Print the original list and the sorted list.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `insertion_sort(items)` — creates a copy of the input list, then iterates from
  index 1 to the end. For each element (key), it shifts larger elements in the
  sorted prefix rightward until it finds the correct insertion point, then
  places the key there. O(n²) time, O(1) extra space.
- `_read_numbers(prompt)` — reads a line, splits it, converts every token to
  `int`, and retries on `ValueError` or empty input. Returns `None` on EOF.
- `main()` — prints the header, reads and validates input, sorts, and prints
  both lists.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 06-algorithms/53-insertion-sort/main.py
```

Sample run (user input shown in **bold**):

```
Insertion Sort
Enter numbers separated by spaces: 5 3 8 1 9 2
Original list: [5, 3, 8, 1, 9, 2]
Sorted list:   [1, 2, 3, 5, 8, 9]
```

Real output captured from the terminal:

- `5 3 8 1 9 2` → `Sorted list: [1, 2, 3, 5, 8, 9]`
- `3 3 3 1 1 2 2` → `Sorted list: [1, 1, 2, 2, 3, 3, 3]` (duplicates handled)
- `-3 -10 0 7 -1` → `Sorted list: [-10, -3, -1, 0, 7]` (negatives handled)
- `7` → `Sorted list: [7]` (single element is already sorted)
- `xyz` → `Invalid input. Please enter integers separated by spaces.` (then asks again)
- empty line → `Input cannot be empty. Please enter space-separated numbers.` (then asks again)

## 7. Key concepts learned

- Incremental sorting: build the sorted list by inserting one element at a time.
- Shifting elements right to make space for the key.
- Working on a copy of the input list to avoid mutating the original.
- O(n²) time complexity in the worst case (reverse-sorted input), O(n) best
  case (already sorted).

## 8. Complexity

- Time: O(n²) in the worst case (reverse-sorted input), O(n) best case
  (already sorted), O(n²) average.
- Space: O(1) extra space (in-place on a copy of the input).

## 9. Try it Yourself

Modify the algorithm to sort in descending order (change `arr[j] > key` to
`arr[j] < key`). Also try sorting a list of strings alphabetically instead of
integers. Test both with normal input.