# Remove Duplicates from a List

## 1. The problem

Given a list that may contain repeated values, we want a new list with each
value appearing only once, keeping the order in which values first appear.
For example, `[1, 2, 2, 3, 4, 4, 5]` becomes `[1, 2, 3, 4, 5]`. A beginner
needs a program that removes duplicates while preserving order.

## 2. What the program does

This program asks the user for a list of numbers (comma-separated),
validates the input, builds a new list containing each value only once (the
first time it appears), and prints both the original list and the
duplicate-free list.

## 3. The approach, step by step

1. Write `read_list(prompt)` which reads a comma-separated string, converts
   each part to an integer, and returns a list, validating the input.
2. Write `remove_duplicates(numbers)`:
   - Start with an empty result list and an empty `seen` set.
   - Loop over each number; if it is not in `seen`, append it to result and
     add it to `seen`.
   - Return the result list.
3. In `main()`, print a header, read the list, call `remove_duplicates()`,
   and print both lists.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Remove duplicates from a list.

Removes duplicate values from a list entered by the user while preserving
the order of first appearance.

The program reads a list of numbers (comma-separated), builds a new list
containing each value only once (the first time it appears), and prints the
result.
"""


def read_list(prompt):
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


def remove_duplicates(numbers):
    """Return a new list with duplicates removed, preserving first-seen order."""
    result = []
    seen = set()
    for number in numbers:
        if number not in seen:
            result.append(number)
            seen.add(number)
    return result


def main():
    """Run the remove duplicates program."""
    print("Remove Duplicates from a List")

    numbers = read_list("Enter numbers (comma-separated): ")
    if numbers is None:
        print("Input ended. Goodbye!")
        return

    result = remove_duplicates(numbers)
    print(f"Original list: {numbers}")
    print(f"Without duplicates: {result}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_list(prompt)` — splits the input on commas, strips each part,
  converts to `int`, and returns the list. On any invalid part it prints a
  message and asks again. Returns `None` if input ends.
- `remove_duplicates(numbers)` — loops over `numbers`, keeps a `seen` set,
  appends each number to `result` only if it has not been seen before, and
  adds it to `seen`. This preserves the order of first appearance.
- `main()` — prints the header, reads the list (checking for `None`),
  removes duplicates, and prints both lists.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/26-remove-duplicates-from-list/main.py
```

Sample run (user input shown in **bold**):

```
Remove Duplicates from a List
Enter numbers (comma-separated): 1,2,2,3,4,4,5
Original list: [1, 2, 2, 3, 4, 4, 5]
Without duplicates: [1, 2, 3, 4, 5]
```

Real output captured from the terminal:

- `1,2,2,3,4,4,5` → `Without duplicates: [1, 2, 3, 4, 5]`
- `1,1,1` → `Without duplicates: [1]`
- `5,4,3,2,1` → `Without duplicates: [5, 4, 3, 2, 1]` (no duplicates)
- Invalid part → `Invalid input: 'abc' is not a whole number.` then asks again
- Blank input → `Please enter some numbers separated by commas.`

## 7. Key concepts learned

- Sets for tracking which values have been seen (`number not in seen`).
- Building a result list while preserving order.
- Duplicates vs. sets: using a set for membership and a list for order.
- `try`/`except ValueError` for validating comma-separated input.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add an option that also removes duplicates using Python's built-in
`set()` and shows how the order changes (since sets are unordered). Compare
the ordered result from `remove_duplicates()` with `list(set(numbers))`
and discuss the difference. Test with several lists.
