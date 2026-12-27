"""Timing decorator.

A decorator that measures how long a function takes to run and prints the
elapsed time. Uses functools.wraps to preserve the original function's
metadata.
"""

import time
import functools


def timing(func):
    """Decorator that prints how long `func` takes to execute.

    Preserves the wrapped function's name, docstring, and signature via
    functools.wraps.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        elapsed = end - start
        print(f"[timing] {func.__name__} took {elapsed:.6f} seconds")
        return result
    return wrapper


@timing
def slow_function(n):
    """Sum integers from 0 to n-1 (intentionally slow)."""
    total = 0
    for i in range(n):
        total += i
    return total


@timing
def fast_function():
    """Return a constant quickly."""
    return 42


@timing
def function_with_args(a, b, c=0):
    """Multiply a and b, add c."""
    return a * b + c


def main():
    """Run the timing decorator demo."""
    print("Timing Decorator")
    print("Calling slow_function(1000000)...")
    result = slow_function(1000000)
    print(f"Result: {result}")

    print("\nCalling fast_function()...")
    result = fast_function()
    print(f"Result: {result}")

    print("\nCalling function_with_args(3, 4, c=5)...")
    result = function_with_args(3, 4, c=5)
    print(f"Result: {result}")

    # Demonstrate that functools.wraps preserves metadata
    print(f"\nslow_function.__name__: {slow_function.__name__!r}")
    print(f"slow_function.__doc__: {slow_function.__doc__!r}")


if __name__ == "__main__":
    main()