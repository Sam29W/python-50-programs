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