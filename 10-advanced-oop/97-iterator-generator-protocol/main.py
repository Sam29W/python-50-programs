"""
Iterator and Generator Protocols - Custom Iteration

Iterators and generators provide a way to iterate over sequences of data
lazily, without loading everything into memory at once.
"""

from abc import ABC, abstractmethod
from typing: Any, Iterator, Generator, Iterable, List, Dict, Optional, TypeVar, Generic
from dataclasses import dataclass
from collections.abc import Iterator as IteratorABC
import itertools
import random


# Iterator Protocol Implementation
class Iterator(IteratorABC):
    """Base iterator class."""

    @abstractmethod
    def __next__(self) -> Any:
        pass

    def __iter__(self) -> Iterator:
        return self


# Custom Iterators
class CountdownIterator(Iterator):
    """Iterator that counts down from a starting number."""

    def __init__(self, start: int):
        self.current = start

    def __next__(self) -> int:
        if self.current < 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


class FibonacciIterator(Iterator):
    """Iterator that generates Fibonacci sequence."""

    def __init__(self, max_count: int = None):
        self.max_count = max_count
        self.count = 0
        self.a = 0
        self.b = 1

    def __next__(self) -> int:
        if self.max_count is not None and self.count >= self.max_count:
            raise StopIteration

        value = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count += 1
        return value


class CycleIterator(Iterator):
    """Iterator that cycles through a sequence."""

    def __init__(self, sequence: List[Any]):
        self.sequence = sequence
        self.index = 0

    def __next__(self) -> Any:
        if not self.sequence:
            raise StopIteration
        value = self.sequence[self.index]
        self.index = (self.index + 1) % len(self.sequence)
        return value


class FilterIterator(Iterator):
    """Iterator that filters another iterator."""

    def __init__(self, iterator: Iterator, predicate: Callable[[Any], bool]):
        self.iterator = iterator
        self.predicate = predicate

    def __next__(self) -> Any:
        while True:
            value = next(self.iterator)
            if self.predicate(value):
                return value


class MapIterator(Iterator):
    """Iterator that maps a function over another iterator."""

    def __init__(self, iterator: Iterator, func: Callable[[Any], Any]):
        self.iterator = iterator
        self.func = func

    def __next__(self) -> Any:
        value = next(self.iterator)
        return self.func(value)


class ZipIterator(Iterator):
    """Iterator that zips multiple iterators."""

    def __init__(self, *iterators: Iterator):
        self.iterators = iterators

    def __next__(self) -> tuple:
        return tuple(next(it) for it in self.iterators)


class ChainIterator(Iterator):
    """Iterator that chains multiple iterators."""

    def __init__(self, *iterators: Iterator):
        self.iterators = list(iterators)
        self.current = 0

    def __next__(self) -> Any:
        while self.current < len(self.iterators):
            try:
                return next(self.iterators[self.current])
            except StopIteration:
                self.current += 1
        raise StopIteration


# Iterable Protocol
class IterableContainer:
    """Container that implements iterable protocol."""

    def __init__(self, data: List[Any]):
        self.data = data

    def __iter__(self) -> Iterator:
        return iter(self.data)

    def __len__(self) -> int:
        return len(self.data)


