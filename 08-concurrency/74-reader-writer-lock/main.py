"""
Reader-Writer Lock - Concurrent Read, Exclusive Write

A reader-writer lock allows multiple readers or a single writer.
Readers don't block other readers, but writers block everyone.
"""

import threading
import time
import random
from typing import Optional
from dataclasses import dataclass
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class ReadWriteLock:
    """
    Reader-Writer Lock with writer preference (to prevent writer starvation).

    States:
    - Multiple readers can hold lock simultaneously
    - Single writer holds lock exclusively
    - Writers wait for all readers to finish
    - New readers wait if writer is waiting (writer preference)
    """

    def __init__(self):
        self._read_ready = threading.Condition(threading.Lock())
        self._readers = 0
        self._writers_waiting = 0
        self._writer_active = False

    def acquire_read(self) -> None:
        """Acquire read lock."""
        with self._read_ready:
            while self._writer_active or self._writers_waiting > 0:
                self._read_ready.wait()
            self._readers += 1

    def release_read(self) -> None:
        """Release read lock."""
        with self._read_ready:
            self._readers -= 1
            if self._readers == 0:
                self._read_ready.notify_all()

    def acquire_write(self) -> None:
        """Acquire write lock."""
        with self._read_ready:
            self._writers_waiting += 1
            while self._readers > 0 or self._writer_active:
                self._read_ready.wait()
            self._writers_waiting -= 1
            self._writer_active = True

    def release_write(self) -> None:
        """Release write lock."""
        with self._read_ready:
            self._writer_active = False
            self._read_ready.notify_all()

    def __enter__(self):
        # Default to read lock for convenience
        self.acquire_read()
        return self

    def __exit__(self, *args):
        self.release_read()


class ReadWriteLockFair:
    """
    Fair Reader-Writer Lock (no preference).
    First come, first served.
    """

    def __init__(self):
        self._lock = threading.Lock()
        self._read_ready = threading.Condition(self._lock)
        self._write_ready = threading.Condition(self._lock)
        self._readers = 0
        self._writer_active = False
        self._pending_writers = 0

    def acquire_read(self) -> None:
        with self._read_ready:
            while self._writer_active or self._pending_writers > 0:
                self._read_ready.wait()
            self._readers += 1

    def release_read(self) -> None:
        with self._read_ready:
            self._readers -= 1
            if self._readers == 0:
                self._write_ready.notify()

    def acquire_write(self) -> None:
        with self._write_ready:
            self._pending_writers += 1
            while self._readers > 0 or self._writer_active:
                self._write_ready.wait()
            self._pending_writers -= 1
            self._writer_active = True

    def release_write(self) -> None:
        with self._write_ready:
            self._writer_active = False
            self._read_ready.notify_all()
            self._write_ready.notify()


class UpgradableReadWriteLock:
    """
    Lock with upgradable read lock.
    Can upgrade from read to write without releasing.
    """

    def __init__(self):
        self._lock = threading.Lock()
        self._read_ready = threading.Condition(self._lock)
        self._upgrade_ready = threading.Condition(self._lock)
        self._readers = 0
        self._writer_active = False
        self._upgraded = False
        self._upgrader_waiting = False

    def acquire_read(self) -> None:
        with self._read_ready:
            while self._writer_active or self._upgrader_waiting:
                self._read_ready.wait()
            self._readers += 1

    def release_read(self) -> None:
        with self._read_ready:
            self._readers -= 1
            if self._readers == 0:
                self._read_ready.notify_all()
                self._upgrade_ready.notify()

    def acquire_write(self) -> None:
        with self._write_ready:
            while self._readers > 0 or self._writer_active:
                self._write_ready.wait()
            self._writer_active = True

    def release_write(self) -> None:
        with self._write_ready:
            self._writer_active = False
            self._read_ready.notify_all()
            self._write_ready.notify()

    def upgrade(self) -> None:
        """Upgrade read lock to write lock."""
        with self._upgrade_ready:
            self._upgrader_waiting = True
            # Wait for other readers to finish
            while self._readers > 1:
                self._upgrade_ready.wait()
            self._upgrader_waiting = False
            self._readers -= 1
            self._writer_active = True

    def downgrade(self) -> None:
        """Downgrade write lock to read lock."""
        with self._upgrade_ready:
            self._writer_active = False
            self._readers += 1
            self._read_ready.notify_all()


