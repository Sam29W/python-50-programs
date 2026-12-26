# Merge Two Lists

## 1. The problem

Given two lists of numbers, we want to combine them into a single list. For
example, merging `[1, 2, 3]` and `[4, 5, 6]` gives `[1, 2, 3, 4, 5, 6]`.
A beginner needs a program that reads two lists and prints their merge.

## 2. What the program does

This program asks the user for two lists of numbers (comma-separated),
validates each one, combines them into one list (all elements of the first
followed by all elements of the second), and prints all three lists.

## 3. The approach, step by step

1. Write `read_list(prompt)` which reads a comma-separated string, converts
   each part to an integer, and returns a list, validating the input.
2. Write `merge_lists(list1, list2)` which returns `list1 + list2` — a new
   list with all elements of `list1` followed by all elements of `list2`.
3. In `main()`, print a header, read both lists, call `merge_lists()`,
   and print all three lists.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Merge two lists.

Merges two lists of numbers entered by the user into a single list.

The program reads two lists of numbers (comma-separated), combines them into
one list (all elements of the first followed by all elements of the second),
and prints the result.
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


def merge_lists(list1, list2):
    """Return a new list containing all elements of list1 followed by list2."""
    return list1 + list2


def main():
    """Run the merge two lists program."""
    print("Merge Two Lists")

    list1 = read_list("Enter the first list of numbers (comma-separated): ")
    if list1 is None:
        print("Input ended. Goodbye!")
        return

    list2 = read_list("Enter the second list of numbers (comma-separated): ")
    if list2 is None:
        print("Input ended. Goodbye!")
        return

    merged = merge_lists(list1, list2)
    print(f"First list:  {list1}")
    print(f"Second list: {list2}")
    print(f"Merged list: {merged}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_list(prompt)` — splits the input on commas, strips each part,
  converts to `int`, and returns the list. On any invalid part it prints a
  message and asks again. Returns `None` if input ends.
- `merge_lists(list1, list2)` — returns `list1 + list2`, which concatenates
  the two lists into a new list without modifying either original.
- `main()` — prints the header, reads both lists (each checked for `None`),
  merges them, and prints all three lists.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/27-merge-two-lists/main.py
```

Sample run (user input shown in **bold**):

```
Merge Two Lists
Enter the first list of numbers (comma-separated): 1,2,3
Enter the second list of numbers (comma-separated): 4,5,6
First list:  [1, 2, 3]
Second list: [4, 5, 6]
Merged list: [1, 2, 3, 4, 5, 6]
```

Real output captured from the terminal:

- `1,2,3` and `4,5,6` → `Merged list: [1, 2, 3, 4, 5, 6]`
- `10,20` and `30` → `Merged list: [10, 20, 30]`
- Empty first list and `5,6` → `Merged list: [5, 6]`
- Invalid part → `Invalid input: 'abc' is not a whole number.` then asks again
- Blank input → `Please enter some numbers separated by commas.`

## 7. Key concepts learned

- List concatenation with `+` (creates a new list).
- Reading and validating comma-separated input.
- `try`/`except ValueError` for integer validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Extend the program to merge the lists and then sort the result. Use
`merged.sort()` or `sorted(merged)` and print the sorted merged list. Test
with unsorted inputs like `3,1,4` and `2,5`.
