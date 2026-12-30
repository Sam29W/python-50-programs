"""
Rate Limiter - Token Bucket Algorithm

Token bucket is a rate limiting algorithm that allows bursts up to bucket capacity
while maintaining an average rate limit.
"""

import time
import threading
from typing: Optional, List
from dataclasses import dataclass, field
from collections import deque
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


@dataclass
class RateLimitConfig:
    """Configuration for rate limiter."""
    rate: float  # Tokens per second
    capacity: int  # Maximum bucket size
    initial_tokens: int = None  # Start with full bucket if None

    def __post_init__(self):
        if self.initial_tokens is None:
            self.initial_tokens = self.capacity


class TokenBucket:
    """
    Token Bucket Rate Limiter.

    Properties:
    - Allows bursts up to capacity
    - Smooths traffic to average rate
    - Thread-safe
    """

    def __init__(self, config: RateLimitConfig):
        self.rate = config.rate
        self.capacity = config.capacity
        self.tokens = float(config.initial_tokens)
        self.last_update = time.monotonic()
        self.lock = threading.Lock()

    def _refill(self) -> None:
        """Refill tokens based on elapsed time."""
        now = time.monotonic()
        elapsed = now - self.last_update
        self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)
        self.last_update = now

    def consume(self, tokens: int = 1, block: bool = True, timeout: float = None) -> bool:
        """
        Try to consume tokens.

        Args:
            tokens: Number of tokens to consume
            block: If True, wait for tokens
            timeout: Max time to wait (None = forever)

        Returns:
            True if tokens consumed, False otherwise
        """
        if tokens > self.capacity:
            raise ValueError(f"Requested {tokens} tokens exceeds capacity {self.capacity}")

        start_time = time.monotonic()

        while True:
            with self.lock:
                self._refill()
                if self.tokens >= tokens:
                    self.tokens -= tokens
                    return True

            if not block:
                return False

            # Calculate wait time
            with self.lock:
                self._refill()
                deficit = tokens - self.tokens
                wait_time = deficit / self.rate

            if timeout is not None:
                elapsed = time.monotonic() - start_time
                if elapsed + wait_time > timeout:
                    return False
                wait_time = min(wait_time, timeout - elapsed)

            time.sleep(wait_time)

    def try_consume(self, tokens: int = 1) -> bool:
        """Non-blocking consume."""
        return self.consume(tokens, block=False)

    def get_available(self) -> float:
        """Get current available tokens."""
        with self.lock:
            self._refill()
            return self.tokens

    def get_wait_time(self, tokens: int = 1) -> float:
        """Get estimated wait time for tokens."""
        with self.lock:
            self._refill()
            if self.tokens >= tokens:
                return 0.0
            return (tokens - self.tokens) / self.rate


class TokenBucketWithBurst(TokenBucket):
    """Token bucket with separate burst capacity."""

    def __init__(self, rate: float, capacity: int, burst_capacity: int = None):
        self.burst_capacity = burst_capacity or capacity * 2
        super().__init__(RateLimitConfig(rate, self.burst_capacity))
        # Normal capacity for sustained rate
        self.normal_capacity = capacity

    def _refill(self) -> None:
        now = time.monotonic()
        elapsed = now - self.last_update

        # Refill at normal rate up to normal capacity
        if self.tokens < self.normal_capacity:
            self.tokens = min(self.normal_capacity, self.tokens + elapsed * self.rate)
        # Burst refill at higher rate
        elif self.tokens < self.burst_capacity:
            self.tokens = min(self.burst_capacity, self.tokens + elapsed * self.rate * 2)

        self.last_update = now


class SlidingWindowRateLimiter:
    """
    Sliding Window Rate Limiter (more accurate than token bucket).
    Tracks individual requests in a time window.
    """

    def __init__(self, max_requests: int, window_seconds: float):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = deque()
        self.lock = threading.Lock()

    def is_allowed(self) -> bool:
        """Check if request is allowed."""
        with self.lock:
            now = time.monotonic()
            # Remove old requests
            while self.requests and self.requests[0] <= now - self.window_seconds:
                self.requests.popleft()

            if len(self.requests) < self.max_requests:
                self.requests.append(now)
                return True
            return False

    def get_wait_time(self) -> float:
        """Get time until next request allowed."""
        with self.lock:
            if len(self.requests) < self.max_requests:
                return 0.0
            now = time.monotonic()
            oldest = self.requests[0]
            return max(0.0, oldest + self.window_seconds - now)