# Context managers for easier use
class ReadLock:
    def __init__(self, rwlock: ReadWriteLock):
        self.rwlock = rwlock

    def __enter__(self):
        self.rwlock.acquire_read()
        return self

    def __exit__(self, *args):
        self.rwlock.release_read()


class WriteLock:
    def __init__(self, rwlock: ReadWriteLock):
        self.rwlock = rwlock

    def __enter__(self):
        self.rwlock.acquire_write()
        return self

    def __exit__(self, *args):
        self.rwlock.release_write()


# Example: Thread-safe cache with RWLock
class ThreadSafeCache:
    """Cache with high read concurrency, exclusive writes."""

    def __init__(self):
        self._data = {}
        self._lock = ReadWriteLock()

    def get(self, key: str) -> Optional[Any]:
        with ReadLock(self._lock):
            return self._data.get(key)

    def set(self, key: str, value: Any) -> None:
        with WriteLock(self._lock):
            self._data[key] = value

    def delete(self, key: str) -> bool:
        with WriteLock(self._lock):
            if key in self._data:
                del self._data[key]
                return True
            return False

    def get_or_compute(self, key: str, compute_func: Callable) -> Any:
        """Get value or compute and store (cache miss)."""
        # First try read lock
        with ReadLock(self._lock):
            if key in self._data:
                return self._data[key]

        # Cache miss - need write lock
        with WriteLock(self._lock):
            # Double-check after acquiring write lock
            if key in self._data:
                return self._data[key]
            value = compute_func()
            self._data[key] = value
            return value

    def items(self) -> list:
        with ReadLock(self._lock):
            return list(self._data.items())


# Example: Shared counter with RWLock
class SharedCounter:
    """Counter with concurrent reads, exclusive increments."""

    def __init__(self):
        self._value = 0
        self._lock = ReadWriteLock()

    def read(self) -> int:
        with ReadLock(self._lock):
            return self._value

    def increment(self) -> int:
        with WriteLock(self._lock):
            self._value += 1
            return self._value

    def add(self, n: int) -> int:
        with WriteLock(self._lock):
            self._value += n
            return self._value


def demo_basic_rwlock():
    print("--- Basic Read-Write Lock ---")
    lock = ReadWriteLock()
    results = []
    results_lock = threading.Lock()

    def reader(reader_id):
        for _ in range(5):
            lock.acquire_read()
            with results_lock:
                results.append(f"R{reader_id}-read")
            time.sleep(0.01)
            lock.release_read()
            time.sleep(0.02)

    def writer(writer_id):
        for _ in range(2):
            lock.acquire_write()
            with results_lock:
                results.append(f"W{writer_id}-write")
            time.sleep(0.03)
            lock.release_write()
            time.sleep(0.05)

    threads = [
        threading.Thread(target=reader, args=(1,)),
        threading.Thread(target=reader, args=(2,)),
        threading.Thread(target=writer, args=(1,)),
    ]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f"Operations: {results}")
    # Readers should run concurrently, writers exclusively


def demo_cache():
    print("\n--- Thread-Safe Cache ---")
    cache = ThreadSafeCache()

    def reader(key):
        for _ in range(10):
            val = cache.get(key)
            time.sleep(0.01)

    def writer(key):
        for i in range(5):
            cache.set(key, i)
            time.sleep(0.02)

    # Pre-populate
    cache.set("key1", "initial")

    threads = [
        threading.Thread(target=reader, args=("key1",)),
        threading.Thread(target=reader, args=("key1",)),
        threading.Thread(target=writer, args=("key1",)),
        threading.Thread(target=reader, args=("key2",)),  # Will miss
    ]

    start = time.time()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"Cache operations completed in {time.time() - start:.3f}s")
    print(f"Cache contents: {cache.items()}")


def demo_counter():
    print("\n--- Shared Counter ---")
    counter = SharedCounter()
    results = []

    def reader():
        for _ in range(50):
            results.append(('read', counter.read()))
            time.sleep(0.001)

    def writer():
        for _ in range(10):
            counter.increment()
            time.sleep(0.005)

    threads = [
        threading.Thread(target=reader) for _ in range(3)
    ] + [
        threading.Thread(target=writer) for _ in range(2)
    ]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f"Final value: {counter.read()}")
    print(f"Read samples: {results[:5]}...")


