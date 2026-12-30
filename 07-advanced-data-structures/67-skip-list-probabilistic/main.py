"""
Skip List - Probabilistic Balanced Search Structure

A skip list is a probabilistic data structure that allows fast search,
insertion, and deletion. It uses multiple layers of linked lists with
randomly chosen skip pointers.
"""

import random
from typing import Optional, List, Any, Iterator
from dataclasses import dataclass, field


@dataclass
class SkipNode:
    """Node in a skip list."""
    key: int
    value: Any = None
    forward: List[Optional['SkipNode']] = field(default_factory=list)

    def __str__(self):
        return f"{self.key}"


class SkipList:
    """
    Skip List with probabilistic balancing.

    Expected height: O(log n)
    Search/Insert/Delete: O(log n) expected
    """

    def __init__(self, max_level: int = 16, p: float = 0.5):
        self.max_level = max_level
        self.p = p
        self.level = 0
        self.header = SkipNode(key=-1, forward=[None] * max_level)
        self.size = 0

    def _random_level(self) -> int:
        level = 1
        while random.random() < self.p and level < self.max_level:
            level += 1
        return level

    def insert(self, key: int, value: Any = None) -> bool:
        """Insert key-value pair. Returns True if new key."""
        update = [None] * self.max_level
        current = self.header

        # Find position
        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].key < key:
                current = current.forward[i]
            update[i] = current

        current = current.forward[0]

        # Key exists, update value
        if current and current.key == key:
            current.value = value
            return False

        # Create new node
        new_level = self._random_level()
        if new_level > self.level:
            for i in range(self.level, new_level):
                update[i] = self.header
            self.level = new_level

        new_node = SkipNode(key, value, [None] * new_level)

        # Update pointers
        for i in range(new_level):
            new_node.forward[i] = update[i].forward[i]
            update[i].forward[i] = new_node

        self.size += 1
        return True

    def search(self, key: int) -> Optional[Any]:
        """Search for key, return value if found."""
        current = self.header
        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].key < key:
                current = current.forward[i]

        current = current.forward[0]
        if current and current.key == key:
            return current.value
        return None

    def delete(self, key: int) -> bool:
        """Delete key. Returns True if deleted."""
        update = [None] * self.max_level
        current = self.header

        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].key < key:
                current = current.forward[i]
            update[i] = current

        current = current.forward[0]

        if not current or current.key != key:
            return False

        # Remove node
        for i in range(self.level):
            if update[i].forward[i] != current:
                break
            update[i].forward[i] = current.forward[i]

        # Update level
        while self.level > 1 and self.header.forward[self.level - 1] is None:
            self.level -= 1

        self.size -= 1
        return True

    def find_min(self) -> Optional[int]:
        if self.header.forward[0]:
            return self.header.forward[0].key
        return None

    def find_max(self) -> Optional[int]:
        current = self.header
        for i in range(self.level - 1, -1, -1):
            while current.forward[i]:
                current = current.forward[i]
        return current.key if current != self.header else None

    def predecessor(self, key: int) -> Optional[int]:
        current = self.header
        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].key < key:
                current = current.forward[i]
        return current.key if current != self.header else None

    def successor(self, key: int) -> Optional[int]:
        current = self.header
        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].key <= key:
                current = current.forward[i]
        return current.key if current != self.header else None

    def rank(self, key: int) -> int:
        """Number of keys < key."""
        count = 0
        current = self.header
        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].key < key:
                current = current.forward[i]
                count += 1 << i  # Approximate
        # Exact count
        current = self.header.forward[0]
        exact = 0
        while current and current.key < key:
            exact += 1
            current = current.forward[0]
        return exact

    def select(self, k: int) -> Optional[int]:
        """k-th smallest (0-indexed)."""
        current = self.header.forward[0]
        for _ in range(k):
            if not current:
                return None
            current = current.forward[0]
        return current.key if current else None

    def range_query(self, low: int, high: int) -> List[Tuple[int, Any]]:
        result = []
        current = self.header
        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].key < low:
                current = current.forward[i]
        current = current.forward[0]
        while current and current.key <= high:
            result.append((current.key, current.value))
            current = current.forward[0]
        return result

    def inorder(self) -> List[int]:
        result = []
        current = self.header.forward[0]
        while current:
            result.append(current.key)
            current = current.forward[0]
        return result

    def height(self) -> int:
        return self.level

    def __len__(self) -> int:
        return self.size

    def print_list(self) -> None:
        print(f"Skip List (level={self.level}, size={self.size})")
        for i in range(self.level - 1, -1, -1):
            current = self.header.forward[i]
            keys = []
            while current:
                keys.append(str(current.key))
                current = current.forward[i]
            print(f"  Level {i}: {' -> '.join(keys)}")


