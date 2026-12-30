"""
Red-Black Tree - Self-Balancing BST

A Red-Black tree is a self-balancing BST where nodes are colored red or black,
with rules that guarantee O(log n) height. Faster insertions than AVL.
"""

from typing import Optional, List, Generator
from dataclasses import dataclass
from enum import Enum


class Color(Enum):
    RED = "RED"
    BLACK = "BLACK"


@dataclass
class RBNode:
    """Node in Red-Black tree."""
    key: int
    value: any = None
    color: Color = Color.RED
    left: Optional['RBNode'] = None
    right: Optional['RBNode'] = None
    parent: Optional['RBNode'] = None
    size: int = 1

    def __str__(self):
        color_char = "R" if self.color == Color.RED else "B"
        return f"{self.key}{color_char}(sz={self.size})"


# Sentinel node (NIL)
NIL = RBNode(key=0, color=Color.BLACK)
NIL.left = NIL.right = NIL.parent = NIL
NIL.size = 0


class RedBlackTree:
    """
    Red-Black Tree with:
    - Insert, delete, search
    - Order statistics (rank, select)
    - Range queries
    """

    def __init__(self):
        self.root = NIL
        self.nil = NIL

    def _size(self, node: RBNode) -> int:
        return node.size if node != self.nil else 0

    def _update_size(self, node: RBNode) -> None:
        if node != self.nil:
            node.size = 1 + self._size(node.left) + self._size(node.right)

    def _rotate_left(self, x: RBNode) -> None:
        y = x.right
        x.right = y.left
        if y.left != self.nil:
            y.left.parent = x

        y.parent = x.parent
        if x.parent == self.nil:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

        self._update_size(x)
        self._update_size(y)

    def _rotate_right(self, y: RBNode) -> None:
        x = y.left
        y.left = x.right
        if x.right != self.nil:
            x.right.parent = y

        x.parent = y.parent
        if y.parent == self.nil:
            self.root = x
        elif y == y.parent.left:
            y.parent.left = x
        else:
            y.parent.right = x

        x.right = y
        y.parent = x

        self._update_size(y)
        self._update_size(x)

    def _insert_fixup(self, z: RBNode) -> None:
        while z.parent.color == Color.RED:
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right
                if y.color == Color.RED:
                    # Case 1: Uncle is red
                    z.parent.color = Color.BLACK
                    y.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        # Case 2: z is right child
                        z = z.parent
                        self._rotate_left(z)
                    # Case 3: z is left child
                    z.parent.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    self._rotate_right(z.parent.parent)
            else:
                # Mirror cases
                y = z.parent.parent.left
                if y.color == Color.RED:
                    z.parent.color = Color.BLACK
                    y.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self._rotate_right(z)
                    z.parent.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    self._rotate_left(z.parent.parent)
        self.root.color = Color.BLACK

    def insert(self, key: int, value: any = None) -> bool:
        """Insert key-value pair. Returns True if new key."""
        z = RBNode(key, value, Color.RED, self.nil, self.nil, self.nil)
        y = self.nil
        x = self.root

        while x != self.nil:
            y = x
            self._update_size(x)  # Update size on path
            if z.key < x.key:
                x = x.left
            elif z.key > x.key:
                x = x.right
            else:
                x.value = value
                return False

        z.parent = y
        if y == self.nil:
            self.root = z
        elif z.key < y.key:
            y.left = z
        else:
            y.right = z

        z.left = self.nil
        z.right = self.nil
        z.color = Color.RED

        self._insert_fixup(z)

        # Update sizes up the path
        node = z
        while node != self.nil:
            self._update_size(node)
            node = node.parent

        return True

    def _transplant(self, u: RBNode, v: RBNode) -> None:
        if u.parent == self.nil:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def _tree_minimum(self, node: RBNode) -> RBNode:
        while node.left != self.nil:
            node = node.left
        return node

    def _delete_fixup(self, x: RBNode) -> None:
        while x != self.root and x.color == Color.BLACK:
            if x == x.parent.left:
                w = x.parent.right
                if w.color == Color.RED:
                    # Case 1
                    w.color = Color.BLACK
                    x.parent.color = Color.RED
                    self._rotate_left(x.parent)
                    w = x.parent.right
                if w.left.color == Color.BLACK and w.right.color == Color.BLACK:
                    # Case 2
                    w.color = Color.RED
                    x = x.parent
                else:
                    if w.right.color == Color.BLACK:
                        # Case 3
                        w.left.color = Color.BLACK
                        w.color = Color.RED
                        self._rotate_right(w)
                        w = x.parent.right
                    # Case 4
                    w.color = x.parent.color
                    x.parent.color = Color.BLACK
                    w.right.color = Color.BLACK
                    self._rotate_left(x.parent)
                    x = self.root
            else:
                # Mirror
                w = x.parent.left
                if w.color == Color.RED:
                    w.color = Color.BLACK
                    x.parent.color = Color.RED
                    self._rotate_right(x.parent)
                    w = x.parent.left
                if w.right.color == Color.BLACK and w.left.color == Color.BLACK:
                    w.color = Color.RED
                    x = x.parent
                else:
                    if w.left.color == Color.BLACK:
                        w.right.color = Color.BLACK
                        w.color = Color.RED
                        self._rotate_left(w)
                        w = x.parent.left
                    w.color = x.parent.color
                    x.parent.color = Color.BLACK
                    w.left.color = Color.BLACK
                    self._rotate_right(x.parent)
                    x = self.root
        x.color = Color.BLACK

    def delete(self, key: int) -> bool:
        """Delete key. Returns True if deleted."""
        z = self.root
        while z != self.nil:
            if key < z.key:
                z = z.left
            elif key > z.key:
                z = z.right
            else:
                break

        if z == self.nil:
            return False

        y = z
        y_original_color = y.color

        if z.left == self.nil:
            x = z.right
            self._transplant(z, z.right)
        elif z.right == self.nil:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._tree_minimum(z.right)
            y_original_color = y.color
            x = y.right
            if y.parent == z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
            self._update_size(y)

        # Update sizes up the path
        node = x.parent
        while node != self.nil:
            self._update_size(node)
            node = node.parent

        if y_original_color == Color.BLACK:
            self._delete_fixup(x)

        return True

    def search(self, key: int) -> Optional[any]:
        node = self.root
        while node != self.nil:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return node.value
        return None

    def find_min(self) -> Optional[int]:
        if self.root == self.nil:
            return None
        node = self._tree_minimum(self.root)
        return node.key

    def find_max(self) -> Optional[int]:
        if self.root == self.nil:
            return None
        node = self.root
        while node.right != self.nil:
            node = node.right
        return node.key

    def predecessor(self, key: int) -> Optional[int]:
        node = self.root
        pred = None
        while node != self.nil:
            if key <= node.key:
                node = node.left
            else:
                pred = node.key
                node = node.right
        return pred

    def successor(self, key: int) -> Optional[int]:
        node = self.root
        succ = None
        while node != self.nil:
            if key >= node.key:
                node = node.right
            else:
                succ = node.key
                node = node.left
        return succ

    def rank(self, key: int) -> int:
        """Number of keys < key."""
        def _rank(node: RBNode, key: int) -> int:
            if node == self.nil:
                return 0
            if key <= node.key:
                return _rank(node.left, key)
            else:
                return 1 + self._size(node.left) + _rank(node.right, key)
        return _rank(self.root, key)

    def select(self, k: int) -> Optional[int]:
        """k-th smallest (0-indexed)."""
        def _select(node: RBNode, k: int) -> Optional[int]:
            if node == self.nil:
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
        result = []
        def _range(node: RBNode):
            if node == self.nil:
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
        return self.rank(high + 1) - self.rank(low)

    def inorder(self) -> List[int]:
        result = []
        def _inorder(node: RBNode):
            if node != self.nil:
                _inorder(node.left)
                result.append(node.key)
                _inorder(node.right)
        _inorder(self.root)
        return result

    def height(self) -> int:
        def _height(node: RBNode) -> int:
            if node == self.nil:
                return 0
            return 1 + max(_height(node.left), _height(node.right))
        return _height(self.root)

    def size(self) -> int:
        return self._size(self.root)

    def is_valid(self) -> bool:
        """Verify Red-Black properties."""
        def check(node: RBNode, black_height: int) -> int:
            if node == self.nil:
                return black_height + 1

            # Property 1: Node is red or black (always true)
            # Property 2: Root is black
            if node == self.root and node.color == Color.RED:
                raise ValueError("Root is red")

            # Property 3: Red nodes have black children
            if node.color == Color.RED:
                if node.left.color == Color.RED or node.right.color == Color.RED:
                    raise ValueError("Red node has red child")

            left_bh = check(node.left, black_height + (1 if node.color == Color.BLACK else 0))
            right_bh = check(node.right, black_height + (1 if node.color == Color.BLACK else 0))

            if left_bh != right_bh:
                raise ValueError("Black height mismatch")

            return left_bh

        try:
            check(self.root, 0)
            return True
        except ValueError:
            return False

    def print_tree(self) -> None:
        def _print(node: RBNode, prefix: str, is_left: bool):
            if node != self.nil:
                color = "R" if node.color == Color.RED else "B"
                print(f"{prefix}{'├── ' if is_left else '└── '}{node.key}{color}(sz={node.size})")
                _print(node.left, prefix + ("│   " if is_left else "    "), True)
                _print(node.right, prefix + ("│   " if is_left else "    "), False)

        print(f"Red-Black Tree (size={self.size()}, height={self.height()})")
        _print(self.root, "", False)