class LeakyBucket:
    """
    Leaky Bucket Rate Limiter.
    Fixed output rate, queue for incoming requests.
    """

    def __init__(self, rate: float, capacity: int):
        self.rate = rate  # Leaks per second
        self.capacity = capacity
        self.water = 0.0
        self.last_leak = time.monotonic()
        self.lock = threading.Lock()

    def _leak(self) -> None:
        now = time.monotonic()
        elapsed = now - self.last_leak
        leaked = elapsed * self.rate
        self.water = max(0, self.water - leaked)
        self.last_leak = now

    def add(self, amount: float = 1.0) -> bool:
        """Add water (request) to bucket."""
        with self.lock:
            self._leak()
            if self.water + amount <= self.capacity:
                self.water += amount
                return True
            return False

    def get_wait_time(self, amount: float = 1.0) -> float:
        """Time until request can be added."""
        with self.lock:
            self._leak()
            if self.water + amount <= self.capacity:
                return 0.0
            return (self.water + amount - self.capacity) / self.rate


class HierarchicalTokenBucket:
    """
    Hierarchical Token Bucket (HTB) - for traffic shaping.
    Supports parent/child buckets with bandwidth allocation.
    """

    def __init__(self, rate: float, capacity: int, parent: 'HierarchicalTokenBucket' = None):
        self.rate = rate
        self.capacity = capacity
        self.parent = parent
        self.tokens = float(capacity)
        self.last_update = time.monotonic()
        self.children: List['HierarchicalTokenBucket'] = []
        self.lock = threading.Lock()

        if parent:
            parent.children.append(self)

    def _refill(self) -> None:
        now = time.monotonic()
        elapsed = now - self.last_update

        # Refill from parent if available
        if self.parent:
            parent_tokens = self.parent.consume(int(elapsed * self.rate), block=False)
            if parent_tokens:
                self.tokens = min(self.capacity, self.tokens + parent_tokens)
            else:
                # Parent exhausted, use local rate
                self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)
        else:
            self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)

        self.last_update = now

    def consume(self, tokens: int = 1, block: bool = True) -> bool:
        with self.lock:
            self._refill()
            if self.tokens >= tokens:
                self.tokens -= tokens
                return True

        if not block:
            return False

        # Wait for tokens
        while True:
            with self.lock:
                self._refill()
                if self.tokens >= tokens:
                    self.tokens -= tokens
                    return True
            time.sleep(0.01)


# Rate limiter for API endpoints
class APIRateLimiter:
    """Rate limiter with per-key tracking."""

    def __init__(self, default_rate: float, default_capacity: int):
        self.default_config = RateLimitConfig(default_rate, default_capacity)
        self.buckets: dict = {}
        self.lock = threading.Lock()

    def get_bucket(self, key: str, config: RateLimitConfig = None) -> TokenBucket:
        with self.lock:
            if key not in self.buckets:
                self.buckets[key] = TokenBucket(config or self.default_config)
            return self.buckets[key]

    def is_allowed(self, key: str, tokens: int = 1) -> bool:
        bucket = self.get_bucket(key)
        return bucket.try_consume(tokens)

    def consume(self, key: str, tokens: int = 1, block: bool = True, timeout: float = None) -> bool:
        bucket = self.get_bucket(key)
        return bucket.consume(tokens, block, timeout)

    def get_status(self, key: str) -> dict:
        bucket = self.get_bucket(key)
        return {
            'available': bucket.get_available(),
            'capacity': bucket.capacity,
            'rate': bucket.rate
        }

    def reset(self, key: str) -> None:
        with self.lock:
            if key in self.buckets:
                del self.buckets[key]


# Demo functions
def demo_token_bucket():
    print("--- Token Bucket ---")

    # 5 tokens/sec, capacity 10
    bucket = TokenBucket(RateLimitConfig(rate=5, capacity=10))

    # Burst test
    print("Burst consumption:")
    for i in range(12):
        result = bucket.try_consume(1)
        print(f"  Request {i+1}: {'Allowed' if result else 'Denied'} (tokens: {bucket.get_available():.1f})")

    # Wait for refill
    print("\nWaiting for refill...")
    time.sleep(1)
    print(f"After 1s: {bucket.get_available():.1f} tokens")

    # Steady consumption
    print("\nSteady consumption (1 per 0.2s):")
    for i in range(5):
        bucket.consume(1)
        print(f"  Request {i+1}: Allowed (tokens: {bucket.get_available():.1f})")
        time.sleep(0.2)


def demo_sliding_window():
    print("\n--- Sliding Window ---")

    # 5 requests per 2 seconds
    limiter = SlidingWindowRateLimiter(max_requests=5, window_seconds=2)

    print("Sending 7 requests rapidly:")
    for i in range(7):
        allowed = limiter.is_allowed()
        print(f"  Request {i+1}: {'Allowed' if allowed else 'Denied'} (wait: {limiter.get_wait_time():.2f}s)")

    print("\nWaiting 2 seconds...")
    time.sleep(2)

    print("After window expires:")
    for i in range(3):
        allowed = limiter.is_allowed()
        print(f"  Request {i+1}: {'Allowed' if allowed else 'Denied'}")