def demo_fair_vs_preference():
    print("\n--- Fair vs Writer-Preference ---")

    def test_lock(lock_class, name):
        lock = lock_class()
        read_starts = []
        write_starts = []
        events_lock = threading.Lock()

        def reader(i):
            lock.acquire_read()
            with events_lock:
                read_starts.append(time.time())
            time.sleep(0.02)
            lock.release_read()

        def writer(i):
            lock.acquire_write()
            with events_lock:
                write_starts.append(time.time())
            time.sleep(0.02)
            lock.release_write()

        threads = []
        for i in range(5):
            threads.append(threading.Thread(target=reader, args=(i,)))
        threads.append(threading.Thread(target=writer, args=(0,)))
        for i in range(5):
            threads.append(threading.Thread(target=reader, args=(i+5,)))

        start = time.time()
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        print(f"  {name}: completed in {time.time() - start:.3f}s")

    test_lock(ReadWriteLock, "Writer-preference")
    test_lock(ReadWriteLockFair, "Fair")


def demo_upgradable():
    print("\n--- Upgradable Read-Write Lock ---")
    lock = UpgradableReadWriteLock()
    log = []
    log_lock = threading.Lock()

    def reader_upgrader():
        lock.acquire_read()
        with log_lock:
            log.append("acquired read")
        time.sleep(0.05)

        # Upgrade to write
        lock.upgrade()
        with log_lock:
            log.append("upgraded to write")
        time.sleep(0.05)

        lock.release_write()
        with log_lock:
            log.append("released write")

    def reader():
        lock.acquire_read()
        with log_lock:
            log.append("reader acquired")
        time.sleep(0.03)
        lock.release_read()
        with log_lock:
            log.append("reader released")

    threads = [
        threading.Thread(target=reader_upgrader),
        threading.Thread(target=reader),
        threading.Thread(target=reader),
    ]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f"Log: {log}")


def demo_stamped_lock_pattern():
    print("\n--- Stamped Lock Pattern (Optimistic Reads) ---")
    # Simulating Java's StampedLock optimistic reads
    class StampedLock:
        def __init__(self):
            self._lock = threading.Lock()
            self._stamp = 0
            self._write_stamp = 0

        def try_optimistic_read(self) -> int:
            return self._stamp

        def validate(self, stamp: int) -> bool:
            with self._lock:
                return stamp == self._stamp and stamp == self._write_stamp

        def read_lock(self) -> int:
            with self._lock:
                self._stamp += 1
                return self._stamp

        def unlock_read(self, stamp: int) -> None:
            pass  # No-op for optimistic

        def write_lock(self) -> int:
            with self._lock:
                self._write_stamp += 1
                return self._write_stamp

        def unlock_write(self, stamp: int) -> None:
            pass

    sl = StampedLock()
    data = [0]

    def optimistic_reader():
        for _ in range(100):
            stamp = sl.try_optimistic_read()
            value = data[0]
            if sl.validate(stamp):
                pass  # Success
            else:
                # Fallback to pessimistic read
                stamp = sl.read_lock()
                value = data[0]
                sl.unlock_read(stamp)
            time.sleep(0.0001)

    def writer():
        for _ in range(10):
            stamp = sl.write_lock()
            data[0] += 1
            sl.unlock_write(stamp)
            time.sleep(0.001)

    threads = [
        threading.Thread(target=optimistic_reader) for _ in range(3)
    ] + [
        threading.Thread(target=writer)
    ]

    start = time.time()
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f"Completed in {time.time() - start:.3f}s, final value: {data[0]}")


def main():
    print("=" * 60)
    print("READER-WRITER LOCK")
    print("=" * 60)

    demo_basic_rwlock()
    demo_cache()
    demo_counter()
    demo_fair_vs_preference()
    demo_upgradable()
    demo_stamped_lock_pattern()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try reader-writer lock (or press Enter to skip):")
    try:
        lock = ReadWriteLock()
        data = {"value": 0}

        while True:
            print("\nCommands:")
            print("  r - acquire read lock")
            print("  R - release read lock")
            print("  w - acquire write lock")
            print("  W - release write lock")
            print("  s - show data")
            print("  x - exit")
            cmd = input("> ").strip()

            if not cmd: continue
            if cmd == 'r':
                lock.acquire_read()
                print(f"Read lock acquired, value={data['value']}")
            elif cmd == 'R':
                lock.release_read()
                print("Read lock released")
            elif cmd == 'w':
                lock.acquire_write()
                print("Write lock acquired")
            elif cmd == 'W':
                lock.release_write()
                print("Write lock released")
            elif cmd == 's':
                print(f"Data: {data}")
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()