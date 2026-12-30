"""
Producer-Consumer Pattern - Thread-Safe Queue Implementation

Classic concurrency pattern where producers generate data and consumers
process it, using a thread-safe queue for communication.
"""

import threading
import queue
import time
import random
from typing import Any, Optional, List, Callable
from dataclasses import dataclass, field
from collections import deque
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


# Basic thread-safe queue (using Python's queue.Queue)
class BasicProducerConsumer:
    """Basic producer-consumer using queue.Queue."""

    def __init__(self, maxsize: int = 0):
        self.queue = queue.Queue(maxsize=maxsize)
        self.produced = 0
        self.consumed = 0
        self.lock = threading.Lock()

    def produce(self, item: Any) -> None:
        self.queue.put(item)
        with self.lock:
            self.produced += 1

    def consume(self) -> Any:
        item = self.queue.get()
        with self.lock:
            self.consumed += 1
        self.queue.task_done()
        return item

    def wait_completion(self) -> None:
        self.queue.join()


# Custom bounded buffer with condition variables
class BoundedBuffer:
    """
    Thread-safe bounded buffer using Condition variables.
    Demonstrates low-level synchronization.
    """

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.buffer = deque()
        self.lock = threading.Lock()
        self.not_empty = threading.Condition(self.lock)
        self.not_full = threading.Condition(self.lock)
        self.closed = False

    def put(self, item: Any, timeout: float = None) -> bool:
        """Add item, blocking if full."""
        with self.not_full:
            if self.closed:
                return False

            # Wait for space
            if not self.not_full.wait_for(lambda: len(self.buffer) < self.capacity or self.closed, timeout):
                return False  # Timeout

            if self.closed:
                return False

            self.buffer.append(item)
            self.not_empty.notify()
            return True

    def get(self, timeout: float = None) -> Optional[Any]:
        """Remove and return item, blocking if empty."""
        with self.not_empty:
            if not self.not_empty.wait_for(lambda: len(self.buffer) > 0 or self.closed, timeout):
                return None  # Timeout

            if self.closed and not self.buffer:
                return None

            item = self.buffer.popleft()
            self.not_full.notify()
            return item

    def close(self) -> None:
        """Close buffer, wake all waiters."""
        with self.lock:
            self.closed = True
            self.not_empty.notify_all()
            self.not_full.notify_all()

    def __len__(self) -> int:
        with self.lock:
            return len(self.buffer)


# Priority queue for prioritized tasks
class PriorityProducerConsumer:
    """Producer-consumer with priority queue."""

    def __init__(self):
        self.queue = queue.PriorityQueue()
        self.counter = 0
        self.counter_lock = threading.Lock()

    def produce(self, item: Any, priority: int = 0) -> None:
        with self.counter_lock:
            self.counter += 1
            count = self.counter
        # Lower number = higher priority
        self.queue.put((priority, count, item))

    def consume(self) -> Any:
        _, _, item = self.queue.get()
        self.queue.task_done()
        return item


# Multiple producers/consumers with statistics
class MonitoredProducerConsumer:
    """Producer-consumer with monitoring and statistics."""

    def __init__(self, maxsize: int = 100):
        self.queue = queue.Queue(maxsize=maxsize)
        self.stats = {
            'produced': 0,
            'consumed': 0,
            'errors': 0,
            'wait_times': [],
            'processing_times': []
        }
        self.stats_lock = threading.Lock()
        self._running = True

    def produce(self, item: Any, producer_id: int) -> bool:
        start = time.time()
        try:
            self.queue.put(item, timeout=1.0)
            with self.stats_lock:
                self.stats['produced'] += 1
                self.stats['wait_times'].append(time.time() - start)
            return True
        except queue.Full:
            with self.stats_lock:
                self.stats['errors'] += 1
            return False

    def consume(self, consumer_id: int) -> Optional[Any]:
        start = time.time()
        try:
            item = self.queue.get(timeout=1.0)
            process_start = time.time()
            # Simulate processing
            time.sleep(random.uniform(0.01, 0.05))
            process_time = time.time() - process_start

            with self.stats_lock:
                self.stats['consumed'] += 1
                self.stats['wait_times'].append(time.time() - start)
                self.stats['processing_times'].append(process_time)

            self.queue.task_done()
            return item
        except queue.Empty:
            return None

    def stop(self) -> None:
        self._running = False

    def get_stats(self) -> dict:
        with self.stats_lock:
            avg_wait = sum(self.stats['wait_times']) / len(self.stats['wait_times']) if self.stats['wait_times'] else 0
            avg_proc = sum(self.stats['processing_times']) / len(self.stats['processing_times']) if self.stats['processing_times'] else 0
            return {
                'produced': self.stats['produced'],
                'consumed': self.stats['consumed'],
                'errors': self.stats['errors'],
                'queue_size': self.queue.qsize(),
                'avg_wait_ms': avg_wait * 1000,
                'avg_process_ms': avg_proc * 1000
            }


