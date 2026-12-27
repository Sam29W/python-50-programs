"""Graph adjacency list.

Implements an undirected graph using an adjacency list (dict of sets).
Supports add_vertex, add_edge, remove_edge, get_neighbors, has_edge,
vertex_count, edge_count, and display operations.
"""


class Graph:
    """Undirected graph implemented with an adjacency list."""

    def __init__(self):
        self._adj = {}

    def add_vertex(self, v):
        """Add vertex `v`. Returns True if added, False if already present."""
        if v in self._adj:
            return False
        self._adj[v] = set()
        return True

    def add_edge(self, u, v):
        """Add an undirected edge between `u` and `v`.

        Adds both vertices if missing. Returns True if the edge was added,
        False if it already existed.
        """
        self.add_vertex(u)
        self.add_vertex(v)
        if v in self._adj[u]:
            return False  # Edge already exists
        self._adj[u].add(v)
        self._adj[v].add(u)
        return True

    def remove_edge(self, u, v):
        """Remove the edge between `u` and `v`. Returns True if removed."""
        if u not in self._adj or v not in self._adj:
            return False
        if v not in self._adj[u]:
            return False  # No such edge
        self._adj[u].discard(v)
        self._adj[v].discard(u)
        return True

    def get_neighbors(self, v):
        """Return a sorted list of neighbors of `v`, or None if not a vertex."""
        if v not in self._adj:
            return None
        return sorted(self._adj[v])

    def has_edge(self, u, v):
        """Return True if an edge exists between `u` and `v`."""
        return u in self._adj and v in self._adj[u]

    def vertex_count(self):
        """Return the number of vertices."""
        return len(self._adj)

    def edge_count(self):
        """Return the number of edges (each undirected edge counted once)."""
        count = sum(len(neighbors) for neighbors in self._adj.values())
        return count // 2

    def vertices(self):
        """Return a sorted list of all vertices."""
        return sorted(self._adj.keys())

    def __repr__(self):
        lines = []
        for v in sorted(self._adj):
            neighbors = sorted(self._adj[v])
            lines.append(f"  {v} -> {neighbors}")
        return "Graph(\n" + "\n".join(lines) + "\n)"


def main():
    """Run the graph adjacency list demo."""
    print("Graph (Adjacency List)")
    graph = Graph()

    while True:
        print("\n1. Add Vertex\n2. Add Edge\n3. Remove Edge\n4. Get Neighbors\n"
              "5. Has Edge\n6. Vertex Count\n7. Edge Count\n8. Print\n9. Exit")
        try:
            choice = input("Choose an option (1-9): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            try:
                v = input("Enter vertex: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if v == "":
                print("Vertex cannot be empty.")
                continue
            if graph.add_vertex(v):
                print(f"Added vertex {v!r}.")
            else:
                print(f"Vertex {v!r} already exists.")
        elif choice == "2":
            try:
                u = input("Enter vertex u: ").strip()
                v = input("Enter vertex v: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if u == "" or v == "":
                print("Vertices cannot be empty.")
                continue
            if graph.add_edge(u, v):
                print(f"Added edge {u!r} - {v!r}.")
            else:
                print(f"Edge {u!r} - {v!r} already exists.")
        elif choice == "3":
            try:
                u = input("Enter vertex u: ").strip()
                v = input("Enter vertex v: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if u == "" or v == "":
                print("Vertices cannot be empty.")
                continue
            if graph.remove_edge(u, v):
                print(f"Removed edge {u!r} - {v!r}.")
            else:
                print(f"Edge {u!r} - {v!r} not found.")
        elif choice == "4":
            try:
                v = input("Enter vertex: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if v == "":
                print("Vertex cannot be empty.")
                continue
            neighbors = graph.get_neighbors(v)
            if neighbors is None:
                print(f"Vertex {v!r} not found.")
            else:
                print(f"Neighbors of {v!r}: {neighbors}")
        elif choice == "5":
            try:
                u = input("Enter vertex u: ").strip()
                v = input("Enter vertex v: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if u == "" or v == "":
                print("Vertices cannot be empty.")
                continue
            print(f"Edge {u!r} - {v!r}: {graph.has_edge(u, v)}")
        elif choice == "6":
            print(f"Vertex count: {graph.vertex_count()}")
        elif choice == "7":
            print(f"Edge count: {graph.edge_count()}")
        elif choice == "8":
            print(graph)
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-9.")


if __name__ == "__main__":
    main()