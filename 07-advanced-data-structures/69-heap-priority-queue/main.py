"""
Heap / Priority Queue - Binary Heap Implementation

A binary heap is a complete binary tree that satisfies the heap property.
Min-heap: parent <= children. Max-heap: parent >= children.
"""

from typing import List, Optional, Any, Callable, Tuple
from dataclasses import dataclass, field
import heapq


class BinaryHeap:
    """
    Binary Min-Heap implementation.

    Operations:
    - push(item): O(log n)
    - pop(): O(log n)
    - peek(): O(1)
    - decrease_key(index, new_value): O(log n)
    - merge(other): O(n)
    """

    def __init__(self, items: List[Any] = None, key: Callable[[Any], Any] = None):
        self.key = key or (lambda x: x)
        self._data: List[Any] = []
        self._positions: dict = {}  # item id -> index

        if items:
            for item in items:
                self.push(item)

    def _compare(self, i: int, j: int) -> bool:
        return self.key(self._data[i]) < self.key(self._data[j])

    def _swap(self, i: int, j: int) -> None:
        self._data[i], self._data[j] = self._data[j], self._data[i]
        # Update positions if items are trackable
        if hasattr(self._data[i], '__hash__'):
            self._positions[id(self._data[i])] = i
        if hasattr(self._data[j], '__hash__'):
            self._positions[id(self._data[j])] = j

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2
            if self._compare(index, parent):
                self._swap(index, parent)
                index = parent
            else:
                break

    def _sift_down(self, index: int) -> None:
        size = len(self._data)
        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and self._compare(left, smallest):
                smallest = left
            if right < size and self._compare(right, smallest):
                smallest = right

            if smallest != index:
                self._swap(index, smallest)
                index = smallest
            else:
                break

    def push(self, item: Any) -> None:
        self._data.append(item)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> Any:
        if not self._data:
            raise IndexError("pop from empty heap")

        min_item = self._data[0]
        last = self._data.pop()

        if self._data:
            self._data[0] = last
            self._sift_down(0)

        return min_item

    def peek(self) -> Any:
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def decrease_key(self, index: int, new_value: Any) -> None:
        """Decrease key at index (for min-heap)."""
        if index >= len(self._data):
            raise IndexError("index out of range")

        old_key = self.key(self._data[index])
        new_key = self.key(new_value)
        if new_key > old_key:
            raise ValueError("new key is larger than current key")

        self._data[index] = new_value
        self._sift_up(index)

    def remove(self, index: int) -> Any:
        """Remove item at index."""
        if index >= len(self._data):
            raise IndexError("index out of range")

        item = self._data[index]
        last = self._data.pop()

        if index < len(self._data):
            self._data[index] = last
            self._sift_up(index)
            self._sift_down(index)

        return item

    def __len__(self) -> int:
        return len(self._data)

    def __bool__(self) -> bool:
        return bool(self._data)

    def __iter__(self):
        return iter(self._data)


class MaxHeap(BinaryHeap):
    """Max-heap by negating keys."""

    def __init__(self, items: List[Any] = None, key: Callable[[Any], Any] = None):
        super().__init__(items, key)
        # Override key to negate
        original_key = self.key
        self.key = lambda x: -original_key(x)


