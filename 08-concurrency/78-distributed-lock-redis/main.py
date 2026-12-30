"""
Distributed Lock with Redis - Redlock Algorithm

A distributed lock implementation using Redis for coordination
across multiple processes/machines.
"""

import time
import random
import threading
import uuid
from typing import Optional, List
from dataclasses import dataclass
from contextlib import contextmanager
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


# Mock Redis for demonstration (replace with redis-py in production)
class MockRedis:
    """In-memory mock of Redis for demonstration."""

    def __init__(self):
        self.data = {}
        self.expiry = {}
        self.lock = threading.Lock()

    def set(self, key: str, value: str, nx: bool = False, ex: int = None) -> bool:
        with self.lock:
            if nx and key in self.data:
                return False
            self.data[key] = value
            if ex:
                self.expiry[key] = time.time() + ex
            return True

    def get(self, key: str) -> Optional[str]:
        with self.lock:
            if key in self.expiry and time.time() > self.expiry[key]:
                del self.data[key]
                del self.expiry[key]
                return None
            return self.data.get(key)

    def delete(self, *keys) -> int:
        with self.lock:
            count = 0
            for key in keys:
                if key in self.data:
                    del self.data[key]
                    if key in self.expiry:
                        del self.expiry[key]
                    count += 1
            return count

    def eval(self, script: str, num_keys: int, *keys) -> any:
        """Simplified eval for Lua scripts."""
        # For demo, just implement the unlock script
        if "redis.call('get'" in script and "redis.call('del'" in script:
            key = keys[0]
            expected_value = keys[1] if len(keys) > 1 else ""
            with self.lock:
                if key in self.data and self.data[key] == expected_value:
                    del self.data[key]
                    if key in self.expiry:
                        del self.expiry[key]
                    return 1
            return 0
        return 0


@dataclass
class LockConfig:
    """Configuration for distributed lock."""
    ttl: int = 10  # Lock TTL in seconds
    retry_times: int = 3
    retry_delay: float = 0.2
    clock_drift_factor: float = 0.01


class Redlock:
    """
    Redlock Algorithm for distributed locks.

    Based on: http://redis.io/topics/distlock

    Algorithm:
    1. Try to acquire lock in majority of Redis instances
    2. Use random token as lock value
    3. Check total time < TTL
    4. Release with Lua script (atomic check-and-delete)
    """

    def __init__(self, redis_instances: List[MockRedis] = None, config: LockConfig = None):
        self.redis_instances = redis_instances or [MockRedis()]
        self.config = config or LockConfig()
        self.quorum = len(self.redis_instances) // 2 + 1

    def _get_token(self) -> str:
        """Generate unique lock token."""
        return str(uuid.uuid4())

    def _lock_instance(self, redis: MockRedis, resource: str, token: str, ttl: int) -> bool:
        """Try to acquire lock on single Redis instance."""
        return redis.set(resource, token, nx=True, ex=ttl)

    def _unlock_instance(self, redis: MockRedis, resource: str, token: str) -> bool:
        """Release lock on single Redis instance (atomic)."""
        # Lua script for atomic check-and-delete
        script = """
        if redis.call("get", KEYS[1]) == ARGV[1] then
            return redis.call("del", KEYS[1])
        else
            return 0
        end
        """
        try:
            result = redis.eval(script, 1, resource, token)
            return result == 1
        except:
            return False

    def acquire(self, resource: str, ttl: int = None) -> Optional[str]:
        """
        Acquire distributed lock.

        Returns:
            Lock token if successful, None otherwise
        """
        ttl = ttl or self.config.ttl
        token = self._get_token()

        for attempt in range(self.config.retry_times):
            start_time = time.time()
            acquired = 0

            # Try to acquire on all instances
            for redis in self.redis_instances:
                if self._lock_instance(redis, resource, token, ttl):
                    acquired += 1

            elapsed = time.time() - start_time
            # Account for clock drift
            validity_time = ttl - elapsed - (ttl * self.config.clock_drift_factor)

            if acquired >= self.quorum and validity_time > 0:
                logger.info(f"Lock acquired for {resource} (token={token[:8]}, validity={validity_time:.2f}s)")
                return token

            # Release any partial locks
            self._release_all(resource, token)

            # Wait before retry
            time.sleep(self.config.retry_delay)

        logger.warning(f"Failed to acquire lock for {resource} after {self.config.retry_times} attempts")
        return None

    def release(self, resource: str, token: str) -> bool:
        """Release distributed lock."""
        released = 0
        for redis in self.redis_instances:
            if self._unlock_instance(redis, resource, token):
                released += 1

        success = released >= self.quorum
        if success:
            logger.info(f"Lock released for {resource}")
        else:
            logger.warning(f"Lock release incomplete for {resource}")
        return success

    def _release_all(self, resource: str, token: str) -> None:
        """Release lock on all instances (best effort)."""
        for redis in self.redis_instances:
            self._unlock_instance(redis, resource, token)

    @contextmanager
    def lock(self, resource: str, ttl: int = None):
        """Context manager for lock."""
        token = self.acquire(resource, ttl)
        if token is None:
            raise RuntimeError(f"Could not acquire lock for {resource}")
        try:
            yield token
        finally:
            self.release(resource, token)


