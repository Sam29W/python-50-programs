# Prime Generator

## 1. The problem

A prime number is a natural number greater than 1 that has no positive
divisors other than 1 and itself. Generating primes with a plain list-building
function wastes memory for large ranges. A generator using `yield` produces
primes lazily — one at a time — and trial division up to the square root is a
simple, correct primality test.

## 2. What the program does

This program:

- Defines `is_prime(n)`: returns True if `n` is prime using trial division
  up to sqrt(n).
- Defines `primes_count(n)`: yields the first `n` prime numbers lazily.
- Defines `primes_upto(max_value)`: yields primes up to a max value (inclusive).
- Skips even numbers after 2 for efficiency (only checks odd candidates).
- Validates inputs (rejects negative `n`, handles small `max_value`).
- Demonstrates all functions in `main()`.

## 3. The approach, step by step

1. `is_prime(n)`:
   - Return False if `n < 2`.
   - Return True if `n == 2`.
   - Return False if `n` is even (and not 2).
   - Trial divide by odd `i` from 3 while `i * i <= n`; return False on any
     divisor, True otherwise.
2. `primes_count(n)`:
   - Validate `n >= 0` (raise `ValueError` otherwise).
   - Iterate candidates starting at 2; yield each prime; stop after `n`
     primes; after 2, check only odd candidates.
3. `primes_upto(max_value)`:
   - Return immediately if `max_value < 2`.
   - Yield 2, then check odd candidates from 3 to `max_value`, yielding primes.
4. `main()`:
   - Print first 15 primes via `list(primes_count(15))`.
   - Print primes <= 50 via `list(primes_upto(50))`.
   - Print primality status for several numbers.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Prime generator.

Generates prime numbers lazily using a generator (yield). Supports generating
the first N primes, primes up to a maximum value, and primality testing via
trial division up to the square root.
"""


def is_prime(n):
    """Return True if `n` is a prime number, False otherwise.

    Uses trial division up to sqrt(n). O(sqrt(n)) time.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_count(n):
    """Yield the first `n` prime numbers.

    Args:
        n: number of primes to generate (non-negative).
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    count = 0
    candidate = 2
    while count < n:
        if is_prime(candidate):
            yield candidate
            count += 1
        candidate += 1 if candidate == 2 else 2  # after 2, check only odds


def primes_upto(max_value):
    """Yield prime numbers less than or equal to `max_value`.

    Args:
        max_value: upper bound (inclusive) for generated primes.
    """
    if max_value < 2:
        return
    yield 2
    candidate = 3
    while candidate <= max_value:
        if is_prime(candidate):
            yield candidate
        candidate += 2  # check only odd numbers


def main():
    """Run the prime generator demo."""
    print("Prime Generator")

    # First N primes
    print("\nFirst 15 prime numbers:")
    print(list(primes_count(15)))

    # Primes up to a max value
    print("\nPrime numbers <= 50:")
    print(list(primes_upto(50)))

    # Primality checks
    print("\nPrimality checks:")
    for t in [0, 1, 2, 3, 4, 5, 7, 9, 11, 15, 17, 97, 100, 101]:
        status = "prime" if is_prime(t) else "not prime"
        print(f"    {t} is {status}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `is_prime(n)` — handles `n < 2` (False), `n == 2` (True), even `n` (False),
  then trial-divides by odd `i` from 3 up to sqrt(n). Returns True if no
  divisor found. O(sqrt(n)).
- `primes_count(n)` — validates `n >= 0`, iterates candidates from 2 upward,
  yields each prime, increments count, stops after `n`. After candidate 2,
  increments by 2 to skip even numbers.
- `primes_upto(max_value)` — returns immediately for `max_value < 2`; yields
  2, then checks odd candidates up to `max_value`.
- `main()` — demonstrates count-based and max-value generation plus
  primality checks.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/74-prime-generator/main.py
```

Sample run:

```
Prime Generator

First 15 prime numbers:
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

Prime numbers <= 50:
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

Primality checks:
    0 is not prime
    1 is not prime
    2 is prime
    3 is prime
    4 is not prime
    5 is prime
    7 is prime
    9 is not prime
    11 is prime
    15 is not prime
    17 is prime
    97 is prime
    100 is not prime
    101 is prime
```

Real output captured from the terminal:

- `list(primes_count(15))` → `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]`
- `list(primes_upto(50))` → `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]`
- `is_prime(97)` → `True` / `is_prime(100)` → `False`
- Negative `n` → `ValueError: n must be non-negative`
- `max_value < 2` → empty list

## 7. Key concepts learned

- Generators (`yield`): produce primes lazily, one at a time.
- Trial division up to sqrt(n): sufficient to determine primality; any
  composite n has a factor <= sqrt(n).
- Skipping even numbers: after 2, no even number is prime, so checking only
  odd candidates halves the work.
- `is_prime` as a building block: reused by both generators.

## 8. Complexity

- Time: `is_prime(n)` is O(sqrt(n)); `primes_count(n)` is roughly O(n * sqrt(p_n))
  where p_n is the nth prime; `primes_upto(m)` is O(m * sqrt(m)) naively.
- Space: O(1) generator state; O(k) if results are collected into a list.

## 9. Try it Yourself

Add a generator that yields twin prime pairs (p, p+2 both prime). Also add a
`prime_factorization(n)` that returns the prime factors of `n`. Test both.