class SkipListIndexable:
    """
    Skip List with exact order statistics using span counts.
    Each forward pointer stores the "span" (number of nodes skipped).
    """

    @dataclass
    class Node:
        key: int
        value: Any = None
        forward: List[Optional['SkipListIndexable.Node']] = field(default_factory=list)
        span: List[int] = field(default_factory=list)

    def __init__(self, max_level: int = 16, p: float = 0.5):
        self.max_level = max_level
        self.p = p
        self.level = 0
        self.header = self.Node(key=-1, forward=[None] * max_level, span=[0] * max_level)
        self.size = 0

    def _random_level(self) -> int:
        level = 1
        while random.random() < self.p and level < self.max_level:
            level += 1
        return level

    def insert(self, key: int, value: Any = None) -> bool:
        update = [None] * self.max_level
        rank = [0] * self.max_level
        current = self.header

        for i in range(self.level - 1, -1, -1):
            rank[i] = rank[i + 1] if i + 1 < self.max_level else 0
            while current.forward[i] and current.forward[i].key < key:
                rank[i] += current.span[i]
                current = current.forward[i]
            update[i] = current

        current = current.forward[0]
        if current and current.key == key:
            current.value = value
            return False

        new_level = self._random_level()
        if new_level > self.level:
            for i in range(self.level, new_level):
                update[i] = self.header
                rank[i] = 0
            self.level = new_level

        new_node = self.Node(key, value, [None] * new_level, [0] * new_level)

        for i in range(new_level):
            new_node.forward[i] = update[i].forward[i]
            update[i].forward[i] = new_node
            new_node.span[i] = update[i].span[i] - rank[i] + 1
            update[i].span[i] = rank[i] + 1

        for i in range(new_level, self.level):
            update[i].span[i] += 1

        self.size += 1
        return True

    def delete(self, key: int) -> bool:
        update = [None] * self.max_level
        current = self.header

        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].key < key:
                current = current.forward[i]
            update[i] = current

        current = current.forward[0]
        if not current or current.key != key:
            return False

        for i in range(self.level):
            if update[i].forward[i] != current:
                break
            update[i].span[i] += current.span[i] - 1
            update[i].forward[i] = current.forward[i]

        while self.level > 1 and self.header.forward[self.level - 1] is None:
            self.level -= 1

        self.size -= 1
        return True

    def rank(self, key: int) -> int:
        """Number of keys < key (exact)."""
        current = self.header
        rank = 0
        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.forward[i].key < key:
                rank += current.span[i]
                current = current.forward[i]
        return rank

    def select(self, k: int) -> Optional[int]:
        """k-th smallest (0-indexed)."""
        if k < 0 or k >= self.size:
            return None
        current = self.header
        for i in range(self.level - 1, -1, -1):
            while current.forward[i] and current.span[i] <= k:
                k -= current.span[i]
                current = current.forward[i]
        return current.forward[0].key if current.forward[0] else None


