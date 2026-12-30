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