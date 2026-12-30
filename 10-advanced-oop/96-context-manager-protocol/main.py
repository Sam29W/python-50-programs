"""
Context Manager Protocol - Resource Management

Context managers provide a way to allocate and release resources precisely
when needed, using the `with` statement. They implement __enter__ and __exit__.
"""

from abc import ABC, abstractmethod
from typing: Any, Optional, Type, List, Dict, Callable
from dataclasses import dataclass
from contextlib import contextmanager, ContextDecorator, ExitStack
import time
import threading
import sqlite3
import os


# Basic Context Manager Class
class Timer:
    """Context manager for timing code blocks."""

    def __init__(self, name: str = "Timer"):
        self.name = name
        self.start_time = 0
        self.end_time = 0

    def __enter__(self):
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.end_time = time.perf_counter()
        elapsed = self.end_time - self.start_time
        print(f"[{self.name}] Elapsed: {elapsed:.6f}s")
        return False  # Don't suppress exceptions


class DatabaseConnection:
    """Context manager for database connections."""

    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        self.conn = None

    def __enter__(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        return self.conn

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            if exc_type is None:
                self.conn.commit()
            else:
                self.conn.rollback()
            self.conn.close()
        return False


class LockManager:
    """Context manager for thread locks."""

    def __init__(self, lock: threading.Lock = None):
        self.lock = lock or threading.Lock()
        self.acquired = False

    def __enter__(self):
        self.acquired = self.lock.acquire(blocking=True)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.acquired:
            self.lock.release()
        return False


class TemporaryDirectory:
    """Context manager for temporary directories."""

    def __init__(self, prefix: str = "tmp", base_path: str = None):
        self.prefix = prefix
        self.base_path = base_path or os.getcwd()
        self.path = None

    def __enter__(self):
        import tempfile
        self.path = tempfile.mkdtemp(prefix=self.prefix, dir=self.base_path)
        return self.path

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.path and os.path.exists(self.path):
            import shutil
            shutil.rmtree(self.path)
        return False


class FileTransaction:
    """Context manager for atomic file writes."""

    def __init__(self, filepath: str, mode: str = 'w'):
        self.filepath = filepath
        self.mode = mode
        self.temp_path = filepath + '.tmp'
        self.file = None

    def __enter__(self):
        self.file = open(self.temp_path, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        if exc_type is None:
            os.replace(self.temp_path, self.filepath)
        else:
            if os.path.exists(self.temp_path):
                os.remove(self.temp_path)
        return False


# Context Manager as Decorator
class ContextDecoratorExample(ContextDecorator):
    """Context manager that can also be used as decorator."""

    def __init__(self, name: str):
        self.name = name

    def __enter__(self):
        print(f"[{self.name}] Entering")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"[{self.name}] Exiting")
        return False


@ContextDecoratorExample("my_function")
def decorated_function():
    print("Inside decorated function")


# Context Manager for Resource Pool
class ResourcePool:
    """Context manager for pooled resources."""

    def __init__(self, factory: Callable, max_size: int = 5):
        self.factory = factory
        self.max_size = max_size
        self.available: List[Any] = []
        self.in_use: set = set()
        self.lock = threading.Lock()

    def acquire(self):
        with self.lock:
            if self.available:
                resource = self.available.pop()
            else:
                resource = self.factory()
            self.in_use.add(id(resource))
            return resource

    def release(self, resource):
        with self.lock:
            if id(resource) in self.in_use:
                self.in_use.remove(id(resource))
                if len(self.available) < self.max_size:
                    self.available.append(resource)
                else:
                    # Pool full, destroy resource
                    pass

    def __enter__(self):
        return self.acquire()

    def __exit__(self, exc_type, exc_val, exc_tb):
        # This is for when pool itself is used as context manager
        return False

    def get_resource(self):
        """Returns a context manager for a single resource."""
        return self._ResourceContext(self)

    class _ResourceContext:
        def __init__(self, pool):
            self.pool = pool
            self.resource = None

        def __enter__(self):
            self.resource = self.pool.acquire()
            return self.resource

        def __exit__(self, exc_type, exc_val, exc_tb):
            if self.resource:
                self.pool.release(self.resource)
            return False


# Context Manager for Nested Transactions
class NestedTransaction:
    """Context manager supporting nested transactions."""

    def __init__(self, connection):
        self.connection = connection
        self.savepoint_name = None
        self.level = 0

    def __enter__(self):
        self.level += 1
        if self.level == 1:
            self.connection.execute("BEGIN")
        else:
            self.savepoint_name = f"savepoint_{self.level}"
            self.connection.execute(f"SAVEPOINT {self.savepoint_name}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            if self.level == 1:
                self.connection.commit()
            else:
                self.connection.execute(f"RELEASE SAVEPOINT {self.savepoint_name}")
        else:
            if self.level == 1:
                self.connection.rollback()
            else:
                self.connection.execute(f"ROLLBACK TO SAVEPOINT {self.savepoint_name}")
        self.level -= 1
        return False


# Context Manager for Profiling
class Profiler:
    """Context manager for profiling code sections."""

    def __init__(self, name: str = "profile"):
        self.name = name
        self.stats = {}

    def __enter__(self):
        self.start_time = time.perf_counter()
        self.start_memory = self._get_memory()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.end_time = time.perf_counter()
        self.end_memory = self._get_memory()

        self.stats = {
            'name': self.name,
            'time': self.end_time - self.start_time,
            'memory_delta': self.end_memory - self.start_memory
        }

        print(f"[Profiler:{self.name}] Time: {self.stats['time']:.6f}s, "
              f"Memory: {self.stats['memory_delta']:.2f}MB")
        return False

    def _get_memory(self):
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024  # MB


# Context Manager for Configuration
class ConfigContext:
    """Context manager for temporary configuration changes."""

    def __init__(self, config: Dict, overrides: Dict):
        self.config = config
        self.overrides = overrides
        self.original = {}

    def __enter__(self):
        for key, value in self.overrides.items():
            if key in self.config:
                self.original[key] = self.config[key]
            self.config[key] = value
        return self.config

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Restore original values
        for key in self.overrides:
            if key in self.original:
                self.config[key] = self.original[key]
            else:
                del self.config[key]
        return False


# Async Context Manager
import asyncio

class AsyncTimer:
    """Async context manager for timing."""

    def __init__(self, name: str = "async_timer"):
        self.name = name

    async def __aenter__(self):
        self.start = time.perf_counter()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.perf_counter() - self.start
        print(f"[Async:{self.name}] Elapsed: {elapsed:.6f}s")
        return False


class AsyncDatabasePool:
    """Async context manager for database connection pool."""

    def __init__(self, max_size: int = 5):
        self.max_size = max_size
        self.pool = []
        self.lock = asyncio.Lock()

    async def __aenter__(self):
        async with self.lock:
            if self.pool:
                return self.pool.pop()
            # Create new connection (simulated)
            return {"id": len(self.pool) + 1, "connected": True}

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        # Return connection to pool
        return False


# ExitStack for Multiple Context Managers
class MultiResourceManager:
    """Manage multiple context managers with ExitStack."""

    def __init__(self):
        self.stack = ExitStack()
        self.resources = {}

    def add_resource(self, name: str, cm):
        resource = self.stack.enter_context(cm)
        self.resources[name] = resource
        return resource

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.stack.close()
        return False

    def get_resource(self, name: str):
        return self.resources.get(name)


# Context Manager for Redirecting stdout
class OutputCapture:
    """Context manager to capture stdout."""

    def __init__(self):
        self.original_stdout = None
        self.captured = []

    def __enter__(self):
        import sys
        from io import StringIO
        self.original_stdout = sys.stdout
        sys.stdout = StringIO()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        import sys
        self.captured = sys.stdout.getvalue().splitlines()
        sys.stdout = self.original_stdout
        return False

    def get_output(self) -> List[str]:
        return self.captured


# Context Manager for Rate Limiting
class RateLimiter:
    """Context manager for rate limiting."""

    def __init__(self, max_calls: int, period: float):
        self.max_calls = max_calls
        self.period = period
        self.calls = []
        self.lock = threading.Lock()

    def __enter__(self):
        with self.lock:
            now = time.time()
            # Remove old calls
            self.calls = [t for t in self.calls if now - t < self.period]

            if len(self.calls) >= self.max_calls:
                # Wait until we can make a call
                oldest = self.calls[0]
                wait_time = self.period - (time.time() - oldest)
                if wait_time > 0:
                    time.sleep(wait_time)

            self.calls.append(time.time())
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        return False


# Context Manager for Feature Flags
class FeatureFlag:
    """Context manager for temporary feature flag changes."""

    def __init__(self, flags: Dict[str, bool], **overrides):
        self.flags = flags
        self.overrides = overrides
        self.original = {}

    def __enter__(self):
        for key, value in self.overrides.items():
            self.original[key] = self.flags.get(key, False)
            self.flags[key] = value
        return self.flags

    def __exit__(self, exc_type, exc_val, exc_tb):
        for key, value in self.overrides.items():
            if key in self.original:
                self.flags[key] = self.original[key]
            else:
                del self.flags[key]
        return False


# Context Manager for Mocking Time
class TimeTravel:
    """Context manager for mocking time.time()."""

    def __init__(self, target_time: float):
        self.target_time = target_time
        self.original_time = time.time

    def __enter__(self):
        time.time = lambda: self.target_time
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        time.time = self.original_time
        return False


def demo_basic_context_managers():
    print("--- Basic Context Managers ---")

    # Timer
    with Timer("sleep_test"):
        time.sleep(0.1)

    # Database connection
    with DatabaseConnection() as conn:
        conn.execute("CREATE TABLE test (id INTEGER PRIMARY KEY, name TEXT)")
        conn.execute("INSERT INTO test (name) VALUES ('Alice')")
        conn.execute("INSERT INTO test (name) VALUES ('Bob')")
        cursor = conn.execute("SELECT * FROM test")
        for row in cursor:
            print(f"  DB Row: {dict(row)}")

    # Lock
    lock = threading.Lock()
    with LockManager(lock):
        print("  Lock acquired and released")

    # Temp directory
    with TemporaryDirectory(prefix="test_") as tmpdir:
        print(f"  Temp dir: {tmpdir}")
        # Create a file
        with open(os.path.join(tmpdir, "test.txt"), "w") as f:
            f.write("Hello")

    # File transaction
    with FileTransaction("output.txt") as f:
        f.write("Hello World\n")
        f.write("Atomic write!")
    # File only created on successful exit
    with open("output.txt") as f:
        print(f"  File content: {f.read()}")


def demo_context_decorator():
    print("\n--- Context Manager as Decorator ---")

    @ContextDecoratorExample("decorated")
    def my_function():
        print("Inside function")

    my_function()

    # Also works as context manager
    with ContextDecoratorExample("manual"):
        print("Inside context")


def demo_resource_pool():
    print("\n--- Resource Pool ---")

    def create_connection():
        return {"id": id(object()), "connected": True}

    pool = ResourcePool(create_connection, max_size=2)

    # Using pool as context manager for individual resources
    with pool.get_resource() as conn:
        print(f"Got connection: {conn}")

    with pool.get_resource() as conn:
        print(f"Got connection: {conn}")

    print(f"Pool available: {len(pool.available)}")


def demo_nested_transactions():
    print("\n--- Nested Transactions ---")

    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row

    with NestedTransaction(conn) as outer:
        conn.execute("CREATE TABLE test (id INTEGER, value TEXT)")
        conn.execute("INSERT INTO test (id, value) VALUES (1, 'outer')")

        with NestedTransaction(conn) as inner:
            conn.execute("INSERT INTO test (id, value) VALUES (2, 'inner')")
            # If we raise exception here, inner rolls back
            # raise Exception("Test")

        with NestedTransaction(conn) as inner2:
            conn.execute("INSERT INTO test (id, value) VALUES (3, 'inner2')")

    # Check results
    cursor = conn.execute("SELECT * FROM test")
    for row in cursor:
        print(f"  Row: {dict(row)}")
    conn.close()


def demo_profiler():
    print("\n--- Profiler ---")

    with Profiler("computation"):
        total = sum(i * i for i in range(100000))
        time.sleep(0.05)


def demo_config_context():
    print("\n--- Config Context ---")

    config = {"debug": False, "timeout": 30, "retries": 3}
    print(f"Original: {config}")

    with ConfigContext(config, {"debug": True, "timeout": 60}):
        print(f"Inside: {config}")

    print(f"After: {config}")


def demo_async_context():
    print("\n--- Async Context Managers ---")

    async def async_demo():
        async with AsyncTimer("async_task"):
            await asyncio.sleep(0.1)

        # Async pool
        pool = AsyncDatabasePool()
        async with pool as conn:
            print(f"Got async connection: {conn}")

    asyncio.run(async_demo())


def demo_exit_stack():
    print("\n--- ExitStack for Multiple Resources ---")

    with MultiResourceManager() as manager:
        db = manager.add_resource("db", DatabaseConnection())
        temp_dir = manager.add_resource("temp", TemporaryDirectory(prefix="stack_"))

        print(f"DB: {manager.get_resource('db')}")
        print(f"Temp: {manager.get_resource('temp')}")

    print("All resources cleaned up")


def demo_output_capture():
    print("\n--- Output Capture ---")

    with OutputCapture() as capture:
        print("This is captured")
        print("So is this")

    print(f"Captured: {capture.get_output()}")


def demo_rate_limiter():
    print("\n--- Rate Limiter ---")

    limiter = RateLimiter(max_calls=3, period=1.0)

    start = time.time()
    for i in range(5):
        with limiter:
            print(f"Call {i+1} at {time.time() - start:.2f}s")

    print(f"Total time: {time.time() - start:.2f}s")


def demo_feature_flags():
    print("\n--- Feature Flags ---")

    flags = {"new_ui": False, "beta_feature": False}
    print(f"Original: {flags}")

    with FeatureFlag(flags, new_ui=True, beta_feature=True):
        print(f"Inside: {flags}")

    print(f"After: {flags}")


def demo_time_travel():
    print("\n--- Time Travel ---")

    print(f"Current time: {time.time()}")

    with TimeTravel(1000000.0):
        print(f"Mocked time: {time.time()}")

    print(f"Restored time: {time.time()}")


def main():
    print("=" * 60)
    print("CONTEXT MANAGER PROTOCOL")
    print("=" * 60)

    demo_basic_context_managers()
    demo_context_decorator()
    demo_resource_pool()
    demo_nested_transactions()
    demo_profiler()
    demo_config_context()
    demo_async_context()
    demo_exit_stack()
    demo_output_capture()
    demo_rate_limiter()
    demo_feature_flags()
    demo_time_travel()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try context manager (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  timer name - time a block")
            print("  capture - capture output")
            print("  config key=value - temporary config")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'timer':
                name = cmd[1] if len(cmd) > 1 else "test"
                with Timer(name):
                    time.sleep(0.1)
            elif cmd[0] == 'capture':
                with OutputCapture() as cap:
                    print("Captured output")
                print(f"Captured: {cap.get_output()}")
            elif cmd[0] == 'config':
                config = {"debug": False, "timeout": 30}
                overrides = {}
                for part in cmd[1:]:
                    k, v = part.split('=')
                    overrides[k] = v if v != 'true' else True
                with ConfigContext(config, overrides) as cfg:
                    print(f"Config: {cfg}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


import os
import io
from io import StringIO

if __name__ == "__main__":
    main()