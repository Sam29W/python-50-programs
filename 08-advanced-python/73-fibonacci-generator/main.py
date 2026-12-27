"""Fibonacci generator.

Generates Fibonacci numbers lazily using a generator (yield). Supports
generating the first N numbers, numbers up to a maximum value, and checking
membership without building the whole sequence in memory.
"""


def fibonacci_count(n):
    """Yield the first `n` Fibonacci numbers (0, 1, 1, 2, 3, ...).

    Args:
        n: number of Fibonacci numbers to generate (non-negative).
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def fibonacci_upto(max_value):
    """Yield Fibonacci numbers less than or equal to `max_value`.

    Args:
        max_value: upper bound (inclusive) for generated numbers.
    """
    if max_value < 0:
        return  # No non-negative Fibonacci numbers <= negative max_value
    a, b = 0, 1
    while a <= max_value:
        yield a
        a, b = b, a + b


def fibonacci_contains(target, limit=100000):
    """Return True if `target` is a Fibonacci number.

    Generates Fibonacci numbers up to `target` (capped at `limit` to avoid
    infinite loops on negative targets).
    """
    if target < 0:
        return False
    for num in fibonacci_upto(target):
        if num == target:
            return True
        if num > limit:
            break
    return False


def main():
    """Run the Fibonacci generator demo."""
    print("Fibonacci Generator")

    # First N numbers
    print("\nFirst 10 Fibonacci numbers:")
    print(list(fibonacci_count(10)))

    # Numbers up to a max value
    print("\nFibonacci numbers <= 100:")
    print(list(fibonacci_upto(100)))

    # Membership check
    print("\nMembership checks:")
    for t in [0, 1, 2, 3, 4, 5, 8, 13, 21, 22, 34, 100]:
        if fibonacci_contains(t):
            print(f"    {t} is a Fibonacci number")
        else:
            print(f"    {t} is not a Fibonacci number")


if __name__ == "__main__":
    main()