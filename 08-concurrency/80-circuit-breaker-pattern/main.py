"""
Circuit Breaker Pattern - Fault Tolerance

Circuit breaker prevents cascading failures by stopping requests to failing services
and allowing them time to recover.
"""

import time
import threading
import random
from typing: Callable, Any, Optional
from dataclasses import dataclass, field
from enum import Enum
from collections import deque
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class CircuitState(Enum):
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Failing, rejecting requests
    HALF_OPEN = "half_open"  # Testing if service recovered


@dataclass
class CircuitBreakerConfig:
    """Configuration for circuit breaker."""
    failure_threshold: int = 5  # Failures before opening
    success_threshold: int = 2  # Successes in half-open before closing
    timeout: float = 30.0  # Seconds before trying half-open
    excluded_exceptions: tuple = ()  # Exceptions that don't count as failures


@dataclass
class CircuitBreakerStats:
    """Statistics for monitoring."""
    total_calls: int = 0
    successful_calls: int = 0
    failed_calls: int = 0
    rejected_calls: int = 0
    state_changes: int = 0
    last_failure_time: float = 0
    last_success_time: float = 0


class CircuitBreaker:
    """
    Circuit Breaker Implementation.

    States:
    - CLOSED: Normal operation, count failures
    - OPEN: Short-circuit, reject all calls
    - HALF_OPEN: Allow test requests, evaluate recovery
    """

    def __init__(self, name: str, config: CircuitBreakerConfig = None):
        self.name = name
        self.config = config or CircuitBreakerConfig()
        self.state = CircuitState.CLOSED
        self.failure_count = 0
        self.success_count = 0
        self.last_state_change = time.monotonic()
        self.stats = CircuitBreakerStats()
        self.lock = threading.Lock()

    def call(self, func: Callable, *args, fallback: Callable = None, **kwargs) -> Any:
        """Execute function with circuit breaker protection."""
        with self.lock:
            self.stats.total_calls += 1

            if self.state == CircuitState.OPEN:
                if time.monotonic() - self.last_state_change >= self.config.timeout:
                    self._transition_to_half_open()
                else:
                    self.stats.rejected_calls += 1
                    if fallback:
                        return fallback(*args, **kwargs)
                    raise CircuitBreakerOpenError(f"Circuit {self.name} is OPEN")

            elif self.state == CircuitState.HALF_OPEN:
                pass  # Allow test request

        try:
            result = func(*args, **kwargs)
            self._on_success()
            return result
        except self.config.excluded_exceptions:
            self._on_success()  # Don't count as failure
            raise
        except Exception as e:
            self._on_failure()
            if fallback:
                return fallback(*args, **kwargs)
            raise

    def _on_success(self) -> None:
        with self.lock:
            self.stats.successful_calls += 1
            self.stats.last_success_time = time.monotonic()

            if self.state == CircuitState.HALF_OPEN:
                self.success_count += 1
                if self.success_count >= self.config.success_threshold:
                    self._transition_to_closed()
            elif self.state == CircuitState.CLOSED:
                self.failure_count = 0  # Reset on success

    def _on_failure(self) -> None:
        with self.lock:
            self.stats.failed_calls += 1
            self.stats.last_failure_time = time.monotonic()

            if self.state == CircuitState.HALF_OPEN:
                self._transition_to_open()
            elif self.state == CircuitState.CLOSED:
                self.failure_count += 1
                if self.failure_count >= self.config.failure_threshold:
                    self._transition_to_open()

    def _transition_to_open(self) -> None:
        self.state = CircuitState.OPEN
        self.last_state_change = time.monotonic()
        self.stats.state_changes += 1
        logger.warning(f"Circuit {self.name} OPENED")

    def _transition_to_half_open(self) -> None:
        self.state = CircuitState.HALF_OPEN
        self.success_count = 0
        self.last_state_change = time.monotonic()
        self.stats.state_changes += 1
        logger.info(f"Circuit {self.name} HALF_OPEN")

    def _transition_to_closed(self) -> None:
        self.state = CircuitState.CLOSED
        self.failure_count = 0
        self.success_count = 0
        self.last_state_change = time.monotonic()
        self.stats.state_changes += 1
        logger.info(f"Circuit {self.name} CLOSED")

    def get_state(self) -> CircuitState:
        with self.lock:
            if self.state == CircuitState.OPEN:
                if time.monotonic() - self.last_state_change >= self.config.timeout:
                    return CircuitState.HALF_OPEN
            return self.state

    def get_stats(self) -> dict:
        with self.lock:
            return {
                'name': self.name,
                'state': self.get_state().value,
                'failure_count': self.failure_count,
                'success_count': self.success_count,
                'total_calls': self.stats.total_calls,
                'successful': self.stats.successful_calls,
                'failed': self.stats.failed_calls,
                'rejected': self.stats.rejected_calls,
                'state_changes': self.stats.state_changes
            }

    def reset(self) -> None:
        with self.lock:
            self.state = CircuitState.CLOSED
            self.failure_count = 0
            self.success_count = 0
            self.stats = CircuitBreakerStats()