class SimpleDistributedLock:
    """
    Simpler single-Redis distributed lock.
    Good for single Redis instance deployments.
    """

    def __init__(self, redis: MockRedis, ttl: int = 10):
        self.redis = redis
        self.ttl = ttl

    def acquire(self, resource: str, token: str = None) -> Optional[str]:
        token = token or str(uuid.uuid4())
        if self.redis.set(resource, token, nx=True, ex=self.ttl):
            return token
        return None

    def release(self, resource: str, token: str) -> bool:
        script = """
        if redis.call("get", KEYS[1]) == ARGV[1] then
            return redis.call("del", KEYS[1])
        else
            return 0
        end
        """
        return self.redis.eval(script, 1, resource, token) == 1

    def extend(self, resource: str, token: str, additional_ttl: int) -> bool:
        """Extend lock TTL (if still owner)."""
        script = """
        if redis.call("get", KEYS[1]) == ARGV[1] then
            return redis.call("expire", KEYS[1], ARGV[2])
        else
            return 0
        end
        """
        return self.redis.eval(script, 1, resource, token, str(additional_ttl)) == 1

    @contextmanager
    def lock(self, resource: str):
        token = self.acquire(resource)
        if token is None:
            raise RuntimeError(f"Could not acquire lock for {resource}")
        try:
            yield token
        finally:
            self.release(resource, token)


# Example: Distributed task queue with locking
class DistributedTaskQueue:
    """Task queue with distributed locking for workers."""

    def __init__(self, redis: MockRedis):
        self.redis = redis
        self.queue_key = "task_queue"
        self.processing_key = "processing"
        self.lock = SimpleDistributedLock(redis, ttl=30)

    def enqueue(self, task: str) -> None:
        """Add task to queue."""
        self.redis.data.setdefault(self.queue_key, [])
        self.redis.data[self.queue_key].append(task)

    def dequeue(self, worker_id: str) -> Optional[str]:
        """Get next task with lock."""
        lock_name = f"lock:{self.queue_key}"

        with self.lock.lock(lock_name) as token:
            queue = self.redis.data.get(self.queue_key, [])
            if queue:
                task = queue.pop(0)
                # Track processing
                self.redis.data.setdefault(self.processing_key, {})
                self.redis.data[self.processing_key][task] = worker_id
                return task
        return None

    def complete(self, task: str) -> None:
        """Mark task as complete."""
        if self.processing_key in self.redis.data:
            self.redis.data[self.processing_key].pop(task, None)

    def get_stats(self) -> dict:
        return {
            'pending': len(self.redis.data.get(self.queue_key, [])),
            'processing': len(self.redis.data.get(self.processing_key, {}))
        }


