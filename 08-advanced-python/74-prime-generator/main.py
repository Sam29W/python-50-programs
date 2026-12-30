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