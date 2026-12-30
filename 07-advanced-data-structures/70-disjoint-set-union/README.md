# Disjoint-Set Union (Union-Find)

## 1. The problem

A disjoint-set union (also called union-find) maintains a collection of
disjoint (non-overlapping) sets. It supports two main operations: `find`
(determine which set an element belongs to) and `union` (merge two sets).
This is useful for connectivity problems, such as detecting cycles in graphs
and Kruskal's minimum spanning tree algorithm.

## 2. What the program does

This program:

- Defines a `DisjointSet` class with path compression and union by rank.
- Supports make_set, find, union, connected, component_count, components,
  size, and is_empty operations.
- Path compression flattens the tree during `find` so future operations are
  nearly O(1).
- Union by rank attaches the shorter tree under the taller tree's root,
  keeping trees shallow.
- Handles duplicate makes, missing elements, and already-connected unions
  gracefully.
- Provides an interactive menu with input validation.

## 3. The approach, step by step

1. Define `DisjointSet.__init__`: initialize `_parent = {}` (element -> parent),
   `_rank = {}` (element -> rank), `_count = 0` (number of sets).
2. `make_set(x)`: if `x` exists, return False; otherwise set parent to itself,
   rank to 0, increment count, return True.
3. `find(x)`: if `x` missing, return None. Find the root by following parent
   pointers, then apply path compression by pointing every node on the path
   directly to the root. Return the root.
4. `union(x, y)`: find roots of x and y; if either missing or already same,
   return False. Otherwise attach lower-rank root under higher-rank root
   (union by rank), increment rank if equal, decrement count, return True.
5. `connected(x, y)`: return whether both exist and share the same root.
6. `component_count()`: return `_count`.
7. `components()`: group elements by root (using `find`), return dict of
   root -> sorted member list.
8. `size()` / `is_empty()`: return total elements or count == 0.
9. `__repr__()`: print components dict.
10. In `main()`, present a menu loop with validation and EOF handling.
11. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Disjoint-set union (union-find).

Implements a disjoint-set data structure with path compression and union by
rank. Supports make_set, find, union, connected, and component counting
operations.
"""


class DisjointSet:
    """Disjoint-set forest with path compression and union by rank."""

    def __init__(self):
        self._parent = {}  # element -> parent
        self._rank = {}    # element -> rank (approximate tree depth)
        self._count = 0    # number of disjoint sets

    def make_set(self, x):
        """Create a new set containing element `x`.

        Returns True if created, False if `x` already exists.
        """
        if x in self._parent:
            return False
        self._parent[x] = x
        self._rank[x] = 0
        self._count += 1
        return True

    def find(self, x):
        """Return the root representative of the set containing `x`.

        Applies path compression so future finds are faster.
        Returns None if `x` is not in any set.
        """
        if x not in self._parent:
            return None
        # Find the root
        root = x
        while self._parent[root] != root:
            root = self._parent[root]
        # Path compression: point every node on the path directly to root
        while self._parent[x] != root:
            parent = self._parent[x]
            self._parent[x] = root
            x = parent
        return root

    def union(self, x, y):
        """Merge the sets containing `x` and `y`.

        Returns True if a merge happened, False if already in the same set
        or either element is missing.
        """
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x is None or root_y is None:
            return False
        if root_x == root_y:
            return False  # Already in the same set
        # Union by rank: attach smaller-rank tree under larger-rank root
        if self._rank[root_x] < self._rank[root_y]:
            root_x, root_y = root_y, root_x
        self._parent[root_y] = root_x
        if self._rank[root_x] == self._rank[root_y]:
            self._rank[root_x] += 1
        self._count -= 1
        return True

    def connected(self, x, y):
        """Return True if `x` and `y` are in the same set."""
        if x not in self._parent or y not in self._parent:
            return False
        return self.find(x) == self.find(y)

    def component_count(self):
        """Return the number of disjoint sets."""
        return self._count

    def components(self):
        """Return a dict mapping root -> list of members in that component."""
        groups = {}
        for x in self._parent:
            root = self.find(x)
            groups.setdefault(root, []).append(x)
        return {root: sorted(members) for root, members in groups.items()}

    def size(self):
        """Return the total number of elements across all sets."""
        return len(self._parent)

    def is_empty(self):
        """Return True if there are no elements."""
        return self._count == 0

    def __repr__(self):
        return "DisjointSet(" + str(self.components()) + ")"


def _read_element(prompt):
    """Read an element identifier (string) from input."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            print("Input ended.")
            return None
        line = line.strip()
        if line == "":
            print("Element cannot be empty.")
            continue
        return line


