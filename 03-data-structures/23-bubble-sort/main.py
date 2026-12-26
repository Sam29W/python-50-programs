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
