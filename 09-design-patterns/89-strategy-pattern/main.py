"""
Strategy Pattern - Algorithm Interchangeability

The Strategy pattern defines a family of algorithms, encapsulates each one,
and makes them interchangeable. Strategy lets the algorithm vary independently
from clients that use it.
"""

from abc import ABC, abstractmethod
from typing: List, Dict, Any, Callable, Optional
from dataclasses import dataclass, field
from enum import Enum
import time
import random


# Strategy Interface
class Strategy(ABC):
    @abstractmethod
    def execute(self, data: Any) -> Any:
        pass


# Concrete Strategies - Sorting
class SortStrategy(ABC):
    @abstractmethod
    def sort(self, data: List) -> List:
        pass


class QuickSort(SortStrategy):
    def sort(self, data: List) -> List:
        if len(data) <= 1:
            return data
        pivot = data[len(data) // 2]
        left = [x for x in data if x < pivot]
        middle = [x for x in data if x == pivot]
        right = [x for x in data if x > pivot]
        return self.sort(left) + middle + self.sort(right)


class MergeSort(SortStrategy):
    def sort(self, data: List) -> List:
        if len(data) <= 1:
            return data
        mid = len(data) // 2
        left = self.sort(data[:mid])
        right = self.sort(data[mid:])
        return self._merge(left, right)

    def _merge(self, left: List, right: List) -> List:
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result


class BubbleSort(SortStrategy):
    def sort(self, data: List) -> List:
        data = data.copy()
        n = len(data)
        for i in range(n):
            for j in range(0, n - i - 1):
                if data[j] > data[j + 1]:
                    data[j], data[j + 1] = data[j + 1], data[j]
        return data


class TimSort(SortStrategy):
    def sort(self, data: List) -> List:
        return sorted(data)  # Python's built-in Timsort


# Context for Sorting
class Sorter:
    def __init__(self, strategy: SortStrategy = None):
        self._strategy = strategy or QuickSort()

    def set_strategy(self, strategy: SortStrategy) -> None:
        self._strategy = strategy

    def sort(self, data: List) -> List:
        return self._strategy.sort(data)


# Concrete Strategies - Compression
class CompressionStrategy(ABC):
    @abstractmethod
    def compress(self, data: str) -> bytes:
        pass

    @abstractmethod
    def decompress(self, data: bytes) -> str:
        pass


class GzipCompression(CompressionStrategy):
    def compress(self, data: str) -> bytes:
        import gzip
        return gzip.compress(data.encode())

    def decompress(self, data: bytes) -> str:
        import gzip
        return gzip.decompress(data).decode()


class ZlibCompression(CompressionStrategy):
    def compress(self, data: str) -> bytes:
        import zlib
        return zlib.compress(data.encode())

    def decompress(self, data: bytes) -> str:
        import zlib
        return zlib.decompress(data).decode()


class LzmaCompression(CompressionStrategy):
    def compress(self, data: str) -> bytes:
        import lzma
        return lzma.compress(data.encode())

    def decompress(self, data: bytes) -> str:
        import lzma
        return lzma.decompress(data).decode()


class NoCompression(CompressionStrategy):
    def compress(self, data: str) -> bytes:
        return data.encode()

    def decompress(self, data: bytes) -> str:
        return data.decode()


# Concrete Strategies - Payment
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> Dict:
        pass


class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number: str, expiry: str, cvv: str):
        self.card_number = card_number
        self.expiry = expiry
        self.cvv = cvv

    def pay(self, amount: float) -> Dict:
        return {
            "method": "credit_card",
            "amount": amount,
            "card": self.card_number[-4:],
            "status": "approved",
            "transaction_id": f"cc_{random.randint(100000, 999999)}"
        }


class PayPalPayment(PaymentStrategy):
    def __init__(self, email: str, password: str):
        self.email = email
        self.password = password

    def pay(self, amount: float) -> Dict:
        return {
            "method": "paypal",
            "amount": amount,
            "email": self.email,
            "status": "completed",
            "transaction_id": f"pp_{random.randint(100000, 999999)}"
        }


class CryptoPayment(PaymentStrategy):
    def __init__(self, wallet_address: str):
        self.wallet_address = wallet_address

    def pay(self, amount: float) -> Dict:
        return {
            "method": "crypto",
            "amount": amount,
            "wallet": self.wallet_address[:10] + "...",
            "status": "confirmed",
            "transaction_id": f"crypto_{random.randint(100000, 999999)}"
        }


class BankTransferPayment(PaymentStrategy):
    def __init__(self, account_number: str, routing_number: str):
        self.account_number = account_number
        self.routing_number = routing_number

    def pay(self, amount: float) -> Dict:
        return {
            "method": "bank_transfer",
            "amount": amount,
            "account": self.account_number[-4:],
            "status": "pending",
            "transaction_id": f"bt_{random.randint(100000, 999999)}"
        }


