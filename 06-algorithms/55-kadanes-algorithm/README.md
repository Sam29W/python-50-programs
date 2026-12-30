# Kadane's Algorithm

## 1. The problem

Given a list of integers, find the contiguous subarray (a sequence of adjacent
elements) that has the largest sum. This is a classic dynamic programming
problem solvable in linear time using Kadane's algorithm.

## 2. What the program does

This program:

- Reads a line of space-separated integers from the user.
- Validates that every token is an integer (rejects letters and empty input).
- Computes the maximum sum of any contiguous subarray using Kadane's algorithm.
- Prints the maximum sum and the subarray itself.
- Handles all-negative arrays (the maximum sum is the largest (least negative)
  element).

## 3. The approach, step by step

1. Read a line of input and split it on whitespace.
2. Convert each token to an integer; if any token is not an integer, print an
   error message and ask again.
3. `kadanes_algorithm(items)` handles the computation:
   - Base case: if the list is empty, return 0 and an empty list.
   - Initialize `best_sum` to negative infinity, `current_sum` to 0, and track
     indices for the best subarray.
   - Iterate through the list:
     - If `current_sum` is <= 0, start a new subarray at the current element.
     - Otherwise, extend the current subarray by adding the current element.
     - If `current_sum` exceeds `best_sum`, update `best_sum` and the
       subarray indices.
   - Extract and return the best subarray.
4. Print the original list, maximum sum, and subarray.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Kadane's algorithm.

Finds the maximum sum of a contiguous subarray in O(n) time.
Reads a list of integers, prints the maximum sum and the subarray itself.
"""


def kadanes_algorithm(items):
    """Return the maximum sum of a contiguous subarray and the subarray itself.

    Uses Kadane's algorithm: track current sum and best sum while iterating.
    Also track the start and end indices of the best subarray.
    """
    if not items:
        return 0, []

    best_sum = float('-inf')
    current_sum = 0
    best_start = 0
    best_end = 0
    current_start = 0

    for i, x in enumerate(items):
        if current_sum <= 0:
            # Start a new subarray at the current element
            current_sum = x
            current_start = i
        else:
            # Extend the current subarray
            current_sum += x

        if current_sum > best_sum:
            best_sum = current_sum
            best_start = current_start
            best_end = i

    # Extract the subarray
    best_subarray = items[best_start:best_end + 1]
    return best_sum, best_subarray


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
    """Run the Kadane's algorithm program."""
    print("Kadane's Algorithm")
    numbers = _read_numbers("Enter numbers separated by spaces: ")
    if numbers is None:
        print("Goodbye!")
        return

    max_sum, subarray = kadanes_algorithm(numbers)
    print(f"Original list: {numbers}")
    print(f"Maximum sum: {max_sum}")
    print(f"Subarray: {subarray}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `kadanes_algorithm(items)` — handles the core logic. Base case returns 0 for
  empty list. Initializes `best_sum` to negative infinity and `current_sum` to
  0. Iterates through the list:
  - If `current_sum` is <= 0, start a new subarray at the current element.
  - Otherwise, extend the current subarray by adding the current element.
  - If `current_sum` exceeds `best_sum`, update `best_sum` and the
    subarray indices.
  - Extracts the best subarray using `best_start` and `best_end`.
- `_read_numbers(prompt)` — reads a line, splits it, converts every token to
  `int`, and retries on `ValueError` or empty input. Returns `None` on EOF.
- `main()` — prints the header, reads and validates input, computes the max
  sum and subarray, then prints them.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 06-algorithms/55-kadanes-algorithm/main.py
```

Sample run (user input shown in **bold**):

```
Kadane's Algorithm
Enter numbers separated by spaces: 5 3 8 1 9 2
Original list: [5, 3, 8, 1, 9, 2]
Maximum sum: 28
Subarray: [5, 3, 8, 1, 9, 2]
```

Real output captured from the terminal:

- `5 3 8 1 9 2` → `Maximum sum: 28`, `Subarray: [5, 3, 8, 1, 9, 2]`
- `3 3 3 1 1 2 2` → `Maximum sum: 15`, `Subarray: [3, 3, 3, 1, 1, 2, 2]`
- `-2 -1 -3 -4 -1 -5` → `Maximum sum: -1`, `Subarray: [-1]` (all-negative case)
- `7` → `Maximum sum: 7`, `Subarray: [7]` (single element)
- `xyz` → `Invalid input. Please enter integers separated by spaces.` (then asks again)
- empty line → `Input cannot be empty. Please enter space-separated numbers.` (then asks again)

## 7. Key concepts learned

- Linear-time algorithm: Kadane's algorithm finds the maximum subarray in O(n)
  time by tracking the current sum and best sum in one pass.
- Subarray tracking: using `current_start` and `best_start`/`best_end` to
  remember where the best subarray begins and ends.
- Handling all-negative arrays: the algorithm correctly identifies the largest
  (least negative) element as the maximum sum.
- List slicing: `items[best_start:best_end + 1]` to extract the subarray.

## 8. Complexity

- Time: O(n) — one pass through the list.
- Space: O(1) — only a few variables regardless of input size.

## 9. Try it Yourself

Modify the algorithm to also return the start and end indices of the subarray
(in addition to the subarray itself). Test with a mix of positive and negative
numbers, including a case where the maximum subarray is at the beginning or
end of the list.