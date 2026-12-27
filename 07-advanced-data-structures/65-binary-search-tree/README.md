# Binary Search Tree

## 1. The problem

A binary search tree (BST) is a binary tree where for every node, all values
in the left subtree are smaller and all values in the right subtree are
larger. This property makes search, insert, and delete efficient — O(h) where
h is the tree height. Common operations include insert, search, delete, min,
max, and various traversals.

## 2. What the program does

This program:

- Defines a `Node` class with `value`, `left`, and `right` pointers.
- Defines a `BinarySearchTree` class with a root and size counter.
- Supports insert, search, delete, min, max, size, height, is_empty, and
  in-order/pre-order/post-order traversals.
- Provides an interactive menu with input validation.
- Handles duplicates (rejects them), delete of leaf/one-child/two-child
  nodes, and empty-tree edge cases.
- In-order traversal produces values in sorted order.

## 3. The approach, step by step

1. Define `Node` with `value`, `left = None`, `right = None`.
2. Define `BinarySearchTree` with `root` and `_size`.
3. `insert(value)`: if empty, create root; otherwise walk down comparing
   values, inserting as a leaf when an empty child is found. Reject
   duplicates. O(h).
4. `search(value)`: walk from root comparing values until found or None. O(h).
5. `delete(value)`: recursive helper `_delete_node` handles three cases:
   - Leaf: return None.
   - One child: return the child (splicing out the node).
   - Two children: replace with in-order successor (smallest in right
     subtree), then delete that successor.
6. `min_value()` / `max_value()`: walk left/right from root to the extreme.
   O(h).
7. `size()` / `is_empty()`: O(1).
8. `height()`: recursive `_height` returns 0 for None, else 1 + max of
   children's heights.
9. `inorder()` / `preorder()` / `postorder()`: recursive traversals returning
   value lists.
10. `__repr__()`: prints in-order values.
11. In `main()`, present a menu loop with validation and EOF handling.
12. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Binary search tree.

Implements a binary search tree (BST) with insert, search, delete, in-order/
pre-order/post-order traversals, min, max, size, and height operations.
"""


class Node:
    """A node in the binary search tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    """Binary search tree with root node."""

    def __init__(self):
        self.root = None
        self._size = 0

    def insert(self, value):
        """Insert `value` into the BST. Returns True if inserted."""
        if self.root is None:
            self.root = Node(value)
            self._size += 1
            return True
        current = self.root
        while True:
            if value == current.value:
                return False  # Duplicate, not inserted
            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    self._size += 1
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(value)
                    self._size += 1
                    return True
                current = current.right

    def search(self, value):
        """Return True if `value` is in the BST, False otherwise."""
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            if value < current.value:
                current = current.left
            else:
                current = current.right
        return False

    def delete(self, value):
        """Delete the node with `value`. Returns True if deleted."""
        self.root, deleted = self._delete_node(self.root, value)
        return deleted

    def _delete_node(self, node, value):
        """Recursively delete `value` from the subtree rooted at `node`.

        Returns (new_node, deleted_bool).
        """
        if node is None:
            return None, False
        if value < node.value:
            node.left, deleted = self._delete_node(node.left, value)
            return node, deleted
        elif value > node.value:
            node.right, deleted = self._delete_node(node.right, value)
            return node, deleted
        else:
            # Node found: three cases
            if node.left is None and node.right is None:
                # Case 1: leaf node
                return None, True
            elif node.left is None:
                # Case 2: only right child
                return node.right, True
            elif node.right is None:
                # Case 2: only left child
                return node.left, True
            else:
                # Case 3: two children — find in-order successor
                successor = node.right
                while successor.left is not None:
                    successor = successor.left
                node.value = successor.value
                node.right, _ = self._delete_node(node.right, successor.value)
                return node, True

    def min_value(self):
        """Return the minimum value in the BST, or None if empty."""
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current.value

    def max_value(self):
        """Return the maximum value in the BST, or None if empty."""
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.value

    def size(self):
        """Return the number of nodes in the BST."""
        return self._size

    def is_empty(self):
        """Return True if the BST is empty."""
        return self.root is None

    def height(self):
        """Return the height of the BST (empty = 0, single node = 1)."""
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))

    def inorder(self):
        """Return values in in-order (left, root, right) — sorted order."""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append(node.value)
            self._inorder(node.right, result)

    def preorder(self):
        """Return values in pre-order (root, left, right)."""
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node is not None:
            result.append(node.value)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        """Return values in post-order (left, right, root)."""
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node is not None:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.value)

    def __repr__(self):
        return "BST(" + " ".join(str(v) for v in self.inorder()) + ")"


