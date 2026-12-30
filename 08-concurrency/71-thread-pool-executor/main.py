"""
Thread Pool Executor - Concurrent Task Execution

A thread pool manages a fixed number of worker threads to execute tasks
concurrently, providing better resource utilization than creating threads
per task.
"""

import threading
import queue
import time
import random
from typing import Callable, Any, List, Optional, Dict
from dataclasses import dataclass, field
from concurrent.futures import Future, ThreadPoolExecutor as StdThreadPoolExecutor
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


@dataclass
class Task:
    """Task to be executed by thread pool."""
    func: Callable
    args: tuple = field(default_factory=tuple)
    kwargs: dict = field(default_factory=dict)
    future: 'Future' = field(default_factory=Future)
    submitted_at: float = field(default_factory=time.time)

    def run(self) -> None:
        try:
            result = self.func(*self.args, **self.kwargs)
            self.future.set_result(result)
        except Exception as e:
            self.future.set_exception(e)


class ThreadPool:
    """
    Custom thread pool implementation.

    Features:
    - Fixed number of worker threads
    - Task queue with optional max size
    - Graceful shutdown
    - Statistics tracking
    """

    def __init__(self, num_workers: int, max_queue_size: int = 0):
        self.num_workers = num_workers
        self.max_queue_size = max_queue_size
        self._task_queue: queue.Queue = queue.Queue(maxsize=max_queue_size)
        self._workers: List[threading.Thread] = []
        self._shutdown = False
        self._shutdown_complete = threading.Event()

        # Statistics
        self._tasks_submitted = 0
        self._tasks_completed = 0
        self._tasks_failed = 0
        self._lock = threading.Lock()

        # Start workers
        for i in range(num_workers):
            worker = threading.Thread(target=self._worker_loop, name=f"Worker-{i}", daemon=True)
            worker.start()
            self._workers.append(worker)

    def _worker_loop(self) -> None:
        while True:
            try:
                task = self._task_queue.get(timeout=0.1)
                if task is None:  # Shutdown signal
                    self._task_queue.task_done()
                    break

                task.run()

                with self._lock:
                    self._tasks_completed += 1
                    if task.future.exception():
                        self._tasks_failed += 1

                self._task_queue.task_done()
            except queue.Empty:
                if self._shutdown:
                    break
            except Exception as e:
                logger.error(f"Worker error: {e}")

    def submit(self, func: Callable, *args, **kwargs) -> Future:
        """Submit a task for execution."""
        if self._shutdown:
            raise RuntimeError("Thread pool is shut down")

        task = Task(func=func, args=args, kwargs=kwargs)

        with self._lock:
            self._tasks_submitted += 1

        self._task_queue.put(task)
        return task.future

    def map(self, func: Callable, *iterables, timeout: float = None, chunksize: int = 1) -> List[Any]:
        """Map function over iterables (like built-in map but concurrent)."""
        futures = [self.submit(func, *args) for args in zip(*iterables)]
        results = []
        for f in futures:
            results.append(f.result(timeout=timeout))
        return results

    def shutdown(self, wait: bool = True) -> None:
        """Shutdown the thread pool."""
        self._shutdown = True

        # Send shutdown signals
        for _ in range(self.num_workers):
            self._task_queue.put(None)

        if wait:
            for worker in self._workers:
                worker.join()

        self._shutdown_complete.set()

    def wait_completion(self, timeout: float = None) -> bool:
        """Wait for all submitted tasks to complete."""
        start = time.time()
        while True:
            with self._lock:
                if self._tasks_submitted == self._tasks_completed:
                    return True

            if timeout and time.time() - start > timeout:
                return False

            time.sleep(0.01)

    @property
    def stats(self) -> Dict[str, int]:
        with self._lock:
            return {
                'submitted': self._tasks_submitted,
                'completed': self._tasks_completed,
                'failed': self._tasks_failed,
                'pending': self._task_queue.qsize(),
                'workers': self.num_workers
            }