# Concrete Strategies - Route Finding
class RouteStrategy(ABC):
    @abstractmethod
    def find_route(self, start: str, end: str, graph: Dict) -> List[str]:
        pass


class ShortestPathStrategy(RouteStrategy):
    def find_route(self, start: str, end: str, graph: Dict) -> List[str]:
        # Dijkstra's algorithm simplified
        import heapq
        distances = {node: float('inf') for node in graph}
        distances[start] = 0
        previous = {node: None for node in graph}
        pq = [(0, start)]

        while pq:
            dist, node = heapq.heappop(pq)
            if node == end:
                break
            if dist > distances[node]:
                continue
            for neighbor, weight in graph[node].items():
                new_dist = dist + weight
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = node
                    heapq.heappush(pq, (new_dist, neighbor))

        # Reconstruct path
        path = []
        current = end
        while current:
            path.append(current)
            current = previous[current]
        return path[::-1] if path[-1] == start else []


class FastestRouteStrategy(RouteStrategy):
    def find_route(self, start: str, end: str, graph: Dict) -> List[str]:
        # Consider traffic (simplified)
        import heapq
        distances = {node: float('inf') for node in graph}
        distances[start] = 0
        previous = {node: None for node in graph}
        pq = [(0, start)]

        while pq:
            dist, node = heapq.heappop(pq)
            if node == end:
                break
            if dist > distances[node]:
                continue
            for neighbor, weight in graph[node].items():
                # Simulate traffic factor
                traffic_factor = random.uniform(0.8, 1.5)
                new_dist = dist + weight * traffic_factor
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = node
                    heapq.heappush(pq, (new_dist, neighbor))

        path = []
        current = end
        while current:
            path.append(current)
            current = previous[current]
        return path[::-1] if path and path[-1] == start else []


class ScenicRouteStrategy(RouteStrategy):
    def find_route(self, start: str, end: str, graph: Dict) -> List[str]:
        # Prefer routes with more nodes (simplified)
        visited = set()
        path = []

        def dfs(node):
            if node == end:
                path.append(node)
                return True
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    if dfs(neighbor):
                        path.append(node)
                        return True
            return False

        dfs(start)
        return path[::-1]


