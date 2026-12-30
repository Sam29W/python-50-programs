"""Retry decorator.

A decorator that retries a function a configurable number of times when it
raises an exception. Useful for flaky operations (network requests, file I/O)
that may succeed on a later attempt. Supports an optional delay between
retries and tracks the number of attempts made.
"""

import time
import functools


def retry(max_attempts=3, delay=0.0, exceptions=(Exception,)):
    """Decorator factory that retries `func` up to `max_attempts` times.

    Args:
        max_attempts: total number of attempts (original + retries).
        delay: seconds to wait between attempts.
        exceptions: tuple of exception types to catch and retry on.

    The decorated function gains a `.attempts` attribute showing how many
    attempts the last call took.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, max_attempts + 1):
                try:
                    result = func(*args, **kwargs)
                    wrapper.attempts = attempt
                    return result
                except exceptions as exc:
                    last_exception = exc
                    if attempt < max_attempts:
                        if delay > 0:
                            time.sleep(delay)
                        continue
            # All attempts exhausted
            wrapper.attempts = max_attempts
            raise last_exception
        wrapper.attempts = 0
        return wrapper
    return decorator


# Example: a flaky function that fails a few times then succeeds
_call_counter = {"count": 0}


@retry(max_attempts=5, delay=0.0)
def flaky_function():
    """Fails twice, then succeeds."""
    _call_counter["count"] += 1
    if _call_counter["count"] < 3:
        raise ConnectionError("temporary failure")
    return "success"


@retry(max_attempts=3, delay=0.0)
def always_fails():
    """Always raises ValueError."""
    raise ValueError("permanent failure")


def main():
    """Run the retry decorator demo."""
    print("Retry Decorator")

    # Successful after retries
    _call_counter["count"] = 0
    print("Calling flaky_function() (fails twice, then succeeds)...")
    try:
        result = flaky_function()
        print(f"Result: {result!r} (attempts: {flaky_function.attempts})")
    except Exception as exc:
        print(f"Failed after {flaky_function.attempts} attempts: {exc}")

    # Always fails
    print("\nCalling always_fails() (always raises ValueError)...")
    try:
        result = always_fails()
        print(f"Result: {result!r}")
    except ValueError as exc:
        print(f"Failed after {always_fails.attempts} attempts: {exc}")


if __name__ == "__main__":
    main()