"""
Asyncio Event Loop - Asynchronous Programming

asyncio provides infrastructure for writing single-threaded concurrent code
using coroutines, multiplexing I/O access over sockets and other resources.
"""

import asyncio
import time
import random
from typing import List, Dict, Any, Optional, Callable, Awaitable
from dataclasses import dataclass
from collections import deque
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


# Basic async functions
async def async_sleep(delay: float, name: str = "") -> str:
    """Simulate async I/O operation."""
    await asyncio.sleep(delay)
    return f"{name} completed after {delay}s"


async def fetch_data(url: str, delay: float = 0.1) -> Dict:
    """Simulate async HTTP fetch."""
    await asyncio.sleep(delay)
    return {"url": url, "data": f"Content from {url}", "size": random.randint(100, 1000)}


async def process_item(item: int) -> Dict:
    """Simulate async processing."""
    await asyncio.sleep(random.uniform(0.01, 0.1))
    return {"item": item, "result": item * 2, "processed": True}


# Concurrent execution patterns
async def gather_example():
    """asyncio.gather - run multiple coroutines concurrently."""
    print("--- asyncio.gather ---")

    start = time.time()
    results = await asyncio.gather(
        async_sleep(0.5, "Task-1"),
        async_sleep(0.3, "Task-2"),
        async_sleep(0.4, "Task-3"),
    )
    elapsed = time.time() - start

    print(f"Results: {results}")
    print(f"Time: {elapsed:.2f}s (sequential would be 1.2s)")


async def gather_with_exceptions():
    """gather with return_exceptions=True."""
    print("\n--- gather with exceptions ---")

    async def risky(delay: float, fail: bool = False):
        await asyncio.sleep(delay)
        if fail:
            raise ValueError("Something went wrong")
        return "OK"

    results = await asyncio.gather(
        risky(0.1),
        risky(0.1, fail=True),
        risky(0.1),
        return_exceptions=True
    )

    for i, r in enumerate(results):
        if isinstance(r, Exception):
            print(f"  Task {i}: Exception - {r}")
        else:
            print(f"  Task {i}: {r}")


async def as_completed_example():
    """asyncio.as_completed - process results as they complete."""
    print("\n--- as_completed ---")

    async def variable_task(name: str, delay: float):
        await asyncio.sleep(delay)
        return f"{name} done"

    tasks = [
        variable_task("Fast", 0.1),
        variable_task("Medium", 0.3),
        variable_task("Slow", 0.5),
    ]

    for coro in asyncio.as_completed(tasks):
        result = await coro
        print(f"  Completed: {result}")


async def wait_example():
    """asyncio.wait - more control over completion."""
    print("\n--- asyncio.wait ---")

    async def task(name: str, delay: float):
        await asyncio.sleep(delay)
        return name

    tasks = [asyncio.create_task(task(f"Task-{i}", random.uniform(0.1, 0.5))) for i in range(5)]

    # Wait for first 2 to complete
    done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)

    print(f"First completed: {[t.result() for t in done]}")
    print(f"Pending: {len(pending)}")

    # Wait for all
    done, pending = await asyncio.wait(pending, return_when=asyncio.ALL_COMPLETED)
    print(f"All completed: {[t.result() for t in done]}")


async def task_groups_example():
    """asyncio.TaskGroup (Python 3.11+) - structured concurrency."""
    print("\n--- TaskGroup (structured concurrency) ---")

    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(async_sleep(0.1, "A"))
            tg.create_task(async_sleep(0.2, "B"))
            tg.create_task(async_sleep(0.15, "C"))
        print("All tasks completed successfully")
    except Exception as e:
        print(f"Task group failed: {e}")


async def semaphore_example():
    """asyncio.Semaphore - limit concurrent operations."""
    print("\n--- Semaphore (rate limiting) ---")

    semaphore = asyncio.Semaphore(2)  # Max 2 concurrent

    async def limited_task(name: str):
        async with semaphore:
            print(f"  {name} started")
            await asyncio.sleep(0.2)
            print(f"  {name} finished")

    await asyncio.gather(*[limited_task(f"Task-{i}") for i in range(5)])


async def queue_example():
    """asyncio.Queue - producer-consumer pattern."""
    print("\n--- asyncio.Queue ---")

    queue = asyncio.Queue(maxsize=3)

    async def producer():
        for i in range(5):
            await queue.put(f"item-{i}")
            print(f"  Produced: item-{i}")
            await asyncio.sleep(0.1)
        await queue.put(None)  # Signal done

    async def consumer(name: str):
        while True:
            item = await queue.get()
            if item is None:
                queue.put(None)  # Pass signal to next consumer
                break
            print(f"  {name} consumed: {item}")
            await asyncio.sleep(0.15)
            queue.task_done()

    await asyncio.gather(producer(), consumer("C1"), consumer("C2"))


async def lock_example():
    """asyncio.Lock - mutual exclusion."""
    print("\n--- asyncio.Lock ---")

    counter = 0
    lock = asyncio.Lock()

    async def increment():
        nonlocal counter
        async with lock:
            current = counter
            await asyncio.sleep(0.01)  # Simulate work
            counter = current + 1

    await asyncio.gather(*[increment() for _ in range(100)])
    print(f"Counter (should be 100): {counter}")


