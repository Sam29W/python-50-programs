# Common Elements in Two Lists

## 1. The problem

Given two lists of numbers, we want to find the values that appear in both
lists. For example, given `[1, 2, 3, 4, 5]` and `[3, 4, 5, 6, 7]`, the
common elements are `3, 4, 5`. A beginner needs a program that reads two
lists and prints their shared elements without duplicates.

## 2. What the program does

This program asks the user for two lists of numbers (comma-separated),
validates each one, finds the values present in both lists without
duplicates, preserves the order from the first list, and prints the result.

## 3. The approach, step by step

1. Write `read_list(prompt)` which reads a comma-separated string, splits on
   commas, converts each part to an integer, and returns a list. It validates
   that every part is a whole number and that the input is not blank.
2. Write `common_elements(list1, list2)`:
   - Convert `list2` to a set for fast membership testing.
   - Loop over `list1`; if an element is in `list2` and not already added,
     append it to the result and mark it as seen.
   - Return the result list.
3. In `main()`, print a header, read both lists, call `common_elements()`,
   and print the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Common elements in two lists.

Finds the elements that appear in both of two lists entered by the user.

The program reads two lists of numbers (comma-separated), finds the values
that appear in both lists without duplicates, preserves the order from the
first list, and prints the result.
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


def common_elements(list1, list2):
    """Return a list of elements present in both lists, without duplicates,
    preserving the order from list1."""
    set2 = set(list2)
    result = []
    seen = set()
    for element in list1:
        if element in set2 and element not in seen:
            result.append(element)
            seen.add(element)
    return result


def main():
    """Run the common elements program."""
    print("Common Elements in Two Lists")

    list1 = read_list("Enter the first list of numbers (comma-separated): ")
    if list1 is None:
        print("Input ended. Goodbye!")
        return

    list2 = read_list("Enter the second list of numbers (comma-separated): ")
    if list2 is None:
        print("Input ended. Goodbye!")
        return

    result = common_elements(list1, list2)
    print(f"Common elements: {result}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_list(prompt)` — splits the input on commas, strips each part,
  converts each to `int`, and returns the list. On any invalid part it prints
  a message and asks again. Returns `None` if input ends.
- `common_elements(list1, list2)` — builds `set2 = set(list2)` for fast
  lookup, then loops over `list1`, appending each element that is in `set2`
  and not yet in `seen`, and adding it to `seen` to avoid duplicates.
- `main()` — prints the header, reads both lists (each checked for `None`),
  computes the common elements, and prints `Common elements: [result]`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/22-common-elements-in-two-lists/main.py
```

Sample run (user input shown in **bold**):

```
Common Elements in Two Lists
Enter the first list of numbers (comma-separated): 1,2,3,4,5
Enter the second list of numbers (comma-separated): 3,4,5,6,7
Common elements: [3, 4, 5]
```

Real output captured from the terminal:

- `1,2,3,4,5` and `3,4,5,6,7` → `Common elements: [3, 4, 5]`
- `1,2,3` and `4,5,6` → `Common elements: []` (none in common)
- `1,2,2,3` and `2,3,3` → `Common elements: [2, 3]` (no duplicates)
- Invalid part → `Invalid input: 'abc' is not a whole number.` then asks again
- Blank input → `Please enter some numbers separated by commas.`

## 7. Key concepts learned

- Sets for fast membership testing (`element in set2`).
- Lists and preserving order while removing duplicates.
- `try`/`except ValueError` for validating comma-separated input.
- Splitting strings with `.split(",")`.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add an option to also print the elements that are in the first list but not
the second (the difference), and the elements in the second but not the
first. Build these with set operations (`set1 - set2` and `set2 - set1`) and
test with several pairs of lists.