# Ring buffer (circular buffer) for high-performance scenarios
class RingBuffer:
    """Lock-free-ish ring buffer (single producer, single consumer)."""

    def __init__(self, capacity: int):
        if capacity & (capacity - 1) != 0:
            # Round up to power of 2 for fast modulo
            capacity = 1 << (capacity - 1).bit_length()
        self.capacity = capacity
        self.mask = capacity - 1
        self.buffer = [None] * capacity
        self.head = 0  # Read position
        self.tail = 0  # Write position
        self._head_lock = threading.Lock()
        self._tail_lock = threading.Lock()

    def write(self, item: Any) -> bool:
        """Try to write item. Returns False if full."""
        with self._tail_lock:
            next_tail = (self.tail + 1) & self.mask
            if next_tail == self.head:
                return False  # Full
            self.buffer[self.tail] = item
            self.tail = next_tail
            return True

    def read(self) -> Optional[Any]:
        """Try to read item. Returns None if empty."""
        with self._head_lock:
            if self.head == self.tail:
                return None  # Empty
            item = self.buffer[self.head]
            self.buffer[self.head] = None
            self.head = (self.head + 1) & self.mask
            return item

    def __len__(self) -> int:
        return (self.tail - self.head) & self.mask


# Pipeline pattern - chain of producer-consumer stages
class Pipeline:
    """Multi-stage pipeline with intermediate queues."""

    def __init__(self, stages: List[Callable], queue_sizes: List[int] = None):
        self.stages = stages
        self.num_stages = len(stages)
        self.queues = [queue.Queue(maxsize=size or 10) for size in (queue_sizes or [10] * (len(stages) - 1))]
        self.threads = []
        self.running = False

    def start(self) -> None:
        self.running = True

        # Create worker for each stage
        for i, stage_func in enumerate(self.stages):
            if i == 0:
                # First stage: producer (no input queue)
                t = threading.Thread(target=self._run_producer, args=(stage_func, self.queues[0]))
            elif i == self.num_stages - 1:
                # Last stage: consumer (no output queue)
                t = threading.Thread(target=self._run_consumer, args=(stage_func, self.queues[-1]))
            else:
                # Middle stage: processor
                t = threading.Thread(target=self._run_processor, args=(stage_func, self.queues[i-1], self.queues[i]))

            t.daemon = True
            t.start()
            self.threads.append(t)

    def _run_producer(self, func: Callable, out_queue: queue.Queue):
        while self.running:
            try:
                item = func()
                if item is None:
                    break
                out_queue.put(item, timeout=1.0)
            except queue.Full:
                pass
            except Exception:
                break
        # Signal completion
        out_queue.put(None)

    def _run_processor(self, func: Callable, in_queue: queue.Queue, out_queue: queue.Queue):
        while self.running:
            try:
                item = in_queue.get(timeout=1.0)
                if item is None:
                    out_queue.put(None)
                    in_queue.task_done()
                    break
                result = func(item)
                if result is not None:
                    out_queue.put(result, timeout=1.0)
                in_queue.task_done()
            except queue.Empty:
                pass
            except Exception:
                break

    def _run_consumer(self, func: Callable, in_queue: queue.Queue):
        while self.running:
            try:
                item = in_queue.get(timeout=1.0)
                if item is None:
                    in_queue.task_done()
                    break
                func(item)
                in_queue.task_done()
            except queue.Empty:
                pass
            except Exception:
                break

    def stop(self) -> None:
        self.running = False
        for t in self.threads:
            t.join(timeout=2.0)


def demo_basic():
    print("--- Basic Producer-Consumer ---")
    pc = BasicProducerConsumer(maxsize=5)

    def producer():
        for i in range(10):
            pc.produce(f"item-{i}")
            time.sleep(0.05)

    def consumer(name):
        for _ in range(5):
            item = pc.consume()
            print(f"  {name} got: {item}")
            time.sleep(0.1)

    threads = [
        threading.Thread(target=producer),
        threading.Thread(target=consumer, args=("C1",)),
        threading.Thread(target=consumer, args=("C2",)),
    ]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f"Produced: {pc.produced}, Consumed: {pc.consumed}")


def demo_bounded_buffer():
    print("\n--- Bounded Buffer with Condition Variables ---")
    buffer = BoundedBuffer(capacity=3)

    def producer(name):
        for i in range(5):
            buffer.put(f"{name}-{i}")
            print(f"  Produced: {name}-{i}")
            time.sleep(0.1)

    def consumer(name):
        for _ in range(5):
            item = buffer.get()
            print(f"  {name} consumed: {item}")
            time.sleep(0.15)

    threads = [
        threading.Thread(target=producer, args=("P1",)),
        threading.Thread(target=producer, args=("P2",)),
        threading.Thread(target=consumer, args=("C1",)),
    ]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    buffer.close()


