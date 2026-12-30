# Timing Decorator

## 1. The problem

A decorator is a function that wraps another function to extend its behavior
without modifying its source code. A timing decorator measures how long a
function takes to execute, which is useful for profiling and performance
analysis. A key challenge is preserving the original function's metadata
(__name__, __doc__) — without `functools.wraps`, the wrapper hides the
original function's identity.

## 2. What the program does

This program:

- Defines a `timing` decorator that measures a function's execution time
  using `time.perf_counter()` and prints the elapsed seconds.
- Uses `functools.wraps` to preserve the wrapped function's `__name__`,
  `__doc__`, and other metadata.
- Supports functions with any combination of positional and keyword
  arguments via `*args, **kwargs`.
- Returns the original function's result unchanged (the decorator is
  transparent).
- Includes example decorated functions (slow, fast, with arguments) and
  demonstrates metadata preservation.

## 3. The approach, step by step

1. Import `time` and `functools`.
2. Define `timing(func)`:
   - Define `wrapper(*args, **kwargs)`:
     - Record `start = time.perf_counter()`.
     - Call `result = func(*args, **kwargs)`.
     - Record `end = time.perf_counter()`.
     - Compute `elapsed = end - start`.
     - Print `[timing] <name> took <elapsed> seconds`.
     - Return `result`.
   - Apply `@functools.wraps(func)` to `wrapper` to preserve metadata.
   - Return `wrapper`.
3. Define example functions decorated with `@timing`:
   - `slow_function(n)`: sums integers 0 to n-1 in a loop.
   - `fast_function()`: returns 42 immediately.
   - `function_with_args(a, b, c=0)`: computes `a * b + c`.
4. In `main()`, call each example function and print its result.
5. Print `slow_function.__name__` and `slow_function.__doc__` to prove
   `functools.wraps` preserved them.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import time` — provides `time.perf_counter()` for high-resolution timing.
- `import functools` — provides `functools.wraps` for preserving metadata.
- `timing(func)` — the decorator factory:
  - `@functools.wraps(func)` copies `__name__`, `__doc__`, `__module__`, etc.
    from `func` to `wrapper`.
  - `wrapper(*args, **kwargs)` accepts any arguments, forwards them to `func`,
    measures elapsed time with `time.perf_counter()`, prints it, and returns
    `func`'s result unchanged.
- `slow_function(n)` — example decorated function that sums `range(n)`.
- `fast_function()` — example decorated function that returns instantly.
- `function_with_args(a, b, c=0)` — example decorated function with args.
- `main()` — calls each function, prints results, and demonstrates metadata
  preservation via `__name__` and `__doc__`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/71-timing-decorator/main.py
```

Sample run:

```
Timing Decorator
Calling slow_function(1000000)...
[timing] slow_function took 0.056996 seconds
Result: 499999500000

Calling fast_function()...
[timing] fast_function took 0.000002 seconds
Result: 42

Calling function_with_args(3, 4, c=5)...
[timing] function_with_args took 0.000002 seconds
Result: 17

slow_function.__name__: 'slow_function'
slow_function.__doc__: 'Sum integers from 0 to n-1 (intentionally slow).'
```

Real output captured from the terminal:

- `slow_function(1000000)` → timing line then `Result: 499999500000`
- `fast_function()` → timing line then `Result: 42`
- `function_with_args(3, 4, c=5)` → timing line then `Result: 17`
- `__name__` → `'slow_function'` (preserved by functools.wraps)
- `__doc__` → `'Sum integers from 0 to n-1 (intentionally slow).'`

Without `functools.wraps`, `__name__` would be `'wrapper'` and `__doc__`
would be `None`.

## 7. Key concepts learned

- Decorators: functions that take a function and return a (usually wrapped)
  function.
- `*args, **kwargs`: forwarding arbitrary positional and keyword arguments.
- `functools.wraps`: preserves the original function's metadata so the
  decorated function still looks like the original.
- `time.perf_counter()`: high-resolution timer for measuring durations.
- Decorator transparency: the wrapper returns the original result so the
  decorated function behaves identically (plus timing output).

## 8. Complexity

- Time: the decorator adds O(1) overhead (two `perf_counter` calls and a
  print) on top of the wrapped function's own cost.
- Space: O(1) additional space per call.

## 9. Try it Yourself

Add an `@repeat(n)` decorator that calls the function `n` times and prints
the average time. Also make `@timing` optionally log to a file instead of
stdout via an argument (`@timing(log_file="times.txt")`). Test both.