# Demo functions
def demo_redlock():
    print("--- Redlock Algorithm ---")

    # Create multiple Redis instances (simulated)
    redis_instances = [MockRedis() for _ in range(5)]
    redlock = Redlock(redis_instances, LockConfig(ttl=5, retry_times=3))

    # Test lock acquisition
    token = redlock.acquire("my_resource")
    print(f"Acquired: {token is not None}")

    if token:
        # Try to acquire again (should fail)
        token2 = redlock.acquire("my_resource")
        print(f"Second acquire: {token2 is not None}")

        # Release
        redlock.release("my_resource", token)
        print("Released")

        # Now should be able to acquire
        token3 = redlock.acquire("my_resource")
        print(f"Third acquire: {token3 is not None}")
        if token3:
            redlock.release("my_resource", token3)


def demo_simple_lock():
    print("\n--- Simple Distributed Lock ---")

    redis = MockRedis()
    lock = SimpleDistributedLock(redis, ttl=5)

    # Basic usage
    token = lock.acquire("resource1")
    print(f"Acquired: {token is not None}")

    # Context manager
    with lock.lock("resource2") as token:
        print(f"In critical section with token: {token[:8]}")

    print("Released")


def demo_lock_extension():
    print("\n--- Lock Extension ---")

    redis = MockRedis()
    lock = SimpleDistributedLock(redis, ttl=2)

    token = lock.acquire("long_task")
    print(f"Acquired with 2s TTL")

    # Extend lock
    time.sleep(1)
    extended = lock.extend("long_task", token, 5)
    print(f"Extended: {extended}")

    # Check if still valid
    time.sleep(2)
    value = redis.get("long_task")
    print(f"Still locked: {value == token}")

    lock.release("long_task", token)


def demo_task_queue():
    print("\n--- Distributed Task Queue ---")

    redis = MockRedis()
    queue = DistributedTaskQueue(redis)

    # Enqueue tasks
    for i in range(10):
        queue.enqueue(f"task-{i}")

    print(f"Enqueued 10 tasks: {queue.get_stats()}")

    # Simulate multiple workers
    def worker(worker_id: str):
        completed = 0
        while True:
            task = queue.dequeue(worker_id)
            if task is None:
                break
            print(f"  {worker_id} processing {task}")
            time.sleep(0.05)  # Simulate work
            queue.complete(task)
            completed += 1
        return completed

    threads = [threading.Thread(target=worker, args=(f"W{i}",)) for i in range(3)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f"Final stats: {queue.get_stats()}")


def demo_lock_contention():
    print("\n--- Lock Contention ---")

    redis = MockRedis()
    lock = SimpleDistributedLock(redis, ttl=5)
    results = []

    def contender(contender_id: str):
        for i in range(3):
            token = lock.acquire("shared_resource")
            if token:
                results.append(f"{contender_id} got lock")
                time.sleep(0.01)
                lock.release("shared_resource", token)
            else:
                results.append(f"{contender_id} failed")
            time.sleep(0.01)

    threads = [threading.Thread(target=contender, args=(f"C{i}",)) for i in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f"Results: {results}")


def main():
    print("=" * 60)
    print("DISTRIBUTED LOCK WITH REDIS (REDLOCK)")
    print("=" * 60)

    demo_redlock()
    demo_simple_lock()
    demo_lock_extension()
    demo_task_queue()
    demo_lock_contention()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try distributed lock (or press Enter to skip):")
    try:
        redis = MockRedis()
        lock = SimpleDistributedLock(redis, ttl=10)

        while True:
            print("\nCommands:")
            print("  acquire resource - try to acquire lock")
            print("  release resource token - release lock")
            print("  extend resource token ttl - extend lock")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'acquire':
                resource = cmd[1] if len(cmd) > 1 else "test"
                token = lock.acquire(resource)
                print(f"Token: {token}" if token else "Failed")
            elif cmd[0] == 'release':
                resource, token = cmd[1], cmd[2]
                print("Released" if lock.release(resource, token) else "Failed")
            elif cmd[0] == 'extend':
                resource, token, ttl = cmd[1], cmd[2], int(cmd[3])
                print("Extended" if lock.extend(resource, token, ttl) else "Failed")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()