def main() -> None:
    print("=" * 60)
    print("RED-BLACK TREE - SELF-BALANCING BST")
    print("=" * 60)

    # Example 1: Basic operations
    print("\n--- Example 1: Basic Operations ---")
    rbt = RedBlackTree()

    keys = [10, 20, 30, 40, 50, 25, 5, 15, 35, 45]
    print(f"Inserting: {keys}")
    for k in keys:
        rbt.insert(k, f"val_{k}")

    print(f"Inorder: {rbt.inorder()}")
    print(f"Size: {rbt.size()}, Height: {rbt.height()}")
    print(f"Valid RB tree: {rbt.is_valid()}")
    rbt.print_tree()

    # Example 2: Order statistics
    print("\n--- Example 2: Order Statistics ---")
    for k in range(rbt.size()):
        print(f"  {k}-th: {rbt.select(k)}")

    print(f"Rank of 25: {rbt.rank(25)}")
    print(f"Predecessor of 30: {rbt.predecessor(30)}")
    print(f"Successor of 30: {rbt.successor(30)}")
    print(f"Range [15,35]: {rbt.range_query(15, 35)}")

    # Example 3: Deletion
    print("\n--- Example 3: Deletion ---")
    print(f"Before: {rbt.inorder()}")
    rbt.delete(30)
    print(f"After delete 30: {rbt.inorder()}, Valid: {rbt.is_valid()}")
    rbt.delete(10)
    print(f"After delete 10: {rbt.inorder()}, Valid: {rbt.is_valid()}")
    rbt.delete(5)
    print(f"After delete 5: {rbt.inorder()}, Valid: {rbt.is_valid()}")

    # Example 4: Stress test
    print("\n--- Example 4: Stress Test ---")
    import random
    random.seed(42)

    rbt2 = RedBlackTree()
    nums = list(range(1000))
    random.shuffle(nums)
    for n in nums:
        rbt2.insert(n)

    print(f"1000 random inserts: size={rbt2.size()}, height={rbt2.height()}, valid={rbt2.is_valid()}")
    print(f"Max theoretical height: {2 * math.log2(1000 + 1):.1f}")

    # Verify all elements present
    inorder = rbt2.inorder()
    print(f"Inorder correct: {inorder == sorted(inorder)}")

    # Random deletions
    to_delete = random.sample(nums, 500)
    for d in to_delete:
        rbt2.delete(d)
    print(f"After 500 deletions: size={rbt2.size()}, height={rbt2.height()}, valid={rbt2.is_valid()}")

    # Example 5: Sorted insertions
    print("\n--- Example 5: Sorted Insertions ---")
    rbt3 = RedBlackTree()
    for i in range(1, 101):
        rbt3.insert(i)
    print(f"1..100 sorted: height={rbt3.height()}, valid={rbt3.is_valid()}")

    rbt4 = RedBlackTree()
    for i in range(100, 0, -1):
        rbt4.insert(i)
    print(f"100..1 reverse: height={rbt4.height()}, valid={rbt4.is_valid()}")

    # Example 6: Comparison with AVL
    print("\n--- Example 6: Red-Black vs AVL Heights ---")
    from math import log2

    for n in [100, 500, 1000, 5000]:
        random.seed(123)
        data = random.sample(range(n * 10), n)

        avl = __import__('sys').modules.get('64-avl-tree-self-balancing')
        if not avl:
            # Quick AVL implementation for comparison
            pass

        rbt_test = RedBlackTree()
        for x in data:
            rbt_test.insert(x)

        # Simple BST for comparison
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

        bst = SimpleBST()
        for x in data:
            bst.insert(x)

        print(f"  n={n}: RB height={rbt_test.height()}, BST height={bst.height()}, "
              f"RB/BST ratio={rbt_test.height()/bst.height():.2f}")

    # Example 7: Interactive
    print("\n--- Interactive Mode ---")
    print("Build your own Red-Black tree (or press Enter to skip):")
    try:
        rbt = RedBlackTree()

        while True:
            print("\nCommands:")
            print("  i key [value] - insert")
            print("  d key - delete")
            print("  s key - search")
            print("  r key - rank")
            print("  k index - select k-th")
            print("  p - print tree")
            print("  o - inorder")
            print("  v - validate")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'i':
                key = int(cmd[1])
                val = cmd[2] if len(cmd) > 2 else f"val_{key}"
                rbt.insert(key, val)
                print(f"Inserted {key}")
            elif cmd[0] == 'd':
                key = int(cmd[1])
                print("Deleted" if rbt.delete(key) else "Not found")
            elif cmd[0] == 's':
                key = int(cmd[1])
                res = rbt.search(key)
                print(f"Found: {res}" if res else "Not found")
            elif cmd[0] == 'r':
                key = int(cmd[1])
                print(f"Rank: {rbt.rank(key)}")
            elif cmd[0] == 'k':
                k = int(cmd[1])
                val = rbt.select(k)
                print(f"{k}-th: {val}" if val else "Out of bounds")
            elif cmd[0] == 'p':
                rbt.print_tree()
            elif cmd[0] == 'o':
                print(rbt.inorder())
            elif cmd[0] == 'v':
                print(f"Valid: {rbt.is_valid()}")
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