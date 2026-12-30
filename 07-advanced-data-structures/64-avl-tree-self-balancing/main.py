"""
AVL Tree - Self-Balancing Binary Search Tree

An AVL tree maintains balance by ensuring the heights of the two child subtrees
of any node differ by at most one. Rotations are used to restore balance.
"""

from typing import Optional, List, Generator
from dataclasses import dataclass
from enum import Enum


class RotationType(Enum):
    LEFT = "left"
    RIGHT = "right"
    LEFT_RIGHT = "left-right"
    RIGHT_LEFT = "right-left"


@dataclass
class AVLNode:
    """Node in AVL tree."""
    key: int
    value: any = None
    left: Optional['AVLNode'] = None
    right: Optional['AVLNode'] = None
    height: int = 1
    size: int = 1  # Size of subtree rooted at this node

    def __str__(self):
        return f"{self.key}(h={self.height}, sz={self.size})"


class AVLTree:
    """
    AVL Tree implementation with:
    - Insert, delete, search
    - Rotations for balancing
    - Order statistics (k-th smallest, rank)
    - Range queries
    """

    def __init__(self):
        self.root: Optional[AVLNode] = None
        self._rotations = 0

    def _height(self, node: Optional[AVLNode]) -> int:
        return node.height if node else 0

    def _size(self, node: Optional[AVLNode]) -> int:
        return node.size if node else 0

    def _update(self, node: AVLNode) -> None:
        node.height = 1 + max(self._height(node.left), self._height(node.right))
        node.size = 1 + self._size(node.left) + self._size(node.right)

    def _balance_factor(self, node: Optional[AVLNode]) -> int:
        if not node:
            return 0
        return self._height(node.left) - self._height(node.right)

    def _rotate_right(self, y: AVLNode) -> AVLNode:
        """Right rotation: y becomes right child of x."""
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        self._update(y)
        self._update(x)

        self._rotations += 1
        return x

    def _rotate_left(self, x: AVLNode) -> AVLNode:
        """Left rotation: x becomes left child of y."""
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        self._update(x)
        self._update(y)

        self._rotations += 1
        return y

    def _rebalance(self, node: AVLNode) -> AVLNode:
        """Rebalance node after insert/delete."""
        self._update(node)
        balance = self._balance_factor(node)

        # Left heavy
        if balance > 1:
            if self._balance_factor(node.left) < 0:
                # Left-Right case
                node.left = self._rotate_left(node.left)
                return self._rotate_right(node)
            else:
                # Left-Left case
                return self._rotate_right(node)

        # Right heavy
        if balance < -1:
            if self._balance_factor(node.right) > 0:
                # Right-Left case
                node.right = self._rotate_right(node.right)
                return self._rotate_left(node)
            else:
                # Right-Right case
                return self._rotate_left(node)

        return node

    def insert(self, key: int, value: any = None) -> bool:
        """Insert key-value pair. Returns True if new key."""
        def _insert(node: Optional[AVLNode], key: int, value: any) -> AVLNode:
            if not node:
                return AVLNode(key, value)

            if key < node.key:
                node.left = _insert(node.left, key, value)
            elif key > node.key:
                node.right = _insert(node.right, key, value)
            else:
                # Key exists, update value
                node.value = value
                return node

            return self._rebalance(node)

        new_root = _insert(self.root, key, value)
        if new_root != self.root:
            self.root = new_root
        return new_root != self.root or not self.search(key)

    def delete(self, key: int) -> bool:
        """Delete key. Returns True if deleted."""
        def _delete(node: Optional[AVLNode], key: int) -> Optional[AVLNode]:
            if not node:
                return None

            if key < node.key:
                node.left = _delete(node.left, key)
            elif key > node.key:
                node.right = _delete(node.right, key)
            else:
                # Found node to delete
                if not node.left:
                    return node.right
                elif not node.right:
                    return node.left
                else:
                    # Two children: replace with inorder successor
                    successor = self._min_node(node.right)
                    node.key = successor.key
                    node.value = successor.value
                    node.right = _delete(node.right, successor.key)

            if node:
                return self._rebalance(node)
            return None

        old_root = self.root
        self.root = _delete(self.root, key)
        return old_root != self.root

    def _min_node(self, node: AVLNode) -> AVLNode:
        while node.left:
            node = node.left
        return node

    def _max_node(self, node: AVLNode) -> AVLNode:
        while node.right:
            node = node.right
        return node

    def search(self, key: int) -> Optional[any]:
        """Search for key, return value if found."""
        node = self.root
        while node:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return node.value
        return None

    def find_min(self) -> Optional[int]:
        """Return minimum key."""
        if not self.root:
            return None
        return self._min_node(self.root).key

    def find_max(self) -> Optional[int]:
        """Return maximum key."""
        if not self.root:
            return None
        return self._max_node(self.root).key

    def predecessor(self, key: int) -> Optional[int]:
        """Find largest key < given key."""
        pred = None
        node = self.root
        while node:
            if key <= node.key:
                node = node.left
            else:
                pred = node.key
                node = node.right
        return pred

    def successor(self, key: int) -> Optional[int]:
        """Find smallest key > given key."""
        succ = None
        node = self.root
        while node:
            if key >= node.key:
                node = node.right
            else:
                succ = node.key
                node = node.left
        return succ

    def rank(self, key: int) -> int:
        """Number of keys strictly less than key (0-indexed)."""
        def _rank(node: Optional[AVLNode], key: int) -> int:
            if not node:
                return 0
            if key <= node.key:
                return _rank(node.left, key)
            else:
                return 1 + self._size(node.left) + _rank(node.right, key)
        return _rank(self.root, key)

    def select(self, k: int) -> Optional[int]:
        """Return k-th smallest key (0-indexed)."""
        def _select(node: Optional[AVLNode], k: int) -> Optional[int]:
            if not node:
                return None
            left_size = self._size(node.left)
            if k < left_size:
                return _select(node.left, k)
            elif k == left_size:
                return node.key
            else:
                return _select(node.right, k - left_size - 1)
        return _select(self.root, k)

    def range_query(self, low: int, high: int) -> List[int]:
        """Return all keys in [low, high]."""
        result = []
        def _range(node: Optional[AVLNode]):
            if not node:
                return
            if low < node.key:
                _range(node.left)
            if low <= node.key <= high:
                result.append(node.key)
            if node.key < high:
                _range(node.right)
        _range(self.root)
        return result

    def range_count(self, low: int, high: int) -> int:
        """Count keys in [low, high]."""
        return self.rank(high + 1) - self.rank(low)

    def inorder(self) -> List[int]:
        """Inorder traversal (sorted keys)."""
        result = []
        def _inorder(node: Optional[AVLNode]):
            if node:
                _inorder(node.left)
                result.append(node.key)
                _inorder(node.right)
        _inorder(self.root)
        return result

    def preorder(self) -> List[int]:
        """Preorder traversal."""
        result = []
        def _preorder(node: Optional[AVLNode]):
            if node:
                result.append(node.key)
                _preorder(node.left)
                _preorder(node.right)
        _preorder(self.root)
        return result

    def height(self) -> int:
        return self._height(self.root)

    def size(self) -> int:
        return self._size(self.root)

    def is_balanced(self) -> bool:
        """Verify AVL property."""
        def check(node: Optional[AVLNode]) -> bool:
            if not node:
                return True
            if abs(self._balance_factor(node)) > 1:
                return False
            return check(node.left) and check(node.right)
        return check(self.root)

    def print_tree(self) -> None:
        """Print tree structure."""
        def _print(node: Optional[AVLNode], prefix: str, is_left: bool):
            if node:
                print(f"{prefix}{'├── ' if is_left else '└── '}{node}")
                _print(node.left, prefix + ("│   " if is_left else "    "), True)
                _print(node.right, prefix + ("│   " if is_left else "    "), False)

        print(f"AVL Tree (size={self.size()}, height={self.height()}, rotations={self._rotations})")
        _print(self.root, "", False)

    def get_rotations(self) -> int:
        return self._rotations

    def reset_rotations(self) -> None:
        self._rotations = 0


