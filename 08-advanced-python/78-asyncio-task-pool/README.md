# Asyncio Task Pool

## 1. The problem

When running many asyncio tasks concurrently, you sometimes need to limit how
many run at once — for example, to avoid overwhelming a server with too many
simultaneous HTTP requests, or to avoid exhausting a connection pool. An
`asyncio.Semaphore` acts as a counter that limits how many coroutines can
enter a critical section at the same time.

## 2. What the program does

This program:

- Defines `worker(task_id, duration, semaphore)`, an async task that
  optionally acquires a semaphore slot before "working" (sleeping).
- Defines `run_unlimited(tasks)`: runs all tasks concurrently with no limit.
- Defines `run_limited(tasks, max_concurrent)`: runs all tasks with at most
  `max_concurrent` running at once using a semaphore.
- Defines a small `Task` class to hold an id and duration.
- Demonstrates 8 tasks of 0.4s each: unlimited (0.41s), limited to 2 (1.65s
  ≈ 4 batches), limited to 4 (0.80s ≈ 2 batches).
- Uses `asyncio.run(main_async())` as the entry point.

## 3. The approach, step by step

1. `worker(task_id, duration, semaphore)`:
   - If semaphore is None, just `await asyncio.sleep(duration)` and return.
   - Otherwise `async with semaphore:` to acquire a slot, sleep, release.
2. `run_unlimited(tasks)`:
   - `await asyncio.gather(*(worker(...) for t in tasks))` — all run at once.
   - Print elapsed time.
3. `run_limited(tasks, max_concurrent)`:
   - `semaphore = asyncio.Semaphore(max_concurrent)`.
   - `await asyncio.gather(*(worker(..., semaphore) for t in tasks))`.
   - Print elapsed time.
4. `main_async()`:
   - Create 8 tasks of 0.4s each.
   - Run unlimited, limited to 2, limited to 4.
5. `main()`: `asyncio.run(main_async())`.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Asyncio task pool with concurrency limiting.

Runs many asyncio tasks while limiting how many can run at once using
an asyncio.Semaphore. Useful when you have many I/O-bound operations
but want to avoid overwhelming a server or resource (e.g. limiting
concurrent HTTP requests).
"""

import asyncio
import time


async def worker(task_id, duration, semaphore):
    """Simulate an I/O-bound task that acquires a semaphore slot.

    Args:
        task_id: identifier for the task.
        duration: how long the task "works" (seconds).
        semaphore: asyncio.Semaphore limiting concurrency, or None for no limit.
    """
    if semaphore is None:
        await asyncio.sleep(duration)
        print(f"  Task {task_id}: finished")
        return task_id
    async with semaphore:
        print(f"  Task {task_id}: starting (duration {duration}s)")
        await asyncio.sleep(duration)
        print(f"  Task {task_id}: finished")
        return task_id


async def run_unlimited(tasks):
    """Run all tasks concurrently with no limit."""
    print("  Running with no concurrency limit:")
    start = time.perf_counter()
    results = await asyncio.gather(*(worker(t.id, t.duration, None) for t in tasks))
    elapsed = time.perf_counter() - start
    print(f"  All done in {elapsed:.2f}s")
    return results


async def run_limited(tasks, max_concurrent):
    """Run all tasks with at most `max_concurrent` running at once."""
    print(f"  Running with concurrency limit = {max_concurrent}:")
    semaphore = asyncio.Semaphore(max_concurrent)
    start = time.perf_counter()
    results = await asyncio.gather(
        *(worker(t.id, t.duration, semaphore) for t in tasks)
    )
    elapsed = time.perf_counter() - start
    print(f"  All done in {elapsed:.2f}s")
    return results


class Task:
    """Simple task descriptor."""

    def __init__(self, id, duration):
        self.id = id
        self.duration = duration


async def main_async():
    """Run unlimited vs limited concurrency comparison."""
    print("Asyncio Task Pool with Concurrency Limiting")

    # Many short tasks; unlimited vs limited
    tasks = [Task(i, 0.4) for i in range(1, 9)]  # 8 tasks, 0.4s each

    print("\n--- Unlimited concurrency (8 tasks of 0.4s) ---")
    await run_unlimited(tasks)

    print("\n--- Limited concurrency (max 2 at a time) ---")
    await run_limited(tasks, max_concurrent=2)

    print("\n--- Limited concurrency (max 4 at a time) ---")
    await run_limited(tasks, max_concurrent=4)


def main():
    """Run the asyncio task pool demo."""
    asyncio.run(main_async())


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import asyncio` — Python's async I/O library.
- `import time` — for `time.perf_counter()` to measure elapsed time.
- `async def worker(task_id, duration, semaphore)` — if semaphore is None,
  just sleep and return; otherwise `async with semaphore:` acquires a slot
  (waiting if at the limit), sleeps, then releases the slot automatically.
- `run_unlimited(tasks)` — gathers all workers with no semaphore; all run
  concurrently.
- `run_limited(tasks, max_concurrent)` — creates `asyncio.Semaphore(max_concurrent)`
  and passes it to each worker, so at most `max_concurrent` are inside the
  `async with semaphore` block at once.
- `class Task(id, duration)` — simple data holder for task id and duration.
- `main_async()` — creates 8 tasks of 0.4s and runs the three scenarios.
- `main()` — `asyncio.run(main_async())` starts the event loop.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/78-asyncio-task-pool/main.py
```

Sample run:

```
Asyncio Task Pool with Concurrency Limiting

--- Unlimited concurrency (8 tasks of 0.4s) ---
  Running with no concurrency limit:
  Task 1: finished
  ...
  Task 8: finished
  All done in 0.41s

--- Limited concurrency (max 2 at a time) ---
  Running with concurrency limit = 2:
  Task 1: starting (duration 0.4s)
  Task 2: starting (duration 0.4s)
  Task 1: finished
  Task 2: finished
  Task 3: starting (duration 0.4s)
  ...
  All done in 1.65s

--- Limited concurrency (max 4 at a time) ---
  Running with concurrency limit = 4:
  ...
  All done in 0.80s
```

Real output captured from the terminal:

- Unlimited → `All done in 0.41s` (all 8 run at once)
- Limited to 2 → `All done in 1.65s` (4 batches × 0.4s)
- Limited to 4 → `All done in 0.80s` (2 batches × 0.4s)
- The "starting"/"finished" lines show exactly 2 (or 4) tasks running at once

## 7. Key concepts learned

- `asyncio.Semaphore(n)`: a counter that limits concurrent access to a
  resource; `async with semaphore:` acquires/releases automatically.
- Concurrency limiting: prevents overwhelming external resources (servers,
  databases, connection pools).
- `asyncio.gather(*coroutines)`: runs multiple coroutines concurrently and
  collects results.
- `async with`: async context manager — acquire/release around an async block.
- Batch behavior: with limit 2 and 8 tasks of 0.4s, you get 4 sequential
  batches of 2 = 1.6s total.

## 8. Complexity

- Time: with limit L and n tasks each of duration d, total ≈ ceil(n/L) × d
  (assuming uniform durations).
- Space: O(n) for the task objects and semaphore.

## 9. Try it Yourself

Add tasks with varying durations and observe how the semaphore schedules them.
Also add a timeout using `asyncio.wait_for(worker(...), timeout)` to cancel
tasks that take too long. Test both.