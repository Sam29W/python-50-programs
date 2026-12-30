# Asyncio Concurrent Tasks

## 1. The problem

Asyncio is Python's library for writing concurrent code using `async`/`await`.
It's ideal for I/O-bound work (network requests, file I/O, database queries)
where the program spends time waiting. Running several such operations
concurrently (instead of sequentially) can dramatically reduce total time —
the overall time is roughly the longest single operation, not the sum.

## 2. What the program does

This program:

- Defines `fetch_data(delay, value)`, an async function that simulates an
  I/O operation with `asyncio.sleep(delay)` and returns `value`.
- Defines `run_concurrent_gather()`: launches three tasks concurrently with
  `asyncio.gather` and prints results plus elapsed time.
- Defines `run_concurrent_as_completed()`: launches three tasks with
  `asyncio.create_task` and processes results as each finishes using
  `asyncio.as_completed`.
- Defines `run_sequential()`: awaits the same three operations one after
  another for comparison.
- Demonstrates that concurrent runs take ~1.0s (longest delay) while
  sequential takes ~2.3s (sum of delays).
- Uses `asyncio.run(main_async())` as the entry point.

## 3. The approach, step by step

1. `fetch_data(delay, value)`: `await asyncio.sleep(delay)`, then `return value`.
2. `run_concurrent_gather()`:
   - Record start time.
   - `await asyncio.gather(fetch_data(1.0,"A"), fetch_data(0.5,"B"),
     fetch_data(0.8,"C"))` — all three start together and run concurrently.
   - Print results and elapsed time.
3. `run_concurrent_as_completed()`:
   - Record start time.
   - Create tasks with `asyncio.create_task(...)`.
   - `for completed in asyncio.as_completed(tasks): await completed` — process
     results as each finishes (B first at 0.5s, then C at 0.8s, then A at 1.0s).
   - Print completion order and elapsed time.
4. `run_sequential()`:
   - Record start time.
   - `await` each `fetch_data` one after another.
   - Print results and elapsed time (~2.3s).
5. `main_async()`: runs all three scenarios and prints comparisons.
6. `main()`: calls `asyncio.run(main_async())`.
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Asyncio concurrent tasks.