def demo_leaky_bucket():
    print("\n--- Leaky Bucket ---")

    # Leak 2 per second, capacity 5
    bucket = LeakyBucket(rate=2, capacity=5)

    print("Adding 7 requests rapidly:")
    for i in range(7):
        added = bucket.add(1)
        print(f"  Request {i+1}: {'Added' if added else 'Rejected'} (water: {bucket.water:.1f})")

    print("\nWaiting 1 second (2 leaks)...")
    time.sleep(1)

    print("Adding 3 more:")
    for i in range(3):
        added = bucket.add(1)
        print(f"  Request {i+1}: {'Added' if added else 'Rejected'} (water: {bucket.water:.1f})")


def demo_hierarchical():
    print("\n--- Hierarchical Token Bucket ---")

    # Root: 10 tokens/sec, capacity 20
    root = HierarchicalTokenBucket(rate=10, capacity=20)

    # Children: 5 tokens/sec each
    child1 = HierarchicalTokenBucket(rate=5, capacity=10, parent=root)
    child2 = HierarchicalTokenBucket(rate=5, capacity=10, parent=root)

    print("Child 1 consumes 8 tokens:")
    for i in range(8):
        result = child1.consume(1, block=False)
        print(f"  {i+1}: {'OK' if result else 'FAIL'}")

    print(f"Root tokens: {root.tokens:.1f}, Child1: {child1.tokens:.1f}, Child2: {child2.tokens:.1f}")

    print("\nChild 2 consumes 8 tokens:")
    for i in range(8):
        result = child2.consume(1, block=False)
        print(f"  {i+1}: {'OK' if result else 'FAIL'}")

    print(f"Root tokens: {root.tokens:.1f}, Child1: {child1.tokens:.1f}, Child2: {child2.tokens:.1f}")


def demo_api_limiter():
    print("\n--- API Rate Limiter ---")

    limiter = APIRateLimiter(default_rate=10, default_capacity=20)

    # Simulate API calls from different clients
    clients = ['client-A', 'client-B', 'client-C']

    print("Simulating API calls:")
    for i in range(15):
        client = clients[i % len(clients)]
        allowed = limiter.is_allowed(client)
        status = limiter.get_status(client)
        print(f"  Call {i+1} from {client}: {'OK' if allowed else 'RATE LIMITED'} (avail: {status['available']:.1f})")

    print("\nClient statuses:")
    for client in clients:
        print(f"  {client}: {limiter.get_status(client)}")


def demo_concurrent():
    print("\n--- Concurrent Access ---")

    bucket = TokenBucket(RateLimitConfig(rate=100, capacity=200))
    results = {'allowed': 0, 'denied': 0}
    results_lock = threading.Lock()

    def worker(worker_id: int):
        for _ in range(50):
            if bucket.try_consume(1):
                with results_lock:
                    results['allowed'] += 1
            else:
                with results_lock:
                    results['denied'] += 1

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(4)]
    start = time.time()
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    elapsed = time.time() - start
    print(f"4 threads x 50 requests in {elapsed:.3f}s")
    print(f"Allowed: {results['allowed']}, Denied: {results['denied']}")


def main():
    print("=" * 60)
    print("RATE LIMITER - TOKEN BUCKET")
    print("=" * 60)

    demo_token_bucket()
    demo_sliding_window()
    demo_leaky_bucket()
    demo_hierarchical()
    demo_api_limiter()
    demo_concurrent()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try rate limiter (or press Enter to skip):")
    try:
        bucket = TokenBucket(RateLimitConfig(rate=10, capacity=20))

        while True:
            print("\nCommands:")
            print("  c n - consume n tokens")
            print("  t n - try consume n tokens")
            print("  s - status")
            print("  w n - wait for n tokens")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'c':
                n = int(cmd[1]) if len(cmd) > 1 else 1
                print(f"Consumed: {bucket.consume(n)}")
            elif cmd[0] == 't':
                n = int(cmd[1]) if len(cmd) > 1 else 1
                print(f"Try consumed: {bucket.try_consume(n)}")
            elif cmd[0] == 's':
                print(f"Tokens: {bucket.get_available():.1f}/{bucket.capacity}")
            elif cmd[0] == 'w':
                n = int(cmd[1]) if len(cmd) > 1 else 1
                wait = bucket.get_wait_time(n)
                print(f"Wait time: {wait:.3f}s")
                if wait > 0:
                    time.sleep(wait)
                    bucket.consume(n)
                    print("Consumed after wait")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()