# Custom Iterable with Custom Iterator
class RangeIterable:
    """Custom range-like iterable."""

    def __init__(self, start: int, stop: int, step: int = 1):
        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self) -> Iterator:
        return RangeIterator(self.start, self.stop, self.step)

    def __len__(self) -> int:
        if self.step > 0:
            return max(0, (self.stop - self.start + self.step - 1) // self.step)
        else:
            return max(0, (self.start - self.stop + abs(self.step) - 1) // abs(self.step))


class RangeIterator(Iterator):
    def __init__(self, start: int, stop: int, step: int = 1):
        self.current = start
        self.stop = stop
        self.step = step

    def __next__(self) -> int:
        if (self.step > 0 and self.current >= self.stop) or \
           (self.step < 0 and self.current <= self.stop):
            raise StopIteration
        value = self.current
        self.current += self.step
        return value


# Generator Functions
def fibonacci_generator(max_count: int = None) -> Generator[int, None, None]:
    """Generator that yields Fibonacci numbers."""
    a, b = 0, 1
    count = 0
    while max_count is None or count < max_count:
        yield a
        a, b = b, a + b
        count += 1


def countdown_generator(start: int) -> Generator[int, None, None]:
    """Generator that counts down."""
    for i in range(start, -1, -1):
        yield i


def file_line_generator(filepath: str) -> Generator[str, None, None]:
    """Generator that yields lines from a file."""
    with open(filepath, 'r') as f:
        for line in f:
            yield line.rstrip('\n')


def prime_generator(limit: int = None) -> Generator[int, None, None]:
    """Generator that yields prime numbers."""
    def is_prime(n: int) -> bool:
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    count = 0
    num = 2
    while limit is None or count < limit:
        if is_prime(num):
            yield num
            count += 1
        num += 1


def sliding_window_generator(iterable: Iterable, window_size: int) -> Generator[tuple, None, None]:
    """Generator that yields sliding windows."""
    iterator = iter(iterable)
    window = tuple(itertools.islice(iterator, window_size))
    if len(window) == window_size:
        yield window
    for item in iterator:
        window = window[1:] + (item,)
        yield window


def batch_generator(iterable: Iterable, batch_size: int) -> Generator[List, None, None]:
    """Generator that yields batches."""
    iterator = iter(iterable)
    while True:
        batch = list(itertools.islice(iterator, batch_size))
        if not batch:
            break
        yield batch


# Generator with send/throw/close
def coroutine_generator() -> Generator[None, int, str]:
    """Generator that acts as a coroutine."""
    total = 0
    count = 0
    try:
        while True:
            value = yield
            total += value
            count += 1
    except GeneratorExit:
        return f"Processed {count} values, total: {total}"


def running_average() -> Generator[float, int, None]:
    """Generator that yields running average."""
    total = 0
    count = 0
    while True:
        value = yield
        total += value
        count += 1
        yield total / count


# Async Generators
async def async_generator() -> Generator[int, None, None]:
    for i in range(5):
        await asyncio.sleep(0.1)
        yield i


async def async_file_reader(filepath: str) -> Generator[str, None, None]:
    # Simulated async file reading
    for i in range(5):
        await asyncio.sleep(0.01)
        yield f"Line {i+1}"


# Generator Expressions vs List Comprehensions
def demo_generator_expressions():
    print("--- Generator Expressions ---")

    # Generator expression
    gen = (x * x for x in range(10))
    print(f"Generator: {gen}")
    print(f"Values: {list(gen)}")

    # vs List comprehension
    lst = [x * x for x in range(10)]
    print(f"List: {lst}")

    # Memory efficiency
    import sys
    gen = (x for x in range(1000000))
    lst = [x for x in range(1000000)]
    print(f"Generator size: {sys.getsizeof(gen)} bytes")
    print(f"List size: {sys.getsizeof(lst)} bytes")


def demo_basic_iterators():
    print("\n--- Basic Iterators ---")

    # Countdown
    print("Countdown:")
    for i in CountdownIterator(5):
        print(f"  {i}")

    # Fibonacci
    print("\nFibonacci (10):")
    fib = FibonacciIterator(10)
    print(f"  {list(fib)}")

    # Cycle
    print("\nCycle (3 cycles):")
    cycle = CycleIterator(['A', 'B', 'C'])
    for _ in range(9):
        print(f"  {next(cycle)}", end=" ")
    print()


def demo_filter_map_zip():
    print("\n--- Filter, Map, Zip Iterators ---")

    numbers = iter(range(1, 11))

    # Filter even numbers
    even_iter = FilterIterator(numbers, lambda x: x % 2 == 0)
    print(f"Even numbers: {list(even_iter)}")

    # Map to squares
    numbers = iter(range(1, 6))
    square_iter = MapIterator(numbers, lambda x: x * x)
    print(f"Squares: {list(square_iter)}")

    # Zip multiple
    it1 = iter([1, 2, 3])
    it2 = iter(['a', 'b', 'c'])
    it3 = iter([10, 20, 30])
    zip_iter = ZipIterator(it1, it2, it3)
    print(f"Zipped: {list(zip_iter)}")


def demo_chain():
    print("\n--- Chain Iterator ---")

    it1 = iter([1, 2, 3])
    it2 = iter(['a', 'b'])
    it3 = iter([True, False])
    chain = ChainIterator(it1, it2, it3)
    print(f"Chained: {list(chain)}")


def demo_generators():
    print("\n--- Generator Functions ---")

    # Fibonacci
    print("Fibonacci (15):")
    print(f"  {list(fibonacci_generator(15))}")

    # Countdown
    print("\nCountdown:")
    print(f"  {list(countdown_generator(5))}")

    # Primes
    print("\nPrimes (10):")
    print(f"  {list(prime_generator(10))}")

    # Sliding window
    print("\nSliding window (size 3):")
    print(f"  {list(sliding_window_generator([1,2,3,4,5], 3))}")

    # Batching
    print("\nBatching (size 3):")
    print(f"  {list(batch_generator(range(10), 3))}")


def demo_coroutine_generators():
    print("\n--- Coroutine Generators ---")

    # Coroutine for summing
    coro = coroutine_generator()
    next(coro)  # Prime the coroutine

    coro.send(10)
    coro.send(20)
    coro.send(30)

    try:
        coro.close()
    except StopIteration as e:
        print(f"Result: {e.value}")

    # Running average
    avg = running_average()
    next(avg)  # Prime

    print("\nRunning average:")
    for i in [10, 20, 30, 40]:
        avg_val = avg.send(i)
        print(f"  After {i}: {avg_val}")


def demo_custom_iterable():
    print("\n--- Custom Iterable ---")

    # Range iterable
    r = RangeIterable(2, 10, 2)
    print(f"Range(2, 10, 2): {list(r)}")
    print(f"Length: {len(r)}")

    # Reverse range
    r2 = RangeIterable(10, 0, -2)
    print(f"Range(10, 0, -2): {list(r2)}")
    print(f"Length: {len(r2)}")


def demo_advanced_generators():
    print("\n--- Advanced Generators ---")

    # Generator that reads from file (simulated)
    def log_generator():
        logs = ["INFO: Start", "ERROR: Failed", "INFO: Retry", "INFO: Success"]
        for log in logs:
            yield log

    print("Log generator:")
    for log in log_generator():
        print(f"  {log}")

    # Generator with error handling
    def safe_divide(nums):
        for n in nums:
            try:
                yield 100 / n
            except ZeroDivisionError:
                yield float('inf')

    print("\nSafe divide:")
    print(f"  {list(safe_divide([10, 5, 0, 2]))}")

    # Generator pipeline
    def pipeline():
        # Stage 1: generate numbers
        nums = range(1, 11)
        # Stage 2: filter even
        evens = (x for x in nums if x % 2 == 0)
        # Stage 3: square
        squares = (x * x for x in evens)
        # Stage 4: take first 3
        for sq in itertools.islice(squares, 3):
            yield sq

    print(f"\nPipeline: {list(pipeline())}")


def demo_infinite_generators():
    print("\n--- Infinite Generators ---")

    # Infinite counter
    def counter():
        i = 0
        while True:
            yield i
            i += 1

    # Take first 10
    c = counter()
    print(f"First 10: {list(itertools.islice(c, 10))}")

    # Cycle
    print("\nCycling:")
    cycled = itertools.cycle(['A', 'B', 'C'])
    print(f"  {list(itertools.islice(cycled, 10))}")

    # Repeat
    print("\nRepeating:")
    repeated = itertools.repeat('X', 5)
    print(f"  {list(repeated)}")

    # Accumulate
    print("\nAccumulate:")
    print(f"  {list(itertools.accumulate([1, 2, 3, 4, 5]))}")


def demo_tree_traversal():
    print("\n--- Tree Traversal Generator ---")

    class TreeNode:
        def __init__(self, value: int):
            self.value = value
            self.left: Optional['TreeNode'] = None
            self.right: Optional['TreeNode'] = None

    def inorder_traversal(root: Optional[TreeNode]) -> Generator[int, None, None]:
        if root:
            yield from inorder_traversal(root.left)
            yield root.value
            yield from inorder_traversal(root.right)

    def preorder_traversal(root: Optional[TreeNode]) -> Generator[int, None, None]:
        if root:
            yield root.value
            yield from preorder_traversal(root.left)
            yield from preorder_traversal(root.right)

    def postorder_traversal(root: Optional[TreeNode]) -> Generator[int, None, None]:
        if root:
            yield from postorder_traversal(root.left)
            yield from postorder_traversal(root.right)
            yield root.value

    def level_order(root: Optional[TreeNode]) -> Generator[int, None, None]:
        if not root:
            return
        queue = [root]
        while queue:
            node = queue.pop(0)
            yield node.value
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    # Build tree
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.right.left = TreeNode(6)
    root.right.right = TreeNode(7)

    print(f"Inorder:   {list(inorder_traversal(root))}")
    print(f"Preorder:  {list(preorder_traversal(root))}")
    print(f"Postorder: {list(postorder_traversal(root))}")
    print(f"Level:     {list(level_order(root))}")


def main():
    print("=" * 60)
    print("ITERATOR AND GENERATOR PROTOCOLS")
    print("=" * 60)

    demo_generator_expressions()
    demo_basic_iterators()
    demo_filter_map_zip()
    demo_chain()
    demo_generators()
    demo_coroutine_generators()
    demo_custom_iterable()
    demo_advanced_generators()
    demo_infinite_generators()
    demo_tree_traversal()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try iterator/generator (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  gen name - run generator (fib/prime/countdown)")
            print("  iter name - run iterator (countdown/fib/cycle)")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'gen':
                if cmd[1] == 'fib':
                    print(list(fibonacci_generator(int(cmd[2]) if len(cmd) > 2 else 10)))
                elif cmd[1] == 'prime':
                    print(list(prime_generator(int(cmd[2]) if len(cmd) > 2 else 10)))
                elif cmd[1] == 'countdown':
                    print(list(countdown_generator(int(cmd[2]) if len(cmd) > 2 else 5)))
            elif cmd[0] == 'iter':
                if cmd[1] == 'countdown':
                    print(list(CountdownIterator(int(cmd[2]) if len(cmd) > 2 else 5)))
                elif cmd[1] == 'fib':
                    print(list(FibonacciIterator(int(cmd[2]) if len(cmd) > 2 else 10)))
                elif cmd[1] == 'cycle':
                    cycle = CycleIterator(['A', 'B', 'C'])
                    print([next(cycle) for _ in range(int(cmd[2]) if len(cmd) > 2 else 9)])
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


import asyncio
if __name__ == "__main__":
    main()