def main() -> None:
    print("=" * 60)
    print("SKIP LIST - PROBABILISTIC BALANCED STRUCTURE")
    print("=" * 60)

    # Example 1: Basic operations
    print("\n--- Example 1: Basic Skip List ---")
    sl = SkipList(max_level=8, p=0.5)

    keys = [10, 20, 30, 40, 50, 25, 5, 15, 35, 45]
    print(f"Inserting: {keys}")
    for k in keys:
        sl.insert(k, f"val_{k}")

    print(f"Inorder: {sl.inorder()}")
    print(f"Size: {len(sl)}, Height: {sl.height()}")
    sl.print_list()

    # Search
    print(f"\nSearch 25: {sl.search(25)}")
    print(f"Search 100: {sl.search(100)}")

    # Predecessor/Successor
    print(f"Predecessor of 30: {sl.predecessor(30)}")
    print(f"Successor of 30: {sl.successor(30)}")

    # Example 2: Deletion
    print("\n--- Example 2: Deletion ---")
    print(f"Before: {sl.inorder()}")
    sl.delete(30)
    print(f"After delete 30: {sl.inorder()}")
    sl.print_list()

    sl.delete(10)
    print(f"After delete 10: {sl.inorder()}")

    # Example 3: Range query
    print("\n--- Example 3: Range Query ---")
    range_res = sl.range_query(15, 35)
    print(f"Range [15, 35]: {range_res}")

    # Example 4: Stress test
    print("\n--- Example 4: Stress Test ---")
    import random
    random.seed(42)

    sl2 = SkipList(max_level=16, p=0.5)
    nums = list(range(5000))
    random.shuffle(nums)
    for n in nums:
        sl2.insert(n)

    print(f"5000 random inserts: size={len(sl2)}, height={sl2.height()}")
    print(f"Expected height: {math.log(len(sl2)) / math.log(1/0.5):.1f}")

    # Verify all elements
    inorder = sl2.inorder()
    print(f"Inorder correct: {inorder == sorted(inorder)}")

    # Random deletions
    to_delete = random.sample(nums, 2500)
    for d in to_delete:
        sl2.delete(d)
    print(f"After 2500 deletions: size={len(sl2)}, height={sl2.height()}")

    # Example 5: Indexable skip list
    print("\n--- Example 5: Indexable Skip List (Exact Rank/Select) ---")
    ili = SkipListIndexable(max_level=16, p=0.5)

    for k in [10, 20, 30, 40, 50, 25, 5, 15, 35, 45]:
        ili.insert(k, f"val_{k}")

    print(f"Inorder: {ili.inorder() if hasattr(ili, 'inorder') else 'N/A'}")
    print(f"Size: {len(ili)}")

    for k in range(len(ili)):
        print(f"  {k}-th: {ili.select(k)}")

    print(f"Rank of 25: {ili.rank(25)}")
    print(f"Rank of 30: {ili.rank(30)}")

    # Example 6: Comparison with BST
    print("\n--- Example 6: Skip List vs BST ---")

    class SimpleBST:
        class Node:
            def __init__(self, key):
                self.key = key
                self.left = None
                self.right = None
        def __init__(self):
            self.root = None
        def insert(self, key):
            if not self.root:
                self.root = self.Node(key)
                return
            node = self.root
            while True:
                if key < node.key:
                    if node.left: node = node.left
                    else: node.left = self.Node(key); break
                elif key > node.key:
                    if node.right: node = node.right
                    else: node.right = self.Node(key); break
                else: break
        def height(self):
            def h(node): return 0 if not node else 1 + max(h(node.left), h(node.right))
            return h(self.root)

    for n in [100, 1000, 5000]:
        random.seed(123)
        data = random.sample(range(n * 10), n)

        sl_test = SkipList(max_level=16, p=0.5)
        bst_test = SimpleBST()

        for x in data:
            sl_test.insert(x)
            bst_test.insert(x)

        print(f"  n={n}: SL height={sl_test.height()}, BST height={bst_test.height()}")

    # Example 7: Concurrent-like demo (not thread-safe, just showing concept)
    print("\n--- Example 7: Lock-Free Concept (Lock-Coupling) ---")
    print("Skip lists are well-suited for lock-free concurrent access")
    print("because modifications only affect local pointers.")

    # Example 8: Interactive
    print("\n--- Interactive Mode ---")
    print("Build your own skip list (or press Enter to skip):")
    try:
        sl = SkipList(max_level=16, p=0.5)

        while True:
            print("\nCommands:")
            print("  i key [value] - insert")
            print("  d key - delete")
            print("  s key - search")
            print("  r low high - range query")
            print("  p - print list")
            print("  o - inorder")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'i':
                key = int(cmd[1])
                val = cmd[2] if len(cmd) > 2 else f"val_{key}"
                sl.insert(key, val)
                print(f"Inserted {key}")
            elif cmd[0] == 'd':
                key = int(cmd[1])
                print("Deleted" if sl.delete(key) else "Not found")
            elif cmd[0] == 's':
                key = int(cmd[1])
                res = sl.search(key)
                print(f"Found: {res}" if res else "Not found")
            elif cmd[0] == 'r':
                low, high = int(cmd[1]), int(cmd[2])
                print(f"Range: {sl.range_query(low, high)}")
            elif cmd[0] == 'p':
                sl.print_list()
            elif cmd[0] == 'o':
                print(sl.inorder())
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


import math
if __name__ == "__main__":
    main()