def main():
    """Run the disjoint-set union demo."""
    print("Disjoint-Set Union (Union-Find)")
    ds = DisjointSet()

    while True:
        print("\n1. Make Set\n2. Find\n3. Union\n4. Connected\n"
              "5. Component Count\n6. Components\n7. Size\n8. Is Empty\n9. Exit")
        try:
            choice = input("Choose an option (1-9): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            x = _read_element("Enter element: ")
            if x is None:
                print("Goodbye!")
                return
            if ds.make_set(x):
                print(f"Created set {{ {x} }}.")
            else:
                print(f"Element {x!r} already exists.")
        elif choice == "2":
            x = _read_element("Enter element: ")
            if x is None:
                print("Goodbye!")
                return
            root = ds.find(x)
            if root is None:
                print(f"Element {x!r} not found.")
            else:
                print(f"Representative of {x!r}: {root!r}")
        elif choice == "3":
            x = _read_element("Enter element x: ")
            if x is None:
                print("Goodbye!")
                return
            y = _read_element("Enter element y: ")
            if y is None:
                print("Goodbye!")
                return
            if ds.union(x, y):
                print(f"United sets containing {x!r} and {y!r}.")
            else:
                print(f"Already in the same set or an element is missing.")
        elif choice == "4":
            x = _read_element("Enter element x: ")
            if x is None:
                print("Goodbye!")
                return
            y = _read_element("Enter element y: ")
            if y is None:
                print("Goodbye!")
                return
            print(f"{x!r} and {y!r} connected: {ds.connected(x, y)}")
        elif choice == "5":
            print(f"Component count: {ds.component_count()}")
        elif choice == "6":
            print(f"Components: {ds.components()}")
        elif choice == "7":
            print(f"Total elements: {ds.size()}")
        elif choice == "8":
            print(f"Disjoint set is empty: {ds.is_empty()}")
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-9.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `DisjointSet.__init__` — initializes `_parent` (element -> parent), `_rank`
  (element -> rank), `_count` (number of disjoint sets).
- `make_set(x)` — returns False if `x` exists; otherwise sets `parent[x] = x`,
  `rank[x] = 0`, increments count, returns True.
- `find(x)` — returns None if missing; finds root by following parents, then
  applies path compression (every node on the path points directly to root).
- `union(x, y)` — finds roots; returns False if missing or same root; otherwise
  attaches lower-rank root under higher-rank root, increments rank if equal,
  decrements count, returns True.
- `connected(x, y)` — returns whether both elements exist and share a root.
- `component_count()` — returns `_count` (decremented on each successful
  union).
- `components()` — groups all elements by their root via `find`, returns
  `{root: sorted members}`.
- `size()` — returns `len(_parent)` (total elements).
- `is_empty()` — returns `_count == 0`.
- `__repr__()` — prints `"DisjointSet(" + components + ")"`.
- `_read_element(prompt)` — reads a non-empty element string; returns None on
  EOF.
- `main()` — menu loop: make-set/find/union/connected/component-count/
  components/size/empty/exit with validation and EOF handling.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/70-disjoint-set-union/main.py
```

Sample run (user input shown in **bold**):

```
Disjoint-Set Union (Union-Find)

1. Make Set
2. Find
3. Union
4. Connected
5. Component Count
6. Components
7. Size
8. Is Empty
9. Exit
Choose an option (1-9): 1
Enter element: A
Created set { A }.

1. Make Set
2. Find
3. Union
4. Connected
5. Component Count
6. Components
7. Size
8. Is Empty
9. Exit
Choose an option (1-9): 1
Enter element: B
Created set { B }.

1. Make Set
2. Find
3. Union
4. Connected
5. Component Count
6. Components
7. Size
8. Is Empty
9. Exit
Choose an option (1-9): 3
Enter element x: A
Enter element y: B
United sets containing 'A' and 'B'.

1. Make Set
2. Find
3. Union
4. Connected
5. Component Count
6. Components
7. Size
8. Is Empty
9. Exit
Choose an option (1-9): 4
Enter element x: A
Enter element y: B
'A' and 'B' connected: True

1. Make Set
2. Find
3. Union
4. Connected
5. Component Count
6. Components
7. Size
8. Is Empty
9. Exit
Choose an option (1-9): 5
Component count: 1

1. Make Set
2. Find
3. Union
4. Connected
5. Component Count
6. Components
7. Size
8. Is Empty
9. Exit
Choose an option (1-9): 6
Components: {'A': ['A', 'B']}

1. Make Set
2. Find
3. Union
4. Connected
5. Component Count
6. Components
7. Size
8. Is Empty
9. Exit
Choose an option (1-9): 9
Goodbye!
```

Real output captured from the terminal:

- Make set A, B → `Created set { A }.` / `Created set { B }.`
- Make duplicate A → `Element 'A' already exists.`
- Union A, B → `United sets containing 'A' and 'B'.`
- Connected A, B → `'A' and 'B' connected: True` / Connected A, C →
  `'A' and 'C' connected: False`
- Component count → `Component count: 2` (before union) / `1` (after)
- Components → `Components: {'A': ['A', 'B', 'C', 'D']}`
- Find missing Z → `Element 'Z' not found.`

## 7. Key concepts learned

- Disjoint-set forest: each element points to a parent; the root represents
  the set.
- Path compression: during `find`, every node on the path is linked directly
  to the root, making future finds nearly O(1).
- Union by rank: attach the shorter tree under the taller root to keep trees
  shallow; increment rank only when ranks are equal.
- Nearly constant time: with both optimizations, `find` and `union` are
  effectively O(α(n)) where α is the inverse Ackermann function.

## 8. Complexity

- Amortized Time: make_set O(1), find O(α(n)), union O(α(n)),
  connected O(α(n)), where α is the inverse Ackermann function (nearly O(1)).
- Space: O(n) for n elements.

## 9. Try it Yourself

Add a `reset()` method that clears all sets. Also add a `same_component_size(x)`
method that returns how many elements are in `x`'s component. Test both.