class CircuitBreakerOpenError(Exception):
    """Raised when circuit breaker is open."""
    pass


class AsyncCircuitBreaker:
    """Async version of circuit breaker."""

    def __init__(self, name: str, config: CircuitBreakerConfig = None):
        self.name = name
        self.config = config or CircuitBreakerConfig()
        self.state = CircuitState.CLOSED
        self.failure_count = 0
        self.success_count = 0
        self.last_state_change = time.monotonic()
        self.stats = CircuitBreakerStats()
        self.lock = asyncio.Lock()

    async def call(self, func: Callable, *args, fallback: Callable = None, **kwargs) -> Any:
        async with self.lock:
            self.stats.total_calls += 1

            if self.state == CircuitState.OPEN:
                if time.monotonic() - self.last_state_change >= self.config.timeout:
                    self._transition_to_half_open()
                else:
                    self.stats.rejected_calls += 1
                    if fallback:
                        return await fallback(*args, **kwargs) if asyncio.iscoroutinefunction(fallback) else fallback(*args, **kwargs)
                    raise CircuitBreakerOpenError(f"Circuit {self.name} is OPEN")

        try:
            if asyncio.iscoroutinefunction(func):
                result = await func(*args, **kwargs)
            else:
                result = func(*args, **kwargs)
            self._on_success()
            return result
        except self.config.excluded_exceptions:
            self._on_success()
            raise
        except Exception as e:
            self._on_failure()
            if fallback:
                return await fallback(*args, **kwargs) if asyncio.iscoroutinefunction(fallback) else fallback(*args, **kwargs)
            raise

    def _on_success(self) -> None:
        with self.lock:
            self.stats.successful_calls += 1
            self.stats.last_success_time = time.monotonic()
            if self.state == CircuitState.HALF_OPEN:
                self.success_count += 1
                if self.success_count >= self.config.success_threshold:
                    self._transition_to_closed()
            elif self.state == CircuitState.CLOSED:
                self.failure_count = 0

    def _on_failure(self) -> None:
        with self.lock:
            self.stats.failed_calls += 1
            self.stats.last_failure_time = time.monotonic()
            if self.state == CircuitState.HALF_OPEN:
                self._transition_to_open()
            elif self.state == CircuitState.CLOSED:
                self.failure_count += 1
                if self.failure_count >= self.config.failure_threshold:
                    self._transition_to_open()

    def _transition_to_open(self) -> None:
        self.state = CircuitState.OPEN
        self.last_state_change = time.monotonic()
        self.stats.state_changes += 1

    def _transition_to_half_open(self) -> None:
        self.state = CircuitState.HALF_OPEN
        self.success_count = 0
        self.last_state_change = time.monotonic()
        self.stats.state_changes += 1

    def _transition_to_closed(self) -> None:
        self.state = CircuitState.CLOSED
        self.failure_count = 0
        self.success_count = 0
        self.last_state_change = time.monotonic()
        self.stats.state_changes += 1


# Circuit breaker registry for managing multiple breakers
class CircuitBreakerRegistry:
    """Manage multiple circuit breakers."""

    def __init__(self):
        self.breakers: dict = {}
        self.lock = threading.Lock()

    def get_breaker(self, name: str, config: CircuitBreakerConfig = None) -> CircuitBreaker:
        with self.lock:
            if name not in self.breakers:
                self.breakers[name] = CircuitBreaker(name, config)
            return self.breakers[name]

    def get_all_stats(self) -> dict:
        with self.lock:
            return {name: cb.get_stats() for name, cb in self.breakers.items()}

    def reset_all(self) -> None:
        with self.lock:
            for cb in self.breakers.values():
                cb.reset()


# Decorator for easy use
def circuit_breaker(name: str, config: CircuitBreakerConfig = None):
    """Decorator to add circuit breaker to function."""
    registry = CircuitBreakerRegistry()
    breaker = registry.get_breaker(name, config)

    def decorator(func):
        def wrapper(*args, **kwargs):
            return breaker.call(func, *args, **kwargs)
        wrapper.circuit_breaker = breaker
        return wrapper
    return decorator


# Demo functions
import asyncio

def demo_basic():
    print("--- Basic Circuit Breaker ---")

    config = CircuitBreakerConfig(failure_threshold=3, timeout=2.0)
    cb = CircuitBreaker("test-service", config)

    def unreliable_service():
        if random.random() < 0.7:
            raise ConnectionError("Service unavailable")
        return "OK"

    def fallback():
        return "FALLBACK"

    print("Calling unreliable service 10 times:")
    for i in range(10):
        try:
            result = cb.call(unreliable_service, fallback=fallback)
            print(f"  Call {i+1}: {result}")
        except Exception as e:
            print(f"  Call {i+1}: ERROR - {e}")

    print(f"Stats: {cb.get_stats()}")

    print("\nWaiting for timeout...")
    time.sleep(2.5)

    print("Trying again:")
    for i in range(3):
        try:
            result = cb.call(unreliable_service, fallback=fallback)
            print(f"  Call {i+1}: {result}")
        except Exception as e:
            print(f"  Call {i+1}: ERROR - {e}")

    print(f"Final stats: {cb.get_stats()}")