def demo_priority():
    print("\n--- Priority Queue ---")
    pc = PriorityProducerConsumer()

    # Produce with different priorities
    tasks = [
        ("Low priority task", 10),
        ("High priority task", 0),
        ("Medium priority task", 5),
        ("Another low", 10),
        ("Urgent!", 0),
    ]

    for task, priority in tasks:
        pc.produce(task, priority)

    print("Consuming in priority order:")
    while not pc.queue.empty():
        print(f"  {pc.consume()}")


def demo_monitored():
    print("\n--- Monitored Producer-Consumer ---")
    pc = MonitoredProducerConsumer(maxsize=20)

    def producer(producer_id):
        for i in range(50):
            if not pc.produce(f"P{producer_id}-{i}", producer_id):
                print(f"  Producer {producer_id}: queue full, dropping")
            time.sleep(0.02)

    def consumer(consumer_id):
        while True:
            item = pc.consume(consumer_id)
            if item is None:
                time.sleep(0.01)
                if pc.queue.empty() and not pc._running:
                    break

    threads = [threading.Thread(target=producer, args=(i,)) for i in range(2)]
    threads += [threading.Thread(target=consumer, args=(i,)) for i in range(3)]

    for t in threads:
        t.start()

    time.sleep(1.5)
    pc.stop()
    for t in threads:
        t.join(timeout=1)

    stats = pc.get_stats()
    print(f"Stats: {stats}")


def demo_ring_buffer():
    print("\n--- Ring Buffer (SPSC) ---")
    rb = RingBuffer(8)

    produced = []
    consumed = []

    def producer():
        for i in range(20):
            while not rb.write(f"item-{i}"):
                time.sleep(0.001)  # Wait for space
            produced.append(i)
            time.sleep(0.01)

    def consumer():
        while len(consumed) < 20:
            item = rb.read()
            if item:
                consumed.append(item)
            else:
                time.sleep(0.001)

    tp = threading.Thread(target=producer)
    tc = threading.Thread(target=consumer)
    tp.start()
    tc.start()
    tp.join()
    tc.join()

    print(f"Produced: {len(produced)}, Consumed: {len(consumed)}")
    print(f"Match: {produced == [int(c.split('-')[1]) for c in consumed]}")


def demo_pipeline():
    print("\n--- Pipeline Pattern ---")

    def stage1():
        for i in range(10):
            yield i
        return None

    gen = stage1()

    def producer():
        try:
            return next(gen)
        except StopIteration:
            return None

    def processor(x):
        return x * 2

    def consumer(x):
        print(f"  Final: {x}")

    pipeline = Pipeline([producer, processor, consumer])
    pipeline.start()
    time.sleep(0.5)
    pipeline.stop()


def demo_batch_processing():
    print("\n--- Batch Processing ---")

    batch_queue = queue.Queue()
    results = []
    results_lock = threading.Lock()

    def producer():
        batch = []
        for i in range(100):
            batch.append(i)
            if len(batch) == 10:
                batch_queue.put(batch[:])
                batch.clear()
                time.sleep(0.05)
        if batch:
            batch_queue.put(batch)
        batch_queue.put(None)  # Signal done

    def consumer(worker_id):
        while True:
            batch = batch_queue.get()
            if batch is None:
                batch_queue.put(None)  # Pass to next
                batch_queue.task_done()
                break

            # Process batch
            processed = [x * 2 for x in batch]
            with results_lock:
                results.extend(processed)
            batch_queue.task_done()
            time.sleep(0.01)

    threads = [threading.Thread(target=producer)]
    threads += [threading.Thread(target=consumer, args=(i,)) for i in range(3)]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f"Processed {len(results)} items in batches")


def main():
    print("=" * 60)
    print("PRODUCER-CONSUMER PATTERN")
    print("=" * 60)

    demo_basic()
    demo_bounded_buffer()
    demo_priority()
    demo_monitored()
    demo_ring_buffer()
    demo_pipeline()
    demo_batch_processing()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try producer-consumer (or press Enter to skip):")
    try:
        pc = BasicProducerConsumer(maxsize=10)

        while True:
            print("\nCommands:")
            print("  p item - produce item")
            print("  c - consume item")
            print("  s - show stats")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'p':
                item = cmd[1] if len(cmd) > 1 else f"item-{pc.produced}"
                pc.produce(item)
                print(f"Produced: {item}")
            elif cmd[0] == 'c':
                try:
                    item = pc.consume()
                    print(f"Consumed: {item}")
                except:
                    print("Queue empty")
            elif cmd[0] == 's':
                print(f"Produced: {pc.produced}, Consumed: {pc.consumed}, Queue: {pc.queue.qsize()}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()