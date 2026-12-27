# Quick Sort

## 1. The problem

Sorting is one of the most common tasks in programming. Given a list of
numbers, we want them in ascending order. Quick sort is a classic
divide-and-conquer algorithm: it picks a pivot element, partitions the list
into elements smaller than, equal to, and larger than the pivot, then
recursively sorts the smaller and larger parts.

## 2. What the program does

This program:

- Reads a line of space-separated integers from the user.
- Validates that every token is an integer (rejects letters and empty input).
- Sorts the numbers in ascending order using quick sort.
- Prints the original list and the sorted list.

## 3. The approach, step by step

1. Read a line of input and split it on whitespace.
2. Convert each token to an integer; if any token is not an integer, print an
   error message and ask again.
3. `quick_sort(items)` handles the divide-and-conquer:
   - Base case: if the list has 0 or 1 element, it is already sorted — return a
     copy.
   - Pick the middle element as the pivot.
   - Build three lists: elements less than the pivot, equal to the pivot, and
     greater than the pivot.
   - Recursively sort the less-than and greater-than lists, then concatenate
     them with the equal list in the middle.
4. Print the original list and the sorted list.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `quick_sort(items)` — recursive sort. Base case returns a copy for lists of
  length 0 or 1. Otherwise it picks the middle element as the pivot and
  partitions the input into three lists using list comprehensions:
  `less`, `equal`, and `greater`. It recursively sorts `less` and `greater`
  and concatenates the three lists.
- `_read_numbers(prompt)` — reads a line, splits it, converts every token to
  `int`, and retries on `ValueError` or empty input. Returns `None` on EOF.
- `main()` — prints the header, reads and validates input, sorts, and prints
  both lists.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 06-algorithms/52-quick-sort/main.py
```

Sample run (user input shown in **bold**):

```
Quick Sort
Enter numbers separated by spaces: 5 3 8 1 9 2
Original list: [5, 3, 8, 1, 9, 2]
Sorted list:   [1, 2, 3, 5, 8, 9]
```

Real output captured from the terminal:

- `5 3 8 1 9 2` → `Sorted list: [1, 2, 3, 5, 8, 9]`
- `3 3 3 1 1 2 2` → `Sorted list: [1, 1, 2, 2, 3, 3, 3]` (duplicates handled)
- `-1 -5 -3 -1 -5` → `Sorted list: [-5, -5, -3, -1, -1]` (negatives handled)
- `7` → `Sorted list: [7]` (single element)
- `xyz` → `Invalid input. Please enter integers separated by spaces.` (then asks again)
- empty line → `Input cannot be empty. Please enter space-separated numbers.` (then asks again)

## 7. Key concepts learned

- Divide-and-conquer: split the problem around a pivot, solve the subproblems,
  then combine.
- Recursion: `quick_sort` calls itself on the less-than and greater-than
  partitions until reaching the base case.
- Three-way partitioning: grouping into less-than, equal-to, and greater-than
  makes duplicates easy to handle.
- List comprehensions: concise way to build the three partition lists.
- Input validation with `try/except ValueError` and `EOFError` handling.

## 8. Complexity

- Time: O(n log n) average case, O(n²) worst case (when the pivot is
  consistently the smallest or largest element, e.g. already sorted input with
  a bad pivot choice).
- Space: O(n) for the new lists created at each recursion level (this version
  is not in-place).

## 9. Try it Yourself

Change the pivot choice from the middle element to the last element and
compare the number of recursive calls on an already sorted list. Also add an
option to sort a list of strings alphabetically instead of integers. Test both.
