# Retry Decorator

## 1. The problem

Some operations fail intermittently (network requests, file I/O, database
queries) due to transient issues. A retry decorator automatically re-runs a
function when it raises an exception, giving it multiple chances to succeed.
A decorator factory lets callers configure how many attempts, how long to
wait between tries, and which exception types trigger a retry.

## 2. What the program does

This program:

- Defines a `retry(max_attempts, delay, exceptions)` decorator factory.
- Retries the decorated function up to `max_attempts` total attempts when it
  raises one of the listed exception types.
- Waits `delay` seconds between attempts (configurable, default 0).
- Tracks the number of attempts via a `.attempts` attribute on the wrapper.
- Re-raises the last exception if all attempts are exhausted.
- Uses `functools.wraps` to preserve the original function's metadata.
- Includes example functions: `flaky_function` (fails twice then succeeds)
  and `always_fails` (always raises).

## 3. The approach, step by step

1. Import `time` and `functools`.
2. Define `retry(max_attempts=3, delay=0.0, exceptions=(Exception,))`:
   - Define `decorator(func)`:
     - Define `wrapper(*args, **kwargs)`:
       - Loop `attempt` from 1 to `max_attempts`:
         - Try `func(*args, **kwargs)`; on success set `wrapper.attempts`
           and return the result.
         - On catching an exception in `exceptions`, store it as
           `last_exception`; if not the last attempt, sleep `delay` and
           continue.
       - After the loop, set `wrapper.attempts = max_attempts` and
         `raise last_exception`.
     - Set `wrapper.attempts = 0` initially.
     - Return `wrapper`.
   - Apply `@functools.wraps(func)` to preserve metadata.
   - Return `decorator`.
3. Define example functions:
   - `flaky_function()` with `@retry(max_attempts=5)`: fails twice, then
     returns "success".
   - `always_fails()` with `@retry(max_attempts=3)`: always raises ValueError.
4. In `main()`, reset the call counter, call `flaky_function` (expects
   success on attempt 3), then call `always_fails` (expects failure after
   3 attempts), printing results and attempt counts.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import time` — provides `time.sleep(delay)` for pausing between retries.
- `import functools` — provides `functools.wraps` for preserving metadata.
- `retry(max_attempts, delay, exceptions)` — decorator factory:
  - `decorator(func)` — the actual decorator applied to the target function.
  - `@functools.wraps(func)` — copies `__name__`, `__doc__`, etc.
  - `wrapper(*args, **kwargs)` — loops up to `max_attempts`, calling `func`;
    on success sets `wrapper.attempts` and returns; on a listed exception,
    sleeps `delay` (if any) and retries; after the loop re-raises the last
    exception with `wrapper.attempts = max_attempts`.
  - `wrapper.attempts = 0` — initial attempt count attribute.
- `_call_counter` — module-level counter so `flaky_function` fails a fixed
  number of times then succeeds.
- `flaky_function()` — increments counter; raises `ConnectionError` on the
  first two calls, returns "success" on the third.
- `always_fails()` — always raises `ValueError`.
- `main()` — resets counter, calls `flaky_function` (prints result + attempts),
  calls `always_fails` (prints failure + attempts).
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/72-retry-decorator/main.py
```

Sample run:

```
Retry Decorator
Calling flaky_function() (fails twice, then succeeds)...
Result: 'success' (attempts: 3)

Calling always_fails() (always raises ValueError)...
Failed after 3 attempts: permanent failure
```

Real output captured from the terminal:

- `flaky_function()` → `Result: 'success' (attempts: 3)` — succeeded on the
  3rd attempt after 2 failures
- `always_fails()` → `Failed after 3 attempts: permanent failure` — exhausted
  all 3 attempts and re-raised

## 7. Key concepts learned

- Decorator factory: `retry(...)` returns a decorator, allowing configuration
  (max_attempts, delay, exceptions).
- `*args, **kwargs`: forwarding arbitrary arguments to the wrapped function.
- `functools.wraps`: preserves the original function's metadata.
- Exception handling: `except exceptions as exc` catches only the listed
  exception types (a tuple).
- Function attributes: `.attempts` lets callers inspect how many tries were
  needed.
- `time.sleep(delay)`: backoff between retry attempts.

## 8. Complexity

- Time: O(max_attempts × cost of `func`) — worst case runs `func`
  `max_attempts` times plus `delay * (max_attempts - 1)` sleep time.
- Space: O(1) additional space per call.

## 9. Try it Yourself

Add exponential backoff (delay doubles each attempt) instead of a fixed
delay. Also add an `on_retry` callback parameter that's invoked with the
exception and attempt number before each retry. Test both.