"""
B-Tree - Database Index Structure

A B-tree is a self-balancing tree that maintains sorted data and allows
searches, sequential access, insertions, and deletions in logarithmic time.
Optimized for disk storage with large node capacities.
"""

from typing import List, Optional, Tuple, Any
from dataclasses import dataclass, field


@dataclass
class BTreeNode:
    """Node in a B-tree."""
    keys: List[int] = field(default_factory=list)
    values: List[Any] = field(default_factory=list)
    children: List['BTreeNode'] = field(default_factory=list)
    leaf: bool = True
    parent: Optional['BTreeNode'] = None

    def __str__(self):
        return f"[{', '.join(str(k) for k in self.keys)}]"


class BTree:
    """
    B-Tree implementation with configurable order (minimum degree).

    For order t:
    - Each node has at most 2t-1 keys
    - Each internal node (except root) has at least t-1 keys
    - Root has at least 1 key if not leaf
    - All leaves at same level
    """

    def __init__(self, t: int = 3):
        """
        Initialize B-tree with minimum degree t.

        t=3: nodes have 2-5 keys, 3-6 children
        """
        if t < 2:
            raise ValueError("Minimum degree t must be >= 2")
        self.t = t
        self.root = BTreeNode(leaf=True)

    def _split_child(self, parent: BTreeNode, index: int) -> None:
        """Split child at index of parent."""
        t = self.t
        child = parent.children[index]
        new_child = BTreeNode(leaf=child.leaf)

        # Move last t-1 keys to new_child
        new_child.keys = child.keys[t:]
        new_child.values = child.values[t:]
        child.keys = child.keys[:t-1]
        child.values = child.values[:t-1]

        # Move children if not leaf
        if not child.leaf:
            new_child.children = child.children[t:]
            for c in new_child.children:
                c.parent = new_child
            child.children = child.children[:t]

        new_child.parent = parent

        # Insert median key into parent
        parent.keys.insert(index, child.keys[t-1])
        parent.values.insert(index, child.values[t-1])
        parent.children.insert(index + 1, new_child)

    def _insert_non_full(self, node: BTreeNode, key: int, value: Any) -> None:
        """Insert into non-full node."""
        i = len(node.keys) - 1

        if node.leaf:
            # Insert into leaf
            while i >= 0 and key < node.keys[i]:
                i -= 1
            node.keys.insert(i + 1, key)
            node.values.insert(i + 1, value)
        else:
            # Find child to descend
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1

            # Split child if full
            if len(node.children[i].keys) == 2 * self.t - 1:
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1

            self._insert_non_full(node.children[i], key, value)

    def insert(self, key: int, value: Any = None) -> bool:
        """Insert key-value pair. Returns True if new key."""
        root = self.root

        # If root is full, split and create new root
        if len(root.keys) == 2 * self.t - 1:
            new_root = BTreeNode(leaf=False)
            new_root.children.append(root)
            root.parent = new_root
            self._split_child(new_root, 0)
            self.root = new_root
            root = new_root

        # Insert
        self._insert_non_full(root, key, value)
        return True

    def search(self, key: int) -> Optional[Any]:
        """Search for key, return value if found."""
        node = self.root
        while node:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1

            if i < len(node.keys) and key == node.keys[i]:
                return node.values[i]

            if node.leaf:
                return None
            node = node.children[i]
        return None

    def _find_predecessor(self, node: BTreeNode, index: int) -> Tuple[int, Any]:
        """Find predecessor of key at index in node."""
        child = node.children[index]
        while not child.leaf:
            child = child.children[-1]
        return child.keys[-1], child.values[-1]

    def _find_successor(self, node: BTreeNode, index: int) -> Tuple[int, Any]:
        """Find successor of key at index in node."""
        child = node.children[index + 1]
        while not child.leaf:
            child = child.children[0]
        return child.keys[0], child.values[0]

    def _fill_child(self, node: BTreeNode, index: int) -> None:
        """Ensure child at index has at least t-1 keys."""
        t = self.t
        child = node.children[index]

        if index > 0 and len(node.children[index - 1].keys) >= t:
            # Borrow from left sibling
            left = node.children[index - 1]
            child.keys.insert(0, node.keys[index - 1])
            child.values.insert(0, node.values[index - 1])
            node.keys[index - 1] = left.keys.pop()
            node.values[index - 1] = left.values.pop()

            if not child.leaf:
                left_child = left.children.pop()
                left_child.parent = child
                child.children.insert(0, left_child)
        elif index < len(node.children) - 1 and len(node.children[index + 1].keys) >= t:
            # Borrow from right sibling
            right = node.children[index + 1]
            child.keys.append(node.keys[index])
            child.values.append(node.values[index])
            node.keys[index] = right.keys.pop(0)
            node.values[index] = right.values.pop(0)

            if not child.leaf:
                right_child = right.children.pop(0)
                right_child.parent = child
                child.children.append(right_child)
        else:
            # Merge with sibling
            if index > 0:
                # Merge with left
                left = node.children[index - 1]
                left.keys.append(node.keys.pop(index - 1))
                left.values.append(node.values.pop(index - 1))
                left.keys.extend(child.keys)
                left.values.extend(child.values)

                if not child.leaf:
                    for c in child.children:
                        c.parent = left
                    left.children.extend(child.children)

                node.children.pop(index)
            else:
                # Merge with right
                right = node.children[index + 1]
                child.keys.append(node.keys.pop(index))
                child.values.append(node.values.pop(index))
                child.keys.extend(right.keys)
                child.values.extend(right.values)

                if not child.leaf:
                    for c in right.children:
                        c.parent = child
                    child.children.extend(right.children)

                node.children.pop(index + 1)

    def _delete_from_node(self, node: BTreeNode, key: int) -> bool:
        """Delete key from node (recursive)."""
        t = self.t
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        if i < len(node.keys) and key == node.keys[i]:
            # Key found in this node
            if node.leaf:
                # Simple deletion from leaf
                node.keys.pop(i)
                node.values.pop(i)
                return True
            else:
                # Internal node: replace with predecessor or successor
                if len(node.children[i].keys) >= t:
                    # Use predecessor
                    pred_key, pred_val = self._find_predecessor(node, i)
                    node.keys[i] = pred_key
                    node.values[i] = pred_val
                    return self._delete_from_node(node.children[i], pred_key)
                elif len(node.children[i + 1].keys) >= t:
                    # Use successor
                    succ_key, succ_val = self._find_successor(node, i)
                    node.keys[i] = succ_key
                    node.values[i] = succ_val
                    return self._delete_from_node(node.children[i + 1], succ_key)
                else:
                    # Merge children and recurse
                    left = node.children[i]
                    right = node.children[i + 1]
                    left.keys.append(node.keys.pop(i))
                    left.values.append(node.values.pop(i))
                    left.keys.extend(right.keys)
                    left.values.extend(right.values)

                    if not left.leaf:
                        for c in right.children:
                            c.parent = left
                        left.children.extend(right.children)

                    node.children.pop(i + 1)
                    return self._delete_from_node(left, key)
        else:
            # Key not in this node, go to child
            if node.leaf:
                return False

            # Ensure child has enough keys
            if len(node.children[i].keys) < t:
                self._fill_child(node, i)
                # After fill, find correct child again
                if i < len(node.keys) and key > node.keys[i]:
                    i += 1

            return self._delete_from_node(node.children[i], key)

    def delete(self, key: int) -> bool:
        """Delete key. Returns True if deleted."""
        if not self.root.keys:
            return False

        result = self._delete_from_node(self.root, key)

        # If root becomes empty, make first child the new root
        if not self.root.keys and not self.root.leaf:
            self.root = self.root.children[0]
            self.root.parent = None

        return result

    def inorder(self) -> List[Tuple[int, Any]]:
        """Inorder traversal (sorted keys)."""
        result = []
        def _inorder(node: BTreeNode):
            if node.leaf:
                result.extend(zip(node.keys, node.values))
            else:
                for i in range(len(node.keys)):
                    _inorder(node.children[i])
                    result.append((node.keys[i], node.values[i]))
                _inorder(node.children[-1])
        _inorder(self.root)
        return result

    def range_query(self, low: int, high: int) -> List[Tuple[int, Any]]:
        """Return all key-value pairs in [low, high]."""
        result = []
        def _range(node: BTreeNode):
            for i, key in enumerate(node.keys):
                if low < key:
                    if not node.leaf:
                        _range(node.children[i])
                if low <= key <= high:
                    result.append((key, node.values[i]))
                if key > high:
                    break
            if not node.leaf and (not node.keys or node.keys[-1] <= high):
                _range(node.children[-1])
        _range(self.root)
        return result

    def height(self) -> int:
        h = 0
        node = self.root
        while not node.leaf:
            node = node.children[0]
            h += 1
        return h

    def size(self) -> int:
        return sum(1 for _ in self.inorder())

    def print_tree(self) -> None:
        def _print(node: BTreeNode, level: int):
            prefix = "  " * level
            leaf_str = " (leaf)" if node.leaf else ""
            print(f"{prefix}Level {level}{leaf_str}: {node}")
            for child in node.children:
                _print(child, level + 1)

        print(f"B-Tree (t={self.t}, height={self.height()}, size={self.size()})")
        _print(self.root, 0)

    def is_valid(self) -> bool:
        """Verify B-tree properties."""
        def check(node: BTreeNode, depth: int) -> int:
            if node.leaf:
                if len(node.keys) > 2 * self.t - 1:
                    return -1
                if node != self.root and len(node.keys) < self.t - 1:
                    return -1
                return depth

            if len(node.keys) > 2 * self.t - 1:
                return -1
            if node != self.root and len(node.keys) < self.t - 1:
                return -1
            if len(node.children) != len(node.keys) + 1:
                return -1

            leaf_depth = -1
            for child in node.children:
                if child.parent != node:
                    return -1
                d = check(child, depth + 1)
                if d == -1:
                    return -1
                if leaf_depth == -1:
                    leaf_depth = d
                elif leaf_depth != d:
                    return -1
            return leaf_depth

        return check(self.root, 0) != -1