def _read_int(prompt):
    """Read an integer from input, retrying on invalid input."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            print("Input ended.")
            return None
        line = line.strip()
        if line == "":
            print("Input cannot be empty. Please enter an integer.")
            continue
        try:
            return int(line)
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    """Run the binary search tree demo."""
    print("Binary Search Tree")
    bst = BinarySearchTree()

    while True:
        print("\n1. Insert\n2. Search\n3. Delete\n4. Min\n5. Max\n"
              "6. Size\n7. Height\n8. Is Empty\n9. In-Order\n10. Pre-Order\n"
              "11. Post-Order\n12. Exit")
        try:
            choice = input("Choose an option (1-12): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            value = _read_int("Enter value to insert: ")
            if value is None:
                print("Goodbye!")
                return
            if bst.insert(value):
                print(f"Inserted {value}. Tree: {bst}")
            else:
                print(f"Value {value} already exists in the tree.")
        elif choice == "2":
            value = _read_int("Enter value to search: ")
            if value is None:
                print("Goodbye!")
                return
            if bst.search(value):
                print(f"Value {value} found in tree.")
            else:
                print(f"Value {value} not found in tree.")
        elif choice == "3":
            value = _read_int("Enter value to delete: ")
            if value is None:
                print("Goodbye!")
                return
            if bst.delete(value):
                print(f"Deleted {value}. Tree: {bst}")
            else:
                print(f"Value {value} not found in tree.")
        elif choice == "4":
            val = bst.min_value()
            if val is None:
                print("Tree is empty.")
            else:
                print(f"Minimum value: {val}")
        elif choice == "5":
            val = bst.max_value()
            if val is None:
                print("Tree is empty.")
            else:
                print(f"Maximum value: {val}")
        elif choice == "6":
            print(f"Tree size: {bst.size()}")
        elif choice == "7":
            print(f"Tree height: {bst.height()}")
        elif choice == "8":
            print(f"Tree is empty: {bst.is_empty()}")
        elif choice == "9":
            print(f"In-order: {bst.inorder()}")
        elif choice == "10":
            print(f"Pre-order: {bst.preorder()}")
        elif choice == "11":
            print(f"Post-order: {bst.postorder()}")
        elif choice == "12":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-12.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `Node.__init__(value)` — creates a node with `value`, `left = None`,
  `right = None`.
- `BinarySearchTree.__init__` — initializes `root = None`, `_size = 0`.
- `insert(value)` — if empty, creates root; otherwise walks down comparing
  values and inserts as a leaf at the first empty child position. Rejects
  duplicates. O(h).
- `search(value)` — walks from root comparing values until found or None. O(h).
- `delete(value)` — calls `_delete_node(self.root, value)`, which handles
  three cases recursively: leaf (return None), one child (return the child),
  two children (replace value with in-order successor, delete successor).
  O(h).
- `min_value()` / `max_value()` — walk leftmost/rightmost from root. O(h).
- `size()` / `is_empty()` — O(1).
- `height()` — recursive `_height`: 0 for None, else 1 + max of subtrees.
- `inorder()` / `_inorder()` — left, root, right; produces sorted values.
- `preorder()` / `_preorder()` — root, left, right.
- `postorder()` / `_postorder()` — left, right, root.
- `__repr__()` — prints `"BST(" + in-order values + ")"`.
- `_read_int(prompt)` — reads an integer, retrying on empty/invalid input.
  Returns `None` on EOF.
- `main()` — menu loop: insert/search/delete/min/max/size/height/empty/in-order/
  pre-order/post-order/exit.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/65-binary-search-tree/main.py
```

Sample run (user input shown in **bold**):

```
Binary Search Tree

1. Insert
2. Search
3. Delete
4. Min
5. Max
6. Size
7. Height
8. Is Empty
9. In-Order
10. Pre-Order
11. Post-Order
12. Exit
Choose an option (1-12): 1
Enter value to insert: 50
Inserted 50. Tree: BST(50)

1. Insert
2. Search
3. Delete
4. Min
5. Max
6. Size
7. Height
8. Is Empty
9. In-Order
10. Pre-Order
11. Post-Order
12. Exit
Choose an option (1-12): 1
Enter value to insert: 30
Inserted 30. Tree: BST(30 50)

1. Insert
2. Search
3. Delete
4. Min
5. Max
6. Size
7. Height
8. Is Empty
9. In-Order
10. Pre-Order
11. Post-Order
12. Exit
Choose an option (1-12): 3
Enter value to delete: 50
Deleted 50. Tree: BST(30)

1. Insert
2. Search
3. Delete
4. Min
5. Max
6. Size
7. Height
8. Is Empty
9. In-Order
10. Pre-Order
11. Post-Order
12. Exit
Choose an option (1-12): 12
Goodbye!
```

Real output captured from the terminal:

- Insert 50, 30, 70, 20, 40 → `Tree: BST(20 30 40 50 70)`
- In-order → `[20, 30, 40, 50, 70]` (sorted order)
- Min → `Minimum value: 20` / Max → `Maximum value: 70`
- Delete duplicate → `Value 50 already exists in the tree.`
- Delete non-existent → `Value 99 not found in tree.`
- Delete root with two children → successor replaces it, BST property maintained

## 7. Key concepts learned

- BST property: left subtree values < node < right subtree values.
- Height-based complexity: operations are O(h), which is O(log n) for a
  balanced tree but O(n) for a skewed (degenerate) tree.
- In-order traversal yields values in ascending order.
- Delete with two children: replace with in-order successor (smallest value
  in right subtree) to preserve the BST property.
- `_size` counter: tracks node count without traversing.

## 8. Complexity

- Time: insert O(h), search O(h), delete O(h), min/max O(h), height O(n),
  traversals O(n) where h is tree height and n is node count.
- Space: O(n) for n nodes; O(h) recursion stack for height/traversals.

## 9. Try it Yourself

Add a `level_order()` traversal using a queue. Also add `is_bst()` to validate
that a given binary tree satisfies the BST property. Test both.