class ThreadPoolAdvanced:
    """
    Advanced thread pool with priority queue, task cancellation, and more.
    """

    def __init__(self, num_workers: int):
        self.num_workers = num_workers
        self._task_queue = queue.PriorityQueue()
        self._workers = []
        self._shutdown = False
        self._task_counter = 0
        self._task_counter_lock = threading.Lock()
        self._active_tasks: Dict[int, Task] = {}
        self._active_lock = threading.Lock()

        for i in range(num_workers):
            worker = threading.Thread(target=self._worker_loop, name=f"Worker-{i}", daemon=True)
            worker.start()
            self._workers.append(worker)

    def _worker_loop(self) -> None:
        while True:
            try:
                priority, counter, task = self._task_queue.get(timeout=0.1)
                if task is None:
                    self._task_queue.task_done()
                    break

                with self._active_lock:
                    self._active_tasks[task.future.__hash__()] = task

                task.run()

                with self._active_lock:
                    self._active_tasks.pop(task.future.__hash__(), None)

                self._task_queue.task_done()
            except queue.Empty:
                if self._shutdown:
                    break

    def submit(self, func: Callable, *args, priority: int = 0, **kwargs) -> Future:
        if self._shutdown:
            raise RuntimeError("Thread pool is shut down")

        with self._task_counter_lock:
            counter = self._task_counter
            self._task_counter += 1

        task = Task(func=func, args=args, kwargs=kwargs)
        # Negative priority for max-heap behavior (higher priority = lower number)
        self._task_queue.put((priority, counter, task))
        return task.future

    def cancel_task(self, future: Future) -> bool:
        """Attempt to cancel a pending task."""
        with self._active_lock:
            if future.__hash__() in self._active_tasks:
                return False  # Already running

        # Can't easily remove from PriorityQueue, would need different structure
        future.cancel()
        return True

    def shutdown(self, wait: bool = True) -> None:
        self._shutdown = True
        for _ in range(self.num_workers):
            self._task_queue.put((0, 0, None))
        if wait:
            for worker in self._workers:
                worker.join()


# Example tasks for demonstration
def cpu_task(n: int) -> int:
    """CPU-bound task: compute sum of squares."""
    return sum(i * i for i in range(n))

def io_task(delay: float) -> str:
    """I/O-bound task: simulate network/disk delay."""
    time.sleep(delay)
    return f"Completed after {delay}s"

def mixed_task(task_id: int) -> Dict:
    """Task with both CPU and I/O."""
    time.sleep(random.uniform(0.01, 0.1))
    result = sum(i * i for i in range(random.randint(1000, 10000)))
    return {'id': task_id, 'result': result}


def demo_basic_thread_pool():
    print("--- Basic Thread Pool ---")
    pool = ThreadPool(num_workers=4)

    # Submit tasks
    futures = []
    for i in range(10):
        futures.append(pool.submit(cpu_task, 50000))

    # Wait and collect results
    results = [f.result() for f in futures]
    print(f"Results: {results}")
    print(f"Stats: {pool.stats}")

    pool.shutdown()


def demo_io_bound_tasks():
    print("\n--- I/O-Bound Tasks ---")
    pool = ThreadPool(num_workers=10)

    start = time.time()
    futures = [pool.submit(io_task, 0.1) for _ in range(20)]
    results = [f.result() for f in futures]
    elapsed = time.time() - start

    print(f"20 tasks with 0.1s delay each:")
    print(f"  Sequential would take: 2.0s")
    print(f"  Parallel took: {elapsed:.2f}s")
    print(f"  Speedup: {2.0/elapsed:.1f}x")

    pool.shutdown()


def demo_mixed_workload():
    print("\n--- Mixed Workload ---")
    pool = ThreadPool(num_workers=4)

    futures = [pool.submit(mixed_task, i) for i in range(20)]
    results = [f.result() for f in futures]

    print(f"Completed {len(results)} mixed tasks")
    print(f"Stats: {pool.stats}")

    pool.shutdown()


