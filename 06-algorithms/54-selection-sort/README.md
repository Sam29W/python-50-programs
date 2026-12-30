# Selection Sort

## 1. The problem

Sorting is one of the most common tasks in programming. Given a list of
numbers, we want them in ascending order. Selection sort is a simple
algorithm that repeatedly finds the minimum element from the unsorted part
and swaps it into its correct position at the beginning of the unsorted
part.

## 2. What the program does

This program:

- Reads a line of space-separated integers from the user.
- Validates that every token is an integer (rejects letters and empty input).
- Sorts the numbers in ascending order using selection sort.
- Prints the original list and the sorted list.

## 2. What the program does

This program:

- Reads a line of space-separated integers from the user.
- Validates that every token is an integer (rejects letters and empty input).
- Sorts the numbers in ascending order using selection sort.
- Prints the original list and the sorted list.

## 3. The approach, step by step

1. Read a line of input and split it on whitespace.
2. Convert each token to an integer; if any token is not an integer, print an
   error message and ask again.
3. `selection_sort(items)` handles the sorting:
   - Base case: the list is already sorted (we start with the first element).
   - Iterate through the list starting from index 0.
   - For each position i, find the minimum element in the unsorted part (i to
     end) and swap it with the element at position i.
4. Print the original list and the sorted list.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `selection_sort(items)` — creates a copy of the input list, then iterates
  through it starting at index 0. For each position i, it finds the minimum
  element in the unsorted part (i to end) and swaps it with the element at
  position i. O(n²) time, O(1) extra space.
- `_read_numbers(prompt)` — reads a line, splits it, converts every token to
  `int`, and retries on `ValueError` or empty input. Returns `None` on EOF.
- `main()` — prints the header, reads and validates input, sorts, and prints
  both lists.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 06-algorithms/54-selection-sort/main.py
```

Sample run (user input shown in **bold**):

```
Selection Sort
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

- Selection: find the minimum in the unsorted part and swap it into place.
- Two nested loops: outer loop for positions, inner loop for finding the minimum.
- Swapping elements to build the sorted list incrementally.
- O(n²) time complexity in all cases (best, average, worst).

## 8. Complexity

- Time: O(n²) in all cases (best, average, worst). The inner loop always
  scans the unsorted part, which is at least size n-i.
- Space: O(1) extra space (in-place on a copy of the input).

## 9. Try it Yourself

Modify the algorithm to sort in descending order (change the comparison
`arr[j] < arr[min_idx]` to `arr[j] > arr[min_idx]`). Also try implementing
it without making a copy of the input list (work directly on the original
list). Test both with normal input.