# Function-based Strategies (Pythonic)
def quick_sort(data: List) -> List:
    if len(data) <= 1:
        return data
    pivot = data[len(data) // 2]
    return quick_sort([x for x in data if x < pivot]) + \
           [x for x in data if x == pivot] + \
           quick_sort([x for x in data if x > pivot])

def merge_sort(data: List) -> List:
    if len(data) <= 1:
        return data
    mid = len(data) // 2
    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result

def bubble_sort(data: List) -> List:
    data = data.copy()
    for i in range(len(data)):
        for j in range(len(data) - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


class FunctionSorter:
    def __init__(self, sort_func: Callable = quick_sort):
        self.sort_func = sort_func

    def sort(self, data: List) -> List:
        return self.sort_func(data)


# Strategy with Context Parameters
class ContextAwareStrategy(ABC):
    @abstractmethod
    def execute(self, data: Any, **context) -> Any:
        pass


class LoggingStrategy(ContextAwareStrategy):
    def __init__(self, wrapped: ContextAwareStrategy):
        self.wrapped = wrapped

    def execute(self, data: Any, **context) -> Any:
        print(f"[LOG] Executing with context: {context}")
        return self.wrapped.execute(data, **context)


class TimingStrategy(ContextAwareStrategy):
    def __init__(self, wrapped: ContextAwareStrategy):
        self.wrapped = wrapped

    def execute(self, data: Any, **context) -> Any:
        start = time.time()
        result = self.wrapped.execute(data, **context)
        print(f"[TIMING] Took {time.time() - start:.4f}s")
        return result


class CachingStrategy(ContextAwareStrategy):
    def __init__(self, wrapped: ContextAwareStrategy):
        self.wrapped = wrapped
        self.cache = {}

    def execute(self, data: Any, **context) -> Any:
        key = str(data) + str(context)
        if key in self.cache:
            print("[CACHE] Hit!")
            return self.cache[key]
        result = self.wrapped.execute(data, **context)
        self.cache[key] = result
        return result


class BaseStrategy(ContextAwareStrategy):
    def execute(self, data: Any, **context) -> Any:
        return f"Processed: {data}"


# Demo Functions
def demo_sorting_strategies():
    print("--- Sorting Strategies ---")

    data = [64, 34, 25, 12, 22, 11, 90, 5]
    print(f"Original: {data}")

    strategies = {
        "QuickSort": QuickSort(),
        "MergeSort": MergeSort(),
        "BubbleSort": BubbleSort(),
        "TimSort": TimSort()
    }

    for name, strategy in strategies.items():
        sorter = Sorter(strategy)
        start = time.time()
        result = sorter.sort(data)
        elapsed = time.time() - start
        print(f"  {name}: {result} ({elapsed:.6f}s)")

    # Function-based
    print("\nFunction-based strategies:")
    func_sorter = FunctionSorter(quick_sort)
    print(f"  QuickSort: {func_sorter.sort(data)}")
    func_sorter.sort_func = merge_sort
    print(f"  MergeSort: {func_sorter.sort(data)}")


def demo_compression_strategies():
    print("\n--- Compression Strategies ---")

    data = "This is a test string " * 100
    print(f"Original size: {len(data)} bytes")

    strategies = {
        "Gzip": GzipCompression(),
        "Zlib": ZlibCompression(),
        "LZMA": LzmaCompression(),
        "None": NoCompression()
    }

    for name, strategy in strategies.items():
        compressed = strategy.compress(data)
        decompressed = strategy.decompress(compressed)
        ratio = len(compressed) / len(data) * 100
        correct = decompressed == data
        print(f"  {name}: {len(compressed)} bytes ({ratio:.1f}%), Correct: {correct}")


def demo_payment_strategies():
    print("\n--- Payment Strategies ---")

    strategies = {
        "Credit Card": CreditCardPayment("1234567890123456", "12/25", "123"),
        "PayPal": PayPalPayment("user@example.com", "password"),
        "Crypto": CryptoPayment("0x1234567890abcdef1234567890abcdef12345678"),
        "Bank Transfer": BankTransferPayment("123456789", "987654321")
    }

    amount = 99.99
    for name, strategy in strategies.items():
        result = strategy.pay(amount)
        print(f"  {name}: {result}")


def demo_route_strategies():
    print("\n--- Route Finding Strategies ---")

    graph = {
        "A": {"B": 5, "C": 2},
        "B": {"A": 5, "C": 1, "D": 3},
        "C": {"A": 2, "B": 1, "D": 7},
        "D": {"B": 3, "C": 7, "E": 2},
        "E": {"D": 2}
    }

    strategies = {
        "Shortest Path": ShortestPathStrategy(),
        "Fastest (Traffic)": FastestRouteStrategy(),
        "Scenic": ScenicRouteStrategy()
    }

    for name, strategy in strategies.items():
        route = strategy.find_route("A", "E", graph)
        print(f"  {name}: {' -> '.join(route)}")


def demo_context_aware():
    print("\n--- Context-Aware Strategies ---")

    base = BaseStrategy()

    # Chain strategies
    strategy = LoggingStrategy(TimingStrategy(CachingStrategy(base)))

    print("First call:")
    result = strategy.execute("data1", user="alice", request_id=1)
    print(f"Result: {result}")

    print("\nSecond call (cached):")
    result = strategy.execute("data1", user="alice", request_id=1)
    print(f"Result: {result}")

    print("\nDifferent context:")
    result = strategy.execute("data2", user="bob", request_id=2)
    print(f"Result: {result}")


def demo_strategy_selection():
    print("\n--- Dynamic Strategy Selection ---")

    class AdaptiveSorter:
        def __init__(self):
            self.strategies = {
                "small": BubbleSort(),
                "medium": QuickSort(),
                "large": MergeSort(),
                "sorted": TimSort()
            }

        def sort(self, data: List) -> List:
            n = len(data)

            # Check if already sorted
            if all(data[i] <= data[i+1] for i in range(n-1)):
                strategy = self.strategies["sorted"]
            elif n < 20:
                strategy = self.strategies["small"]
            elif n < 1000:
                strategy = self.strategies["medium"]
            else:
                strategy = self.strategies["large"]

            print(f"  Selected {strategy.__class__.__name__} for size {n}")
            return strategy.sort(data)

    adaptive = AdaptiveSorter()

    for size in [10, 50, 5000]:
        data = [random.randint(1, 1000) for _ in range(size)]
        result = adaptive.sort(data)
        print(f"  Sorted {size} elements")


def main():
    print("=" * 60)
    print("STRATEGY PATTERN")
    print("=" * 60)

    demo_sorting_strategies()
    demo_compression_strategies()
    demo_payment_strategies()
    demo_route_strategies()
    demo_context_aware()
    demo_strategy_selection()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try strategy (or press Enter to skip):")
    try:
        sorter = Sorter()

        while True:
            print("\nCommands:")
            print("  sort data - sort using current strategy")
            print("  set name - set strategy (quick/merge/bubble/tim)")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'sort':
                data = list(map(int, cmd[1:])) if len(cmd) > 1 else [random.randint(1, 100) for _ in range(10)]
                print(f"Sorted: {sorter.sort(data)}")
            elif cmd[0] == 'set':
                name = cmd[1].lower()
                strategies = {
                    'quick': QuickSort(),
                    'merge': MergeSort(),
                    'bubble': BubbleSort(),
                    'tim': TimSort()
                }
                if name in strategies:
                    sorter.set_strategy(strategies[name])
                    print(f"Strategy set to {name}")
                else:
                    print("Unknown strategy")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()