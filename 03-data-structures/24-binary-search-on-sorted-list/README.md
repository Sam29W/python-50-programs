# Binary Search on a Sorted List

## 1. The problem

Binary search is an efficient algorithm for finding an item in a sorted
list. It works by repeatedly dividing the search interval in half: compare
the middle element with the target, and if they are not equal, eliminate the
half in which the target cannot lie. A beginner needs a program that
implements binary search on a sorted list of numbers.

## 2. What the program does

This program asks the user for a sorted list of numbers (comma-separated)
and a target number, then uses binary search to find the target's index. It
prints the index where the target was found, or a not-found message if the
target is not in the list.

## 3. The approach, step by step

1. Write `read_sorted_list(prompt)` which reads a comma-separated string,
   converts each part to an integer, and returns a list, validating the
   input.
2. Write `read_integer(prompt)` which loops until the user enters a valid
   integer.
3. Write `binary_search(numbers, target)`:
   - Set `left = 0` and `right = len(numbers) - 1`.
   - While `left <= right`, compute `mid = (left + right) // 2`.
   - If `numbers[mid] == target`, return `mid`.
   - If `numbers[mid] < target`, search the right half: `left = mid + 1`.
   - Otherwise search the left half: `right = mid - 1`.
   - If the loop ends without finding the target, return `-1`.
4. In `main()`, print a header, read the list and target, call
   `binary_search()`, and print the result.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Binary search on a sorted list.

Finds the position of a target number in a sorted list using binary search.

The program reads a sorted list of numbers (comma-separated) and a target
number, then repeatedly divides the search interval in half until the target
is found or the interval is empty. It prints the index of the target or a
not-found message.
"""


def read_sorted_list(prompt):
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


def read_integer(prompt):
    """Prompt for an integer until a valid whole number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            return int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def binary_search(numbers, target):
    """Return the index of `target` in sorted `numbers`, or -1 if not found.

    Uses binary search: repeatedly compare the middle element with the target
    and narrow the search to the left or right half.
    """
    left = 0
    right = len(numbers) - 1
    while left <= right:
        mid = (left + right) // 2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main():
    """Run the binary search program."""
    print("Binary Search on a Sorted List")

    numbers = read_sorted_list("Enter a sorted list of numbers (comma-separated): ")
    if numbers is None:
        print("Input ended. Goodbye!")
        return

    target = read_integer("Enter the number to search for: ")
    if target is None:
        print("Input ended. Goodbye!")
        return

    index = binary_search(numbers, target)
    if index != -1:
        print(f"{target} found at index {index}.")
    else:
        print(f"{target} not found in the list.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_sorted_list(prompt)` — splits the input on commas, strips each part,
  converts to `int`, and returns the list. On any invalid part it prints a
  message and asks again. Returns `None` if input ends.
- `read_integer(prompt)` — loops until `int(line)` succeeds; on `ValueError`
  prints a message and asks again. Returns `None` if input ends.
- `binary_search(numbers, target)` — maintains a search window `[left,
  right]`. Each iteration checks the middle element; if it matches, returns
  the index; if the target is larger, narrows to the right half; if smaller,
  narrows to the left half. Returns `-1` when the window is empty.
- `main()` — prints the header, reads the list and target (each checked for
  `None`), searches, and prints the found index or a not-found message.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/24-binary-search-on-sorted-list/main.py
```

Sample runs (user input shown in **bold**):

```
Binary Search on a Sorted List
Enter a sorted list of numbers (comma-separated): 1,3,5,7,9
Enter the number to search for: 5
5 found at index 2.
```

```
Binary Search on a Sorted List
Enter a sorted list of numbers (comma-separated): 1,3,5,7,9
Enter the number to search for: 6
6 not found in the list.
```

Real output captured from the terminal:

- `1,3,5,7,9`, target `5` → `5 found at index 2.`
- `1,3,5,7,9`, target `6` → `6 not found in the list.`
- `10,20,30,40,50`, target `10` → `10 found at index 0.` (first element)
- `10,20,30,40,50`, target `50` → `50 found at index 4.` (last element)
- Invalid part → `Invalid input: 'abc' is not a whole number.` then asks again

## 7. Key concepts learned

- Binary search algorithm with left/right pointers.
- Integer division `//` to find the middle index.
- Halving the search space each iteration (O(log n) efficiency).
- Returning a sentinel value (`-1`) to mean "not found".
- `try`/`except ValueError` for validating input.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Count how many comparisons the algorithm makes and print that number. Add a
`comparisons` counter, increment it each time you compare `numbers[mid]`
with the target, and print it along with the result. Test with lists of
different sizes to see how the comparison count grows.