class IndexedPriorityQueue:
    """
    Priority queue with O(1) access to items by key.
    Supports decrease/increase key operations.
    """

    def __init__(self):
        self._heap: List[Tuple[float, int, Any]] = []  # (priority, unique_id, item)
        self._entry_map: dict = {}  # item -> (priority, unique_id, item)
        self._counter = 0

    def push(self, item: Any, priority: float) -> None:
        if item in self._entry_map:
            self.update(item, priority)
            return

        entry = (priority, self._counter, item)
        self._entry_map[item] = entry
        heapq.heappush(self._heap, entry)
        self._counter += 1

    def pop(self) -> Tuple[Any, float]:
        while self._heap:
            priority, _, item = heapq.heappop(self._heap)
            if item in self._entry_map:
                del self._entry_map[item]
                return item, priority
        raise IndexError("pop from empty queue")

    def peek(self) -> Tuple[Any, float]:
        while self._heap:
            priority, _, item = self._heap[0]
            if item in self._entry_map:
                return item, priority
            else:
                heapq.heappop(self._heap)  # Remove stale entry
        raise IndexError("peek from empty queue")

    def update(self, item: Any, new_priority: float) -> None:
        if item not in self._entry_map:
            self.push(item, new_priority)
            return

        # Mark old entry as stale
        old_entry = self._entry_map[item]
        # Create new entry
        new_entry = (new_priority, self._counter, item)
        self._entry_map[item] = new_entry
        heapq.heappush(self._heap, new_entry)
        self._counter += 1

    def remove(self, item: Any) -> float:
        if item not in self._entry_map:
            raise KeyError("item not in queue")

        entry = self._entry_map.pop(item)
        priority = entry[0]
        # Note: old entry remains in heap but will be skipped
        return priority

    def __contains__(self, item: Any) -> bool:
        return item in self._entry_map

    def __len__(self) -> int:
        return len(self._entry_map)


