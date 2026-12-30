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