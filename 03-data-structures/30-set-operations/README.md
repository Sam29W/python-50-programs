# Set Operations

## 1. The problem

A set is a collection of unique items. Given two sets of numbers, we often
want to combine them (union), find what they share (intersection), or find
what is in one but not the other (difference). A beginner needs a program
that demonstrates these three set operations.

## 2. What the program does

This program asks the user for two sets of numbers (comma-separated),
converts them to sets (which removes duplicates automatically), and prints:

- Union: all elements from both sets.
- Intersection: elements common to both sets.
- Difference: elements in the first set but not the second.

## 3. The approach, step by step

1. Write `read_set(prompt)` which reads a comma-separated string, converts
   each part to an integer, and returns a set (duplicates removed
   automatically), validating the input.
2. In `main()`, print a header, read both sets, then:
   - `union = set1 | set2`
   - `intersection = set1 & set2`
   - `difference = set1 - set2`
   - Print each set and each result, sorted for readable output.
3. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Set operations.

Demonstrates union, intersection, and difference on two sets of numbers.

The program reads two lists of numbers (comma-separated), converts them to
sets, and prints the union (all elements), intersection (common elements),
and difference (elements in the first set but not the second).
"""


def read_set(prompt):
    """Read a comma-separated list of numbers and return a set of ints."""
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
            return set(numbers)


def main():
    """Run the set operations program."""
    print("Set Operations")

    set1 = read_set("Enter the first set of numbers (comma-separated): ")
    if set1 is None:
        print("Input ended. Goodbye!")
        return

    set2 = read_set("Enter the second set of numbers (comma-separated): ")
    if set2 is None:
        print("Input ended. Goodbye!")
        return

    union = set1 | set2
    intersection = set1 & set2
    difference = set1 - set2

    print(f"First set:  {sorted(set1)}")
    print(f"Second set: {sorted(set2)}")
    print(f"Union:           {sorted(union)}")
    print(f"Intersection:    {sorted(intersection)}")
    print(f"Difference (1-2): {sorted(difference)}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_set(prompt)` — splits the input on commas, strips each part,
  converts to `int`, and returns a `set` (duplicates are removed
  automatically). On any invalid part it prints a message and asks again.
  Returns `None` if input ends.
- `main()` — prints the header, reads both sets (each checked for `None`),
  computes:
  - `union = set1 | set2` — every element in either set.
  - `intersection = set1 & set2` — elements in both sets.
  - `difference = set1 - set2` — elements in set1 but not set2.
  - Prints each, wrapped in `sorted(...)` for readable, stable output.
- `sorted(set1)` — returns a sorted list of the set's elements (sets are
  unordered, so we sort for display).
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/30-set-operations/main.py
```

Sample run (user input shown in **bold**):

```
Set Operations
Enter the first set of numbers (comma-separated): 1,2,3,4
Enter the second set of numbers (comma-separated): 3,4,5,6
First set:  [1, 2, 3, 4]
Second set: [3, 4, 5, 6]
Union:           [1, 2, 3, 4, 5, 6]
Intersection:    [3, 4]
Difference (1-2): [1, 2]
```

Real output captured from the terminal:

- `1,2,3,4` and `3,4,5,6` → Union `[1, 2, 3, 4, 5, 6]`, Intersection `[3, 4]`,
  Difference `[1, 2]`
- `1,1,2` and `2,3` → first set becomes `{1, 2}` (duplicate removed)
- Invalid part → `Invalid input: 'abc' is not a whole number.` then asks again
- Blank input → `Please enter some numbers separated by commas.`

## 7. Key concepts learned

- Sets: unique items, unordered.
- Set operators: `|` (union), `&` (intersection), `-` (difference).
- Converting a list to a set to remove duplicates.
- `sorted()` to display set elements in a stable order.
- `try`/`except ValueError` for validating comma-separated input.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add the symmetric difference (elements in exactly one of the two sets) using
`set1 ^ set2`, and print it too. Test with overlapping and non-overlapping
sets.