class DaryHeap:
    """
    d-ary heap (generalization of binary heap).
    Each node has up to d children.
    """

    def __init__(self, d: int = 4, items: List[Any] = None, key: Callable[[Any], Any] = None):
        if d < 2:
            raise ValueError("d must be >= 2")
        self.d = d
        self.key = key or (lambda x: x)
        self._data: List[Any] = []

        if items:
            self._data = items[:]
            self._heapify()

    def _parent(self, i: int) -> int:
        return (i - 1) // self.d

    def _children(self, i: int) -> List[int]:
        return [self.d * i + j for j in range(1, self.d + 1)]

    def _compare(self, i: int, j: int) -> bool:
        return self.key(self._data[i]) < self.key(self._data[j])

    def _swap(self, i: int, j: int) -> None:
        self._data[i], self._data[j] = self._data[j], self._data[i]

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent = self._parent(index)
            if self._compare(index, parent):
                self._swap(index, parent)
                index = parent
            else:
                break

    def _sift_down(self, index: int) -> None:
        size = len(self._data)
        while True:
            smallest = index
            for child in self._children(index):
                if child < size and self._compare(child, smallest):
                    smallest = child

            if smallest != index:
                self._swap(index, smallest)
                index = smallest
            else:
                break

    def _heapify(self) -> None:
        for i in range((len(self._data) - 2) // self.d, -1, -1):
            self._sift_down(i)

    def push(self, item: Any) -> None:
        self._data.append(item)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> Any:
        if not self._data:
            raise IndexError("pop from empty heap")

        min_item = self._data[0]
        last = self._data.pop()

        if self._data:
            self._data[0] = last
            self._sift_down(0)

        return min_item

    def peek(self) -> Any:
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def __len__(self) -> int:
        return len(self._data)


class PairingHeap:
    """
    Pairing heap - simpler alternative to Fibonacci heap.
    Good practical performance for decrease-key operations.
    """

    @dataclass
    class Node:
        key: Any
        value: Any = None
        children: List['PairingHeap.Node'] = field(default_factory=list)
        parent: Optional['PairingHeap.Node'] = None

    def __init__(self):
        self._root: Optional[PairingHeap.Node] = None
        self._size = 0

    def _meld(self, a: Node, b: Node) -> Node:
        if a.key > b.key:
            a, b = b, a
        a.children.append(b)
        b.parent = a
        return a

    def _two_pass_merge(self, nodes: List[Node]) -> Optional[Node]:
        if not nodes:
            return None
        if len(nodes) == 1:
            return nodes[0]

        # First pass: pair adjacent nodes
        pairs = []
        for i in range(0, len(nodes), 2):
            if i + 1 < len(nodes):
                pairs.append(self._meld(nodes[i], nodes[i + 1]))
            else:
                pairs.append(nodes[i])

        # Second pass: merge from right to left
        result = pairs[-1]
        for node in reversed(pairs[:-1]):
            result = self._meld(node, result)

        return result

    def push(self, key: Any, value: Any = None) -> Node:
        node = PairingHeap.Node(key, value)
        if self._root is None:
            self._root = node
        else:
            self._root = self._meld(self._root, node)
        self._size += 1
        return node

    def pop(self) -> Tuple[Any, Any]:
        if self._root is None:
            raise IndexError("pop from empty heap")

        min_key = self._root.key
        min_value = self._root.value
        self._root = self._two_pass_merge(self._root.children)
        if self._root:
            self._root.parent = None
        self._size -= 1
        return min_key, min_value

    def peek(self) -> Tuple[Any, Any]:
        if self._root is None:
            raise IndexError("peek from empty heap")
        return self._root.key, self._root.value

    def decrease_key(self, node: Node, new_key: Any) -> None:
        if new_key > node.key:
            raise ValueError("new key is larger")

        node.key = new_key

        if node.parent:
            # Remove from parent's children
            node.parent.children.remove(node)
            node.parent = None
            # Meld with root
            self._root = self._meld(self._root, node)

    def __len__(self) -> int:
        return self._size


def heap_sort(arr: List[Any], key: Callable[[Any], Any] = None) -> List[Any]:
    """Heap sort using binary heap."""
    h = BinaryHeap(arr, key)
    result = []
    while h:
        result.append(h.pop())
    return result


def k_largest(arr: List[Any], k: int, key: Callable[[Any], Any] = None) -> List[Any]:
    """Find k largest elements using min-heap of size k."""
    if k <= 0:
        return []
    if k >= len(arr):
        return sorted(arr, key=key, reverse=True)

    key_func = key or (lambda x: x)
    heap = BinaryHeap(key=lambda x: -key_func(x))  # Max heap via negation

    for item in arr:
        heap.push(item)
        if len(heap) > k:
            heap.pop()

    result = []
    while heap:
        result.append(heap.pop())
    return result[::-1]  # Reverse to get descending order


def k_smallest(arr: List[Any], k: int, key: Callable[[Any], Any] = None) -> List[Any]:
    """Find k smallest elements using max-heap of size k."""
    if k <= 0:
        return []
    if k >= len(arr):
        return sorted(arr, key=key)

    key_func = key or (lambda x: x)
    heap = BinaryHeap(key=lambda x: -key_func(x))  # Max heap via negation

    for item in arr:
        heap.push(item)
        if len(heap) > k:
            heap.pop()

    result = []
    while heap:
        result.append(heap.pop())
    return result[::-1]


def median_maintenance(stream: List[int]) -> List[float]:
    """Running median using two heaps."""
    lower = MaxHeap()  # Max heap for lower half
    upper = BinaryHeap()  # Min heap for upper half
    medians = []

    for x in stream:
        if not lower or x <= lower.peek():
            lower.push(x)
        else:
            upper.push(x)

        # Rebalance
        if len(lower) > len(upper) + 1:
            upper.push(lower.pop())
        elif len(upper) > len(lower) + 1:
            lower.push(upper.pop())

        # Get median
        if len(lower) == len(upper):
            medians.append((lower.peek() + upper.peek()) / 2)
        elif len(lower) > len(upper):
            medians.append(float(lower.peek()))
        else:
            medians.append(float(upper.peek()))

    return medians


def main() -> None:
    print("=" * 60)
    print("HEAP / PRIORITY QUEUE")
    print("=" * 60)

    # Example 1: Basic binary heap
    print("\n--- Example 1: Binary Min-Heap ---")
    h = BinaryHeap()
    for x in [5, 2, 8, 1, 9, 3, 7, 4, 6]:
        h.push(x)

    print(f"Heap: {h._data}")
    print(f"Pop order: ", end="")
    while h:
        print(h.pop(), end=" ")
    print()

    # Example 2: Max heap
    print("\n--- Example 2: Max-Heap ---")
    max_h = MaxHeap()
    for x in [5, 2, 8, 1, 9, 3]:
        max_h.push(x)

    print(f"Pop order (max first): ", end="")
    while max_h:
        print(max_h.pop(), end=" ")
    print()

    # Example 3: Indexed Priority Queue
    print("\n--- Example 3: Indexed Priority Queue ---")
    pq = IndexedPriorityQueue()
    tasks = [("task1", 5), ("task2", 2), ("task3", 8), ("task4", 1)]

    for task, priority in tasks:
        pq.push(task, priority)

    print(f"Initial: {[(t, p) for t, p in [(item, pq._entry_map[item][0]) for item in pq._entry_map]]}")

    pq.update("task2", 0)  # Increase priority
    print(f"After updating task2 to priority 0: peek = {pq.peek()}")

    print("Pop order:")
    while pq:
        item, priority = pq.pop()
        print(f"  {item}: {priority}")

    # Example 4: d-ary heap
    print("\n--- Example 4: d-ary Heap ---")
    for d in [2, 3, 4, 8]:
        dh = DaryHeap(d=d)
        for x in [5, 2, 8, 1, 9, 3, 7, 4, 6]:
            dh.push(x)

        print(f"  d={d}: ", end="")
        while dh:
            print(dh.pop(), end=" ")
        print()

    # Example 5: Pairing heap
    print("\n--- Example 5: Pairing Heap ---")
    ph = PairingHeap()
    for k, v in [(5, 'e'), (2, 'b'), (8, 'h'), (1, 'a'), (9, 'i'), (3, 'c')]:
        ph.push(k, v)

    print("Pop order:")
    while ph:
        k, v = ph.pop()
        print(f"  {k}: {v}")

    # Example 6: Heap applications
    print("\n--- Example 6: K Largest/Smallest ---")
    arr = [5, 2, 8, 1, 9, 3, 7, 4, 6, 0]
    print(f"Array: {arr}")
    print(f"3 largest: {k_largest(arr, 3)}")
    print(f"4 smallest: {k_smallest(arr, 4)}")

    print("\n--- Example 7: Heap Sort ---")
    arr2 = [5, 2, 8, 1, 9, 3, 7, 4, 6]
    print(f"Original: {arr2}")
    print(f"Sorted: {heap_sort(arr2)}")

    print("\n--- Example 8: Running Median ---")
    stream = [5, 2, 8, 1, 9, 3, 7, 4, 6]
    medians = median_maintenance(stream)
    for i, (x, m) in enumerate(zip(stream, medians)):
        print(f"  After {x}: median = {m}")

    # Example 7: Dijkstra with heap
    print("\n--- Example 9: Dijkstra with Heap ---")

    graph = {
        0: [(1, 4), (2, 2)],
        1: [(2, 1), (3, 5)],
        2: [(3, 8), (4, 10)],
        3: [(4, 2)],
        4: []
    }

    n = 5
    dist = [float('inf')] * n
    dist[0] = 0
    pq = IndexedPriorityQueue()
    pq.push(0, 0)

    while pq:
        u, d = pq.pop()
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                pq.push(v, dist[v])

    print(f"Distances from 0: {dist}")

    # Example 8: Interactive
    print("\n--- Interactive Mode ---")
    print("Build your own heap (or press Enter to skip):")
    try:
        h = BinaryHeap()

        while True:
            print("\nCommands:")
            print("  p x - push x")
            print("  o - pop")
            print("  k - peek")
            print("  s - show heap")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'p':
                x = int(cmd[1])
                h.push(x)
                print(f"Pushed {x}")
            elif cmd[0] == 'o':
                if h:
                    print(f"Popped: {h.pop()}")
                else:
                    print("Empty")
            elif cmd[0] == 'k':
                if h:
                    print(f"Peek: {h.peek()}")
                else:
                    print("Empty")
            elif cmd[0] == 's':
                print(f"Heap: {h._data}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()