async def event_example():
    """asyncio.Event - signaling between tasks."""
    print("\n--- asyncio.Event ---")

    event = asyncio.Event()

    async def waiter(name: str):
        print(f"  {name} waiting...")
        await event.wait()
        print(f"  {name} notified!")

    async def notifier():
        await asyncio.sleep(0.2)
        print("  Notifying all waiters!")
        event.set()

    await asyncio.gather(waiter("A"), waiter("B"), notifier())


async def condition_example():
    """asyncio.Condition - wait for condition."""
    print("\n--- asyncio.Condition ---")

    condition = asyncio.Condition()
    shared_list = []

    async def consumer(name: str):
        async with condition:
            while not shared_list:
                print(f"  {name} waiting for items...")
                await condition.wait()
            item = shared_list.pop(0)
            print(f"  {name} got: {item}")

    async def producer():
        await asyncio.sleep(0.1)
        async with condition:
            shared_list.extend(["item-1", "item-2"])
            print("  Produced 2 items")
            condition.notify_all()

    await asyncio.gather(consumer("C1"), consumer("C2"), producer())


async def timeout_example():
    """asyncio.wait_for / timeout - limit execution time."""
    print("\n--- Timeout ---")

    async def slow_task():
        await asyncio.sleep(1.0)
        return "Done"

    try:
        result = await asyncio.wait_for(slow_task(), timeout=0.3)
        print(f"Result: {result}")
    except asyncio.TimeoutError:
        print("Task timed out!")

    # Using shield to protect from cancellation
    async def shielded():
        try:
            await asyncio.sleep(0.5)
            return "Protected"
        except asyncio.CancelledError:
            print("  Shielded task cancelled but continuing...")
            await asyncio.sleep(0.5)
            return "Completed despite cancellation"

    task = asyncio.create_task(asyncio.shield(shielded()))
    await asyncio.sleep(0.1)
    task.cancel()
    try:
        result = await task
        print(f"Shielded result: {result}")
    except asyncio.CancelledError:
        print("Shielded task was cancelled")


async def subprocess_example():
    """asyncio subprocess - run external commands."""
    print("\n--- Subprocess ---")

    # Run command
    proc = await asyncio.create_subprocess_exec(
        'echo', 'Hello from subprocess',
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )

    stdout, stderr = await proc.communicate()
    print(f"stdout: {stdout.decode().strip()}")
    print(f"returncode: {proc.returncode}")


async def stream_example():
    """asyncio streams - TCP client/server."""
    print("\n--- Streams (TCP) ---")

    async def handle_client(reader, writer):
        data = await reader.read(100)
        message = data.decode()
        addr = writer.get_extra_info('peername')
        print(f"  Received {message} from {addr}")

        writer.write(f"Echo: {message}".encode())
        await writer.drain()
        writer.close()
        await writer.wait_closed()

    # Start server
    server = await asyncio.start_server(handle_client, '127.0.0.1', 0)
    port = server.sockets[0].getsockname()[1]

    # Client
    reader, writer = await asyncio.open_connection('127.0.0.1', port)
    writer.write(b"Hello Server")
    await writer.drain()

    response = await reader.read(100)
    print(f"  Client received: {response.decode()}")

    writer.close()
    await writer.wait_closed()
    server.close()
    await server.wait_closed()


async def run_in_executor_example():
    """run_in_executor - run blocking code in thread pool."""
    print("\n--- run_in_executor ---")

    def blocking_cpu(n: int) -> int:
        return sum(i * i for i in range(n))

    # Run blocking function in thread pool
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(None, blocking_cpu, 100000)
    print(f"Blocking result: {result}")

    # Multiple in parallel
    results = await asyncio.gather(*[
        loop.run_in_executor(None, blocking_cpu, 50000)
        for _ in range(4)
    ])
    print(f"Parallel results: {results}")


async def main():
    print("=" * 60)
    print("ASYNCIO EVENT LOOP")
    print("=" * 60)

    await gather_example()
    await gather_with_exceptions()
    await as_completed_example()
    await wait_example()

    try:
        await task_groups_example()
    except AttributeError:
        print("\n--- TaskGroup (Python 3.11+ required) ---")
        print("TaskGroup not available in this Python version")

    await semaphore_example()
    await queue_example()
    await lock_example()
    await event_example()
    await condition_example()
    await timeout_example()

    try:
        await subprocess_example()
    except Exception as e:
        print(f"\nSubprocess skipped: {e}")

    try:
        await stream_example()
    except Exception as e:
        print(f"\nStreams skipped: {e}")

    await run_in_executor_example()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try asyncio (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  sleep n - run n concurrent sleeps")
            print("  gather - run gather demo")
            print("  queue - run producer-consumer")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'sleep':
                n = int(cmd[1]) if len(cmd) > 1 else 3
                async def run_sleeps():
                    tasks = [async_sleep(0.1, f"T{i}") for i in range(n)]
                    return await asyncio.gather(*tasks)
                results = await run_sleeps()
                print(f"Results: {results}")
            elif cmd[0] == 'gather':
                async def demo():
                    return await asyncio.gather(
                        async_sleep(0.2, "A"),
                        async_sleep(0.1, "B"),
                        async_sleep(0.3, "C"),
                    )
                print(await demo())
            elif cmd[0] == 'queue':
                q = asyncio.Queue()
                async def prod():
                    for i in range(3):
                        await q.put(i)
                        await asyncio.sleep(0.1)
                    await q.put(None)
                async def cons(name):
                    while True:
                        item = await q.get()
                        if item is None: break
                        print(f"  {name} got {item}")
                await asyncio.gather(prod(), cons("C1"), cons("C2"))
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())