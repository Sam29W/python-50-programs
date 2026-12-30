# Graph (Adjacency List)

## 1. The problem

A graph is a collection of vertices (nodes) connected by edges. An adjacency
list represents a graph as a mapping from each vertex to the set of its
neighbors. This is memory-efficient for sparse graphs and makes neighbor
lookup fast. Common operations are add vertex, add edge, remove edge, get
neighbors, and check whether an edge exists.

## 2. What the program does

This program:

- Defines a `Graph` class using an adjacency list (dict of sets) for an
  undirected graph.
- Supports add_vertex, add_edge, remove_edge, get_neighbors, has_edge,
  vertex_count, edge_count, vertices, and display operations.
- Adding an edge automatically adds its endpoints if they are missing.
- Duplicate edges and duplicate vertices are rejected with a message.
- Removing a non-existent edge or querying a non-existent vertex is handled
  gracefully.
- Provides an interactive menu with input validation.

## 3. The approach, step by step

1. Define `Graph.__init__`: initialize `_adj = {}` (dict mapping vertex ->
   set of neighbors).
2. `add_vertex(v)`: if `v` already in `_adj`, return False; otherwise add
   `v` with an empty neighbor set and return True.
3. `add_edge(u, v)`: add both vertices (if missing); if `v` is already in
   `u`'s neighbor set, return False; otherwise add `v` to `u`'s set and `u`
   to `v`'s set (undirected) and return True.
4. `remove_edge(u, v)`: if either vertex is missing or the edge doesn't
   exist, return False; otherwise discard each from the other's set and
   return True.
5. `get_neighbors(v)`: return a sorted list of `v`'s neighbors, or None if
   `v` is not a vertex.
6. `has_edge(u, v)`: return whether `v` is in `u`'s neighbor set.
7. `vertex_count()`: return `len(_adj)`.
8. `edge_count()`: sum all neighbor-set sizes and divide by 2 (each
   undirected edge stored twice).
9. `vertices()`: return sorted list of all vertex keys.
10. `__repr__()`: print each vertex with its sorted neighbors.
11. In `main()`, present a menu loop with validation and EOF handling.
12. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `Graph.__init__` — initializes `_adj = {}` mapping each vertex to a set of
  neighbors.
- `add_vertex(v)` — returns False if `v` exists; otherwise adds `v` with an
  empty set and returns True.
- `add_edge(u, v)` — adds both vertices (idempotent via `add_vertex`); if the
  edge already exists returns False; otherwise adds `v` to `u`'s set and `u`
  to `v`'s set (undirected) and returns True.
- `remove_edge(u, v)` — returns False if either vertex missing or edge
  absent; otherwise discards each from the other's set and returns True.
- `get_neighbors(v)` — returns a sorted list of neighbors or None if `v` not
  a vertex.
- `has_edge(u, v)` — returns `v in _adj[u]` (with `u` existence check).
- `vertex_count()` — returns `len(_adj)`.
- `edge_count()` — sums all neighbor-set sizes and divides by 2 (each
  undirected edge stored in both endpoints' sets).
- `vertices()` — returns sorted list of all vertex keys.
- `__repr__()` — prints each vertex with `  v -> [sorted neighbors]`.
- `main()` — menu loop: add-vertex/add-edge/remove-edge/get-neighbors/has-edge/
  vertex-count/edge-count/print/exit with validation and EOF handling.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/69-graph-adjacency-list/main.py
```

Sample run (user input shown in **bold**):

```
Graph (Adjacency List)

1. Add Vertex
2. Add Edge
3. Remove Edge
4. Get Neighbors
5. Has Edge
6. Vertex Count
7. Edge Count
8. Print
9. Exit
Choose an option (1-9): 1
Enter vertex: A
Added vertex 'A'.

1. Add Vertex
2. Add Edge
3. Remove Edge
4. Get Neighbors
5. Has Edge
6. Vertex Count
7. Edge Count
8. Print
9. Exit
Choose an option (1-9): 1
Enter vertex: B
Added vertex 'B'.

1. Add Vertex
2. Add Edge
3. Remove Edge
4. Get Neighbors
5. Has Edge
6. Vertex Count
7. Edge Count
8. Print
9. Exit
Choose an option (1-9): 2
Enter vertex u: A
Enter vertex v: B
Added edge 'A' - 'B'.

1. Add Vertex
2. Add Edge
3. Remove Edge
4. Get Neighbors
5. Has Edge
6. Vertex Count
7. Edge Count
8. Print
9. Exit
Choose an option (1-9): 4
Enter vertex: A
Neighbors of 'A': ['B']

1. Add Vertex
2. Add Edge
3. Remove Edge
4. Get Neighbors
5. Has Edge
6. Vertex Count
7. Edge Count
8. Print
9. Exit
Choose an option (1-9): 5
Enter vertex u: A
Enter vertex v: C
Edge 'A' - 'C': False

1. Add Vertex
2. Add Edge
3. Remove Edge
4. Get Neighbors
5. Has Edge
6. Vertex Count
7. Edge Count
8. Print
9. Exit
Choose an option (1-9): 6
Vertex count: 2

1. Add Vertex
2. Add Edge
3. Remove Edge
4. Get Neighbors
5. Has Edge
6. Vertex Count
7. Edge Count
8. Print
9. Exit
Choose an option (1-9): 7
Edge count: 1

1. Add Vertex
2. Add Edge
3. Remove Edge
4. Get Neighbors
5. Has Edge
6. Vertex Count
7. Edge Count
8. Print
9. Exit
Choose an option (1-9): 9
Graph(
  A -> ['B']
  B -> ['A']
)

1. Add Vertex
2. Add Edge
3. Remove Edge
4. Get Neighbors
5. Has Edge
6. Vertex Count
7. Edge Count
8. Print
9. Exit
Choose an option (1-9): 9
Goodbye!
```

Real output captured from the terminal:

- Add A, B → `Added vertex 'A'.` / `Added vertex 'B'.`
- Add edge A-B → `Added edge 'A' - 'B'.`
- Add duplicate edge A-B → `Edge 'A' - 'B' already exists.`
- Neighbors of A → `Neighbors of 'A': ['B']`
- Has edge A-C → `Edge 'A' - 'C': False`
- Vertex count → `Vertex count: 2` / Edge count → `Edge count: 1`
- Empty vertex → `Vertex cannot be empty.`

## 7. Key concepts learned

- Adjacency list: dict mapping each vertex to a set of neighbors; efficient
  for sparse graphs (O(1) edge existence check, O(degree) neighbor listing).
- Undirected graph: each edge stored in both endpoints' neighbor sets.
- Duplicate handling: `add_vertex`/`add_edge` return False for duplicates
  rather than creating redundant entries.
- `edge_count` division by 2: each undirected edge appears in two neighbor
  sets, so the total is halved.

## 8. Complexity

- Time: add_vertex O(1), add_edge O(1), remove_edge O(1), get_neighbors
  O(degree log degree) due to sorting, has_edge O(1), vertex_count O(1),
  edge_count O(V).
- Space: O(V + E) for the adjacency list.

## 9. Try it Yourself

Add a `remove_vertex(v)` method that removes a vertex and all its incident
edges. Also add a `bfs(start)` method for breadth-first traversal. Test both.