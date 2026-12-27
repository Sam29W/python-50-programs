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