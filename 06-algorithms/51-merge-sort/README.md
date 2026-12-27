# Merge Sort

## 1. The problem

Sorting is one of the most common tasks in programming. Given a list of
numbers, we want them in ascending order. Merge sort is a classic
divide-and-conquer algorithm: it keeps splitting the list in half until each
piece has one element (which is trivially sorted), then merges the sorted
pieces back together into one sorted list.

## 2. What the program does

This program:

- Reads a line of space-separated integers from the user.
- Validates that every token is an integer (rejects letters and empty input).
- Sorts the numbers in ascending order using merge sort.
- Prints the original list and the sorted list.

## 3. The approach, step by step

1. Read a line of input and split it on whitespace.
2. Convert each token to an integer; if any token is not an integer, print an
   error message and ask again.
3. `merge_sort(items)` handles the divide-and-conquer:
   - Base case: if the list has 0 or 1 element, it is already sorted — return a
     copy.
   - Split the list into two halves.
   - Recursively sort each half.
   - Merge the two sorted halves with `_merge()`.
4. `_merge(left, right)` walks through both sorted lists, always appending the
   smaller front element, then appends any leftovers from either list.
5. Print the original list and the sorted list.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `merge_sort(items)` — recursive sort. Base case returns a copy for lists of
  length 0 or 1. Otherwise it finds the midpoint, recursively sorts both
  halves, and merges them.
- `_merge(left, right)` — merges two already-sorted lists. Two index pointers
  walk through `left` and `right`; the smaller front element is appended each
  step. Any remaining items from either list are appended at the end.
- `_read_numbers(prompt)` — reads a line, splits it, converts every token to
  `int`, and retries on `ValueError` or empty input. Returns `None` on EOF.
- `main()` — prints the header, reads and validates input, sorts, and prints
  both lists.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 06-algorithms/51-merge-sort/main.py
```

Sample run (user input shown in **bold**):

```
Merge Sort
Enter numbers separated by spaces: 5 3 8 1 9 2
Original list: [5, 3, 8, 1, 9, 2]
Sorted list:   [1, 2, 3, 5, 8, 9]
```

Real output captured from the terminal:

- `5 3 8 1 9 2` → `Original list: [5, 3, 8, 1, 9, 2]` then `Sorted list: [1, 2, 3, 5, 8, 9]`
- `-3 -10 0 7 -1` → `Sorted list: [-10, -3, -1, 0, 7]`
- `42` → `Sorted list: [42]` (single element is already sorted)
- `abc` → `Invalid input. Please enter integers separated by spaces.` (then asks again)
- empty line → `Input cannot be empty. Please enter space-separated numbers.` (then asks again)

## 7. Key concepts learned

- Divide-and-conquer: split the problem into smaller subproblems, solve them,
  then combine the results.
- Recursion: `merge_sort` calls itself on smaller halves until reaching the
  base case.
- Two-pointer merge: walking through two sorted lists in linear time.
- List slicing (`items[:mid]`, `items[mid:]`) to create the two halves.
- Input validation with `try/except ValueError` and `EOFError` handling.

## 8. Complexity

- Time: O(n log n) in all cases (best, average, worst). Each level of
  recursion touches all n elements once during the merge, and there are
  log n levels.
- Space: O(n) for the temporary merged lists at each level of recursion.

## 9. Try it Yourself

Modify `merge_sort` to sort in descending order instead (change `<=` to `>=`
in `_merge`). Also add an option to sort a list of strings alphabetically
instead of integers. Test both with normal input.