def main() -> None:
    print("=" * 60)
    print("AVL TREE - SELF-BALANCING BST")
    print("=" * 60)

    # Example 1: Basic operations
    print("\n--- Example 1: Basic Operations ---")
    avl = AVLTree()

    keys = [10, 20, 30, 40, 50, 25, 5, 15, 35, 45]
    print(f"Inserting: {keys}")
    for k in keys:
        avl.insert(k, f"value_{k}")

    print(f"Inorder (sorted): {avl.inorder()}")
    print(f"Preorder: {avl.preorder()}")
    print(f"Size: {avl.size()}, Height: {avl.height()}, Balanced: {avl.is_balanced()}")
    print(f"Rotations: {avl.get_rotations()}")

    avl.print_tree()

    # Search
    print(f"\nSearch 25: {avl.search(25)}")
    print(f"Search 100: {avl.search(100)}")

    # Min/Max
    print(f"Min: {avl.find_min()}, Max: {avl.find_max()}")

    # Predecessor/Successor
    print(f"Predecessor of 30: {avl.predecessor(30)}")
    print(f"Successor of 30: {avl.successor(30)}")

    # Example 2: Order statistics
    print("\n--- Example 2: Order Statistics ---")
    print(f"Rank of 25: {avl.rank(25)} (keys < 25)")
    print(f"Rank of 30: {avl.rank(30)}")

    for k in range(avl.size()):
        print(f"  {k}-th smallest: {avl.select(k)}")

    # Range queries
    print(f"\nRange [15, 35]: {avl.range_query(15, 35)}")
    print(f"Count in [15, 35]: {avl.range_count(15, 35)}")

    # Example 3: Deletion
    print("\n--- Example 3: Deletion ---")
    print(f"Before delete: {avl.inorder()}")
    avl.delete(30)
    print(f"After delete 30: {avl.inorder()}")
    print(f"Balanced: {avl.is_balanced()}")

    avl.delete(10)
    print(f"After delete 10: {avl.inorder()}")

    avl.delete(5)
    print(f"After delete 5: {avl.inorder()}")

    # Example 4: Large insertions (stress test)
    print("\n--- Example 4: Stress Test (1000 insertions) ---")
    import random
    random.seed(42)
    avl2 = AVLTree()

    # Random insertions
    nums = list(range(1000))
    random.shuffle(nums)
    for n in nums:
        avl2.insert(n)

    print(f"Inserted 1000 random keys")
    print(f"Size: {avl2.size()}, Height: {avl2.height()}, Balanced: {avl2.is_balanced()}")
    print(f"Rotations: {avl2.get_rotations()}")
    print(f"Theoretical max height: {1.44 * math.log2(1000 + 2):.1f}")

    # Verify order
    inorder = avl2.inorder()
    print(f"Inorder sorted: {inorder == sorted(inorder)}")

    # Example 5: Sorted insertions (worst case for regular BST)
    print("\n--- Example 5: Sorted Insertions ---")
    avl3 = AVLTree()
    for i in range(1, 101):
        avl3.insert(i)
    print(f"Inserted 1..100 in order")
    print(f"Height: {avl3.height()}, Balanced: {avl3.is_balanced()}")
    print(f"Rotations: {avl3.get_rotations()}")

    # Example 6: Reverse sorted
    print("\n--- Example 6: Reverse Sorted Insertions ---")
    avl4 = AVLTree()
    for i in range(100, 0, -1):
        avl4.insert(i)
    print(f"Inserted 100..1 in reverse")
    print(f"Height: {avl4.height()}, Balanced: {avl4.is_balanced()}")
    print(f"Rotations: {avl4.get_rotations()}")

    # Example 7: Comparison with regular BST
    print("\n--- Example 7: AVL vs Regular BST Height ---")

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
                    if node.left:
                        node = node.left
                    else:
                        node.left = self.Node(key)
                        break
                elif key > node.key:
                    if node.right:
                        node = node.right
                    else:
                        node.right = self.Node(key)
                        break
                else:
                    break

        def height(self):
            def h(node):
                if not node: return 0
                return 1 + max(h(node.left), h(node.right))
            return h(self.root)

    # Test with random data
    for n in [100, 500, 1000]:
        random.seed(123)
        data = random.sample(range(n * 10), n)

        avl_test = AVLTree()
        bst_test = SimpleBST()

        for x in data:
            avl_test.insert(x)
            bst_test.insert(x)

        print(f"  n={n}: AVL height={avl_test.height()}, BST height={bst_test.height()}, "
              f"ratio={bst_test.height()/avl_test.height():.2f}")

    # Example 8: Interactive
    print("\n--- Interactive Mode ---")
    print("Build your own AVL tree (or press Enter to skip):")
    try:
        avl = AVLTree()

        while True:
            print("\nCommands:")
            print("  i key [value] - insert")
            print("  d key - delete")
            print("  s key - search")
            print("  r key - rank")
            print("  k index - select k-th")
            print("  p - print tree")
            print("  o - inorder")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd:
                continue
            if cmd[0] == 'i':
                key = int(cmd[1])
                val = cmd[2] if len(cmd) > 2 else f"val_{key}"
                avl.insert(key, val)
                print(f"Inserted {key}")
            elif cmd[0] == 'd':
                key = int(cmd[1])
                if avl.delete(key):
                    print(f"Deleted {key}")
                else:
                    print(f"Not found: {key}")
            elif cmd[0] == 's':
                key = int(cmd[1])
                result = avl.search(key)
                print(f"Found: {result}" if result else "Not found")
            elif cmd[0] == 'r':
                key = int(cmd[1])
                print(f"Rank of {key}: {avl.rank(key)}")
            elif cmd[0] == 'k':
                k = int(cmd[1])
                val = avl.select(k)
                print(f"{k}-th: {val}" if val is not None else "Out of bounds")
            elif cmd[0] == 'p':
                avl.print_tree()
            elif cmd[0] == 'o':
                print(f"Inorder: {avl.inorder()}")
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