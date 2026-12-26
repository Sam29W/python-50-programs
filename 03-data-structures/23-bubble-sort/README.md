# Bubble Sort

## 1. The problem

Sorting a list of numbers into ascending order is a classic programming task.
Bubble sort is a simple sorting algorithm that repeatedly steps through the
list, compares adjacent elements, and swaps them if they are in the wrong
order. The pass through the list is repeated until no swaps are needed,
meaning the list is sorted. A beginner needs a program that implements this
algorithm.

## 2. What the program does

This program asks the user for a list of numbers (comma-separated), sorts
them in ascending order using bubble sort, and prints both the original and
sorted lists. It does not modify the original list — it returns a sorted
copy.

## 3. The approach, step by step

1. Write `read_list(prompt)` which reads a comma-separated string, converts
   each part to an integer, and returns a list, validating the input.
2. Write `bubble_sort(numbers)`:
   - Make a copy of the list so the original is unchanged.
   - Loop over the list; for each pass, compare adjacent elements and swap
     them if they are out of order.
   - Track whether any swap happened in a pass; if none did, the list is
     sorted and we can stop early.
   - Return the sorted copy.
3. In `main()`, print a header, read the list, call `bubble_sort()`, and
   print both lists.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Bubble sort.

Sorts a list of numbers in ascending order using the bubble sort algorithm.

The program reads a list of numbers (comma-separated), repeatedly steps
through the list comparing adjacent elements and swapping them if they are in
the wrong order, until the list is sorted. It prints the sorted list.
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


def bubble_sort(numbers):
    """Return a new list with the elements of `numbers` sorted ascending.

    Uses the bubble sort algorithm: repeatedly compare adjacent elements and
    swap them if they are out of order, until no swaps are needed.
    """
    sorted_list = list(numbers)
    n = len(sorted_list)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if sorted_list[j] > sorted_list[j + 1]:
                sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]
                swapped = True
        if not swapped:
            break
    return sorted_list


def main():
    """Run the bubble sort program."""
    print("Bubble Sort")

    numbers = read_list("Enter numbers to sort (comma-separated): ")
    if numbers is None:
        print("Input ended. Goodbye!")
        return

    sorted_numbers = bubble_sort(numbers)
    print(f"Original list: {numbers}")
    print(f"Sorted list:   {sorted_numbers}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_list(prompt)` — splits the input on commas, strips each part,
  converts to `int`, and returns the list. On any invalid part it prints a
  message and asks again. Returns `None` if input ends.
- `bubble_sort(numbers)` — copies the list with `list(numbers)`, then uses
  two nested loops. The outer loop runs up to `n` times; the inner loop
  compares adjacent elements `sorted_list[j]` and `sorted_list[j + 1]` and
  swaps them via tuple unpacking when out of order. The `swapped` flag
  breaks out early when a full pass makes no swaps (list already sorted).
- `main()` — prints the header, reads the list (checking for `None`),
  sorts a copy, and prints both the original and sorted lists.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/23-bubble-sort/main.py
```

Sample run (user input shown in **bold**):

```
Bubble Sort
Enter numbers to sort (comma-separated): 5,3,8,1,9,2
Original list: [5, 3, 8, 1, 9, 2]
Sorted list:   [1, 2, 3, 5, 8, 9]
```

Real output captured from the terminal:

- `5,3,8,1,9,2` → `Original list: [5, 3, 8, 1, 9, 2]` then
  `Sorted list:   [1, 2, 3, 5, 8, 9]`
- `1,2,3` → already sorted, `Sorted list:   [1, 2, 3]`
- Invalid part → `Invalid input: 'abc' is not a whole number.` then asks again
- Blank input → `Please enter some numbers separated by commas.`

## 7. Key concepts learned

- Nested loops for sorting algorithms.
- Swapping two values with tuple unpacking (`a, b = b, a`).
- The `swapped` flag optimization to stop early.
- Copying a list with `list(numbers)` to preserve the original.
- `try`/`except ValueError` for validating comma-separated input.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a counter that prints how many swaps the algorithm performed. Initialize
a `swap_count` variable before the loops, increment it each time a swap
happens, and print it at the end. Test with sorted, reverse-sorted, and
random lists.
