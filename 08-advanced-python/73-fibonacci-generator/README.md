# Fibonacci Generator

## 1. The problem

The Fibonacci sequence (0, 1, 1, 2, 3, 5, 8, ...) is a classic example where
each number is the sum of the two preceding ones. Generating it with a plain
function that builds and returns a full list wastes memory for long sequences.
A generator using `yield` produces values lazily — one at a time, only when
requested — which is memory-efficient and works for potentially infinite
sequences.

## 2. What the program does

This program:

- Defines `fibonacci_count(n)`: yields the first `n` Fibonacci numbers.
- Defines `fibonacci_upto(max_value)`: yields Fibonacci numbers up to a max
  value (inclusive).
- Defines `fibonacci_contains(target)`: checks whether a number is Fibonacci.
- Uses generators (`yield`) so values are produced lazily, not stored in a
  list.
- Validates inputs (rejects negative `n`, handles negative `max_value` and
  `target`).
- Demonstrates all three functions in `main()`.

## 3. The approach, step by step

1. `fibonacci_count(n)`:
   - Validate `n >= 0` (raise `ValueError` otherwise).
   - Initialize `a = 0, b = 1`.
   - Loop `n` times: `yield a`, then update `a, b = b, a + b`.
2. `fibonacci_upto(max_value)`:
   - If `max_value < 0`, return immediately (empty generator).
   - Initialize `a = 0, b = 1`.
   - While `a <= max_value`: `yield a`, then `a, b = b, a + b`.
3. `fibonacci_contains(target, limit=100000)`:
   - If `target < 0`, return False.
   - Iterate `fibonacci_upto(target)`; return True if any equals `target`;
     break if exceeding `limit` to avoid long runs.
4. `main()`:
   - Print first 10 Fibonacci numbers via `list(fibonacci_count(10))`.
   - Print Fibonacci numbers <= 100 via `list(fibonacci_upto(100))`.
   - Check membership for several numbers and print results.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `fibonacci_count(n)` — validates `n >= 0`, initializes `a = 0, b = 1`, then
  loops `n` times yielding `a` and updating `a, b = b, a + b`. Each `yield`
  suspends and resumes, so only the current pair `(a, b)` lives in memory.
- `fibonacci_upto(max_value)` — returns immediately for negative input;
  otherwise yields `a` while `a <= max_value`, updating the pair each step.
- `fibonacci_contains(target, limit)` — returns False for negative target;
  iterates `fibonacci_upto(target)`, returning True on a match, breaking if
  beyond `limit`.
- `main()` — demonstrates count-based generation, max-value generation, and
  membership checks.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/73-fibonacci-generator/main.py
```

Sample run:

```
Fibonacci Generator

First 10 Fibonacci numbers:
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

Fibonacci numbers <= 100:
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

Membership checks:
    0 is a Fibonacci number
    1 is a Fibonacci number
    2 is a Fibonacci number
    3 is a Fibonacci number
    4 is not a Fibonacci number
    5 is a Fibonacci number
    8 is a Fibonacci number
    13 is a Fibonacci number
    21 is a Fibonacci number
    22 is not a Fibonacci number
    34 is a Fibonacci number
    100 is not a Fibonacci number
```

Real output captured from the terminal:

- `list(fibonacci_count(10))` → `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]`
- `list(fibonacci_upto(100))` → `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]`
- `fibonacci_contains(4)` → `False` / `fibonacci_contains(5)` → `True`
- Negative `n` → `ValueError: n must be non-negative`
- Negative `max_value` → empty list

## 7. Key concepts learned

- Generators (`yield`): produce values lazily, one at a time, without
  building a full list in memory.
- Generator functions return a generator object; iterating it resumes
  execution after each `yield`.
- Tuple unpacking `a, b = b, a + b`: idiomatic Fibonacci state update.
- `for num in generator`: consuming a generator in a loop.
- Early return from a generator (bare `return`) ends iteration.

## 8. Complexity

- Time: O(n) for `fibonacci_count(n)`, O(k) for `fibonacci_upto(max_value)`
  where k is the count of Fibonacci numbers <= max_value, O(k) for contains.
- Space: O(1) for the generator state (only `a` and `b`), O(n) if you collect
  results into a list.

## 9. Try it Yourself

Add a generator that yields only even Fibonacci numbers. Also add a
`fibonacci_sum(n)` that sums the first n Fibonacci numbers without materializing
them. Test both.