Runs multiple asyncio tasks concurrently using asyncio.gather and
asyncio.as_completed. Simulates I/O-bound work with asyncio.sleep and
reports results as they finish.
"""

import asyncio
import time


async def fetch_data(delay, value):
    """Simulate an asynchronous I/O operation that takes `delay` seconds.

    Returns `value` after sleeping `delay` seconds.
    """
    await asyncio.sleep(delay)
    return value


async def run_concurrent_gather():
    """Run three tasks concurrently with asyncio.gather and print results."""
    print("  Running with asyncio.gather (all start together)...")
    start = time.perf_counter()

    # All three tasks are created and run concurrently
    results = await asyncio.gather(
        fetch_data(1.0, "A"),
        fetch_data(0.5, "B"),
        fetch_data(0.8, "C"),
    )

    elapsed = time.perf_counter() - start
    print(f"  Results: {results}")
    print(f"  Elapsed: {elapsed:.2f} seconds (expected ~1.0, the longest delay)")


async def run_concurrent_as_completed():
    """Run tasks with asyncio.as_completed and process results as they finish."""
    print("  Running with asyncio.as_completed (process as they finish)...")
    start = time.perf_counter()

    tasks = [
        asyncio.create_task(fetch_data(1.0, "A")),
        asyncio.create_task(fetch_data(0.5, "B")),
        asyncio.create_task(fetch_data(0.8, "C")),
    ]

    # Process results as each task completes (not in creation order)
    for completed in asyncio.as_completed(tasks):
        value = await completed
        print(f"  Completed: {value}")

    elapsed = time.perf_counter() - start
    print(f"  Elapsed: {elapsed:.2f} seconds (expected ~1.0, the longest delay)")


async def run_sequential():
    """Run the same three operations sequentially for comparison."""
    print("  Running sequentially (one after another)...")
    start = time.perf_counter()

    result_a = await fetch_data(1.0, "A")
    result_b = await fetch_data(0.5, "B")
    result_c = await fetch_data(0.8, "C")

    elapsed = time.perf_counter() - start
    print(f"  Results: {result_a}, {result_b}, {result_c}")
    print(f"  Elapsed: {elapsed:.2f} seconds (expected ~2.3, sum of delays)")


async def main_async():
    """Run concurrent and sequential comparisons."""
    print("Asyncio Concurrent Tasks")
    print("\n--- Concurrent (gather) ---")
    await run_concurrent_gather()
    print("\n--- Concurrent (as_completed) ---")
    await run_concurrent_as_completed()
    print("\n--- Sequential ---")
    await run_sequential()


def main():
    """Run the asyncio concurrent tasks demo."""
    asyncio.run(main_async())


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import asyncio` — Python's async I/O library.
- `import time` — for `time.perf_counter()` to measure elapsed time.
- `async def fetch_data(delay, value)` — an async function that `await`s
  `asyncio.sleep(delay)` (non-blocking sleep) then returns `value`.
- `run_concurrent_gather()` — uses `asyncio.gather()` to run three coroutines
  concurrently; returns results in the order the coroutines were passed,
  not completion order.
- `run_concurrent_as_completed()` — creates `Task` objects with
  `asyncio.create_task()`, then iterates `asyncio.as_completed(tasks)` which
  yields each task as it completes, so results are processed in completion
  order (B → C → A here).
- `run_sequential()` — `await`s each `fetch_data` one after another, so total
  time is the sum (~2.3s).
- `main_async()` — orchestrates the three demos.
- `main()` — `asyncio.run(main_async())` starts the event loop and runs the
  top-level coroutine.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/77-asyncio-concurrent-tasks/main.py
```

Sample run:

```
Asyncio Concurrent Tasks

--- Concurrent (gather) ---
  Running with asyncio.gather (all start together)...
  Results: ['A', 'B', 'C']
  Elapsed: 1.01 seconds (expected ~1.0, the longest delay)

--- Concurrent (as_completed) ---
  Running with asyncio.as_completed (process as they finish)...
  Completed: B
  Completed: C
  Completed: A
  Elapsed: 1.01 seconds (expected ~1.0, the longest delay)

--- Sequential ---
  Running sequentially (one after another)...
  Results: A, B, C
  Elapsed: 2.33 seconds (expected ~2.3, sum of delays)
```

Real output captured from the terminal:

- Concurrent gather → `Elapsed: 1.01 seconds` (max delay, not sum)
- Concurrent as_completed → `Completed: B, C, A` (completion order), `1.01 seconds`
- Sequential → `Elapsed: 2.33 seconds` (1.0 + 0.5 + 0.8)

## 7. Key concepts learned

- `async def` / `await`: define and suspend coroutines without blocking the
  event loop.
- `asyncio.sleep(delay)`: non-blocking sleep (unlike `time.sleep` which blocks
  the whole thread).
- `asyncio.gather(*coroutines)`: run several coroutines concurrently, return
  results in input order.
- `asyncio.create_task(coroutine)`: schedule a coroutine as a Task.
- `asyncio.as_completed(tasks)`: iterate tasks as they complete (useful for
  processing early results without waiting for slow ones).
- `asyncio.run(coroutine)`: the standard entry point that creates and runs
  the event loop.
- Concurrency vs parallelism: here, concurrency means overlapping wait times;
  total time ≈ max individual time, not sum.

## 8. Complexity

- Time: concurrent ≈ O(max(delays)) rather than O(sum(delays)) sequentially.
- Space: O(n) for n concurrent tasks.

## 9. Try it Yourself

Add a task that occasionally raises an exception and use
`asyncio.gather(..., return_exceptions=True)` to collect both results and
errors. Also add a `asyncio.wait(..., return_when=FIRST_COMPLETED)` example.
Test both.