def main() -> None:
    print("=" * 60)
    print("B-TREE - DATABASE INDEX STRUCTURE")
    print("=" * 60)

    # Example 1: Basic operations
    print("\n--- Example 1: Basic B-Tree (t=3) ---")
    btree = BTree(t=3)

    keys = [10, 20, 5, 6, 12, 30, 7, 17]
    print(f"Inserting: {keys}")
    for k in keys:
        btree.insert(k, f"val_{k}")

    print(f"Inorder: {btree.inorder()}")
    print(f"Size: {btree.size()}, Height: {btree.height()}, Valid: {btree.is_valid()}")
    btree.print_tree()

    # Example 2: Search
    print("\n--- Example 2: Search ---")
    for k in [6, 12, 15, 30]:
        result = btree.search(k)
        print(f"  Search {k}: {result if result else 'Not found'}")

    # Example 3: Range query
    print("\n--- Example 3: Range Query ---")
    range_result = btree.range_query(6, 17)
    print(f"Range [6, 17]: {range_result}")

    # Example 4: Deletion
    print("\n--- Example 4: Deletion ---")
    print(f"Before: {btree.inorder()}")
    btree.delete(6)
    print(f"After delete 6: {btree.inorder()}, Valid: {btree.is_valid()}")

    btree.delete(12)
    print(f"After delete 12: {btree.inorder()}, Valid: {btree.is_valid()}")

    btree.delete(10)
    print(f"After delete 10: {btree.inorder()}, Valid: {btree.is_valid()}")

    # Example 5: Large tree
    print("\n--- Example 5: Large B-Tree (t=4) ---")
    import random
    random.seed(42)

    bt2 = BTree(t=4)
    nums = list(range(1000))
    random.shuffle(nums)
    for n in nums:
        bt2.insert(n)

    print(f"Inserted 1000 random keys")
    print(f"Height: {bt2.height()}, Size: {bt2.size()}, Valid: {bt2.is_valid()}")

    # Verify all elements
    inorder = bt2.inorder()
    keys_only = [k for k, v in inorder]
    print(f"Inorder correct: {keys_only == sorted(keys_only)}")

    # Range query performance
    range_res = bt2.range_query(400, 500)
    print(f"Range [400, 500]: {len(range_res)} elements")

    # Example 6: Different orders
    print("\n--- Example 6: Different Orders ---")
    for t in [2, 3, 4, 5, 10]:
        bt = BTree(t=t)
        for i in range(50):
            bt.insert(i)
        print(f"  t={t}: height={bt.height()}, nodes~{bt.size() / (2*t-1):.0f}")

    # Example 7: Sequential insertions
    print("\n--- Example 7: Sequential Insertions ---")
    bt3 = BTree(t=3)
    for i in range(1, 101):
        bt3.insert(i)
    print(f"1..100: height={bt3.height()}, valid={bt3.is_valid()}")
    bt3.print_tree()

    # Example 8: Interactive
    print("\n--- Interactive Mode ---")
    print("Build your own B-tree (or press Enter to skip):")
    try:
        t = input("Minimum degree t (default 3): ").strip()
        t = int(t) if t else 3
        bt = BTree(t=t)

        while True:
            print("\nCommands:")
            print("  i key [value] - insert")
            print("  d key - delete")
            print("  s key - search")
            print("  r low high - range query")
            print("  p - print tree")
            print("  o - inorder")
            print("  v - validate")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'i':
                key = int(cmd[1])
                val = cmd[2] if len(cmd) > 2 else f"val_{key}"
                bt.insert(key, val)
                print(f"Inserted {key}")
            elif cmd[0] == 'd':
                key = int(cmd[1])
                print("Deleted" if bt.delete(key) else "Not found")
            elif cmd[0] == 's':
                key = int(cmd[1])
                res = bt.search(key)
                print(f"Found: {res}" if res else "Not found")
            elif cmd[0] == 'r':
                low, high = int(cmd[1]), int(cmd[2])
                print(f"Range: {bt.range_query(low, high)}")
            elif cmd[0] == 'p':
                bt.print_tree()
            elif cmd[0] == 'o':
                print(bt.inorder())
            elif cmd[0] == 'v':
                print(f"Valid: {bt.is_valid()}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()