def demo_async():
    print("\n--- Async Circuit Breaker ---")

    async def async_unreliable():
        await asyncio.sleep(0.01)
        if random.random() < 0.7:
            raise ConnectionError("Async service down")
        return "ASYNC OK"

    async def async_fallback():
        return "ASYNC FALLBACK"

    async def run_async_demo():
        config = CircuitBreakerConfig(failure_threshold=3, timeout=1.0)
        cb = AsyncCircuitBreaker("async-service", config)

        print("Async calls:")
        for i in range(8):
            try:
                result = await cb.call(async_unreliable, fallback=async_fallback)
                print(f"  {i+1}: {result}")
            except Exception as e:
                print(f"  {i+1}: ERROR - {e}")

        print(f"Stats: {cb.get_stats()}")

    asyncio.run(run_async_demo())


def demo_decorator():
    print("\n--- Circuit Breaker Decorator ---")

    @circuit_breaker("decorated-service", CircuitBreakerConfig(failure_threshold=2, timeout=1.0))
    def decorated_service():
        if random.random() < 0.6:
            raise ValueError("Decorated service error")
        return "DECORATED OK"

    def fallback():
        return "DECORATED FALLBACK"

    # We need to manually call with fallback
    breaker = CircuitBreakerRegistry().get_breaker("decorated-service")

    for i in range(5):
        try:
            result = breaker.call(decorated_service, fallback=fallback)
            print(f"  {i+1}: {result}")
        except Exception as e:
            print(f"  {i+1}: ERROR - {e}")

    print(f"Stats: {breaker.get_stats()}")


def demo_multiple_services():
    print("\n--- Multiple Services ---")

    registry = CircuitBreakerRegistry()

    services = {
        'payment': CircuitBreakerConfig(failure_threshold=3, timeout=2),
        'inventory': CircuitBreakerConfig(failure_threshold=2, timeout=1),
        'notification': CircuitBreakerConfig(failure_threshold=5, timeout=5),
    }

    breakers = {name: registry.get_breaker(name, config) for name, config in services.items()}

    def call_service(name: str):
        cb = breakers[name]
        if random.random() < 0.5:
            raise ConnectionError(f"{name} failed")
        return f"{name} OK"

    for _ in range(10):
        for name in services:
            try:
                result = breakers[name].call(call_service, name)
                print(f"  {name}: {result}")
            except:
                print(f"  {name}: FAILED")

    print("\nAll stats:")
    for name, stats in registry.get_all_stats().items():
        print(f"  {name}: {stats}")


def demo_monitoring():
    print("\n--- Monitoring & Alerting ---")

    cb = CircuitBreaker("monitored-service", CircuitBreakerConfig(failure_threshold=3))

    def flaky():
        if random.random() < 0.8:
            raise Exception("Flaky")
        return "OK"

    def fallback():
        return "FALLBACK"

    # Simulate load
    for i in range(20):
        cb.call(flaky, fallback=fallback)
        stats = cb.get_stats()

        # Alert on high failure rate
        if stats['total_calls'] > 5:
            failure_rate = stats['failed'] / stats['total_calls']
            if failure_rate > 0.5:
                print(f"  ALERT: High failure rate {failure_rate:.1%} for {cb.name}")

        # Alert on circuit open
        if stats['state'] == 'open':
            print(f"  ALERT: Circuit {cb.name} is OPEN!")

    print(f"Final: {cb.get_stats()}")


def main():
    print("=" * 60)
    print("CIRCUIT BREAKER PATTERN")
    print("=" * 60)

    demo_basic()
    demo_async()
    demo_decorator()
    demo_multiple_services()
    demo_monitoring()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try circuit breaker (or press Enter to skip):")
    try:
        cb = CircuitBreaker("interactive", CircuitBreakerConfig(failure_threshold=3, timeout=3))

        while True:
            print("\nCommands:")
            print("  call - make a call (random success/fail)")
            print("  success - force success")
            print("  fail - force failure")
            print("  stats - show stats")
            print("  reset - reset breaker")
            print("  x - exit")
            cmd = input("> ").strip()

            if not cmd: continue
            if cmd == 'call':
                def random_func():
                    if random.random() < 0.5:
                        raise Exception("Random fail")
                    return "OK"
                try:
                    result = cb.call(random_func, fallback=lambda: "FALLBACK")
                    print(f"  Result: {result}")
                except Exception as e:
                    print(f"  Error: {e}")
            elif cmd == 'success':
                def ok(): return "OK"
                print(cb.call(ok))
            elif cmd == 'fail':
                def fail(): raise Exception("Forced")
                try:
                    cb.call(fail, fallback=lambda: "FALLBACK")
                except: pass
            elif cmd == 'stats':
                print(cb.get_stats())
            elif cmd == 'reset':
                cb.reset()
                print("Reset")
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()