# Find Largest and Smallest in a List

## 1. The problem

Given a list of numbers, we want to find the largest value, the smallest
value, and where they first appear. A beginner needs a program that reads a
list and reports these three facts.

## 2. What the program does

This program asks the user for a list of numbers (comma-separated), validates
the input, then uses Python's built-in `max()` and `min()` to find the
largest and smallest values, and `list.index()` to find their first
positions. It prints all three results.

## 3. The approach, step by step

1. Write `read_list(prompt)` which reads a comma-separated string, converts
   each part to an integer, and returns a list, validating the input.
2. In `main()`, print a header, read the list, then:
   - `largest = max(numbers)`
   - `smallest = min(numbers)`
   - `largest_position = numbers.index(largest)`
   - `smallest_position = numbers.index(smallest)`
   - Print the list, largest value and position, and smallest value and
     position.
3. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Find largest and smallest in a list.

Reads a list of numbers from the user and reports the largest and smallest
values, along with their positions.

The program uses Python's built-in min() and max() and list.index() to find
the values and their first positions.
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


def main():
    """Run the find largest and smallest program."""
    print("Find Largest and Smallest in a List")

    numbers = read_list("Enter numbers (comma-separated): ")
    if numbers is None:
        print("Input ended. Goodbye!")
        return

    largest = max(numbers)
    smallest = min(numbers)
    largest_position = numbers.index(largest)
    smallest_position = numbers.index(smallest)

    print(f"List: {numbers}")
    print(f"Largest: {largest} at position {largest_position}")
    print(f"Smallest: {smallest} at position {smallest_position}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_list(prompt)` — splits the input on commas, strips each part,
  converts to `int`, and returns the list. On any invalid part it prints a
  message and asks again. Returns `None` if input ends.
- `main()` — prints the header, reads the list (checking for `None`),
  computes `max` and `min`, finds their first positions with `.index()`,
  and prints all results.
- `numbers.index(largest)` — returns the index of the first occurrence of
  the largest value (useful when there are duplicates).
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/25-find-largest-and-smallest-in-list/main.py
```

Sample run (user input shown in **bold**):

```
Find Largest and Smallest in a List
Enter numbers (comma-separated): 10,3,8,1,9,2
List: [10, 3, 8, 1, 9, 2]
Largest: 10 at position 0
Smallest: 1 at position 3
```

Real output captured from the terminal:

- `10,3,8,1,9,2` → `Largest: 10 at position 0`, `Smallest: 1 at position 3`
- `5,5,5` → `Largest: 5 at position 0`, `Smallest: 5 at position 0` (all equal)
- `-5,0,5` → `Largest: 5 at position 2`, `Smallest: -5 at position 0`
- Invalid part → `Invalid input: 'abc' is not a whole number.` then asks again
- Blank input → `Please enter some numbers separated by commas.`

## 7. Key concepts learned

- Built-in `max()` and `min()` functions.
- `list.index(value)` to find the first position of a value.
- Reading and validating comma-separated input.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Extend the program to report all positions where the largest and smallest
values occur (not just the first). Loop through the list with `enumerate()`
and collect indices where the value equals `largest` or `smallest`. Test
with lists that have duplicates.
