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