def demo_priority_queue():
    print("\n--- Priority Queue Thread Pool ---")
    pool = ThreadPoolAdvanced(num_workers=3)

    # Submit with different priorities
    futures = []
    futures.append(pool.submit(lambda: "LOW", priority=10))
    futures.append(pool.submit(lambda: "HIGH", priority=0))
    futures.append(pool.submit(lambda: "MEDIUM", priority=5))

    results = [f.result() for f in futures]
    print(f"Results (should be HIGH, MEDIUM, LOW): {results}")

    pool.shutdown()


def demo_thread_pool_executor():
    print("\n--- Using concurrent.futures.ThreadPoolExecutor ---")

    with StdThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(cpu_task, 50000) for _ in range(8)]
        results = [f.result() for f in futures]
        print(f"Results: {results}")

    # map function
    with StdThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(cpu_task, [10000, 20000, 30000, 40000]))
        print(f"Map results: {results}")


def demo_producer_consumer():
    print("\n--- Producer-Consumer with Thread Pool ---")

    task_queue = queue.Queue()
    results = []
    results_lock = threading.Lock()

    def producer():
        for i in range(20):
            task_queue.put(i)
            time.sleep(0.01)
        # Signal completion
        for _ in range(4):
            task_queue.put(None)

    def consumer(worker_id):
        while True:
            item = task_queue.get()
            if item is None:
                task_queue.task_done()
                break

            result = cpu_task(item * 1000)
            with results_lock:
                results.append((worker_id, item, result))
            task_queue.task_done()

    pool = ThreadPool(num_workers=4)
    pool.submit(producer)

    for i in range(4):
        pool.submit(consumer, i)

    pool.wait_completion(timeout=5)
    pool.shutdown()

    print(f"Produced/consumed {len(results)} items")


def demo_error_handling():
    print("\n--- Error Handling ---")

    def risky_task(x: int) -> int:
        if x == 3:
            raise ValueError(f"Don't like {x}")
        return x * 2

    pool = ThreadPool(num_workers=2)
    futures = [pool.submit(risky_task, i) for i in range(5)]

    for i, f in enumerate(futures):
        try:
            result = f.result()
            print(f"  Task {i}: {result}")
        except Exception as e:
            print(f"  Task {i} failed: {e}")

    print(f"Stats: {pool.stats}")
    pool.shutdown()


def demo_scaling():
    print("\n--- Scaling Comparison ---")

    task_count = 100
    task_size = 10000

    for workers in [1, 2, 4, 8]:
        pool = ThreadPool(num_workers=workers)
        start = time.time()

        futures = [pool.submit(cpu_task, task_size) for _ in range(task_count)]
        [f.result() for f in futures]

        elapsed = time.time() - start
        print(f"  {workers} workers: {elapsed:.2f}s ({task_count/elapsed:.0f} tasks/s)")

        pool.shutdown()


def main():
    print("=" * 60)
    print("THREAD POOL EXECUTOR")
    print("=" * 60)

    demo_basic_thread_pool()
    demo_io_bound_tasks()
    demo_mixed_workload()
    demo_priority_queue()
    demo_thread_pool_executor()
    demo_producer_consumer()
    demo_error_handling()
    demo_scaling()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try the thread pool (or press Enter to skip):")
    try:
        workers = input("Number of workers (default 4): ").strip()
        workers = int(workers) if workers else 4

        pool = ThreadPool(num_workers=workers)

        while True:
            print("\nCommands:")
            print("  cpu n - submit CPU task (sum squares up to n)")
            print("  io delay - submit I/O task")
            print("  stats - show stats")
            print("  wait - wait for completion")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'cpu':
                n = int(cmd[1]) if len(cmd) > 1 else 50000
                f = pool.submit(cpu_task, n)
                print(f"Submitted, result: {f.result()}")
            elif cmd[0] == 'io':
                d = float(cmd[1]) if len(cmd) > 1 else 0.1
                f = pool.submit(io_task, d)
                print(f"Submitted, result: {f.result()}")
            elif cmd[0] == 'stats':
                print(f"Stats: {pool.stats}")
            elif cmd[0] == 'wait':
                pool.wait_completion()
                print("All tasks completed")
            elif cmd[0] == 'x':
                pool.shutdown()
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()