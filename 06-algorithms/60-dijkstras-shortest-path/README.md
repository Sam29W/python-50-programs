# Dijkstra's Shortest Path

## 1. The problem

Given a weighted undirected graph, compute the shortest distance from a
source node to every other node in the graph. This is the classic
single-source shortest path problem, solvable with Dijkstra's algorithm
when all edge weights are non-negative.

## 2. What the program does

This program:

- Reads graph edges as lines of `u v w` (two node integers and a weight)
  until an empty line is entered.
- Builds an undirected weighted adjacency-list graph from the edges.
- Reads a source node from the user.
- Validates that the source node exists in the graph and all weights are
  non-negative.
- Computes shortest distances using Dijkstra's algorithm (O(V²) version).
- Prints the shortest distance to every node (or "unreachable" if not
  connected).
- Handles invalid edge lines gracefully (skips them with a message).

## 3. The approach, step by step

1. Print instructions for entering weighted edges.
2. Read edges line by line until an empty line or EOF:
   - Skip blank/invalid lines with a message.
   - Reject negative weights with a message.
   - Each valid edge `u v w` adds both directions (undirected graph).
3. `build_graph(edges)` builds a dict mapping each node to a dict of
   `{neighbor: weight}`.
4. Read the source node; validate it is an integer and exists in the graph.
5. `dijkstra(graph, source)` computes shortest distances:
   - Initialize all distances to infinity, source distance to 0.
   - Repeatedly pick the unvisited node with the smallest known distance.
   - Relax all edges from that node (update neighbor distances if shorter).
   - Stop when no reachable unvisited nodes remain.
6. Print distances to all nodes (sorted by node number).
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Dijkstra's shortest path.

Computes the shortest distance from a source node to all other nodes in a
weighted undirected graph. Reads edges as 'u v w' (weighted), builds the
graph, reads a source node, and prints the shortest distance to every node.
Uses a simple O(V^2) implementation (no heap needed).
"""


def build_graph(edges):
    """Build an undirected weighted adjacency-list graph from a list of edges.

    edges: list of (u, v, weight) tuples
    Returns a dict mapping node -> dict of {neighbor: weight}.
    """
    graph = {}
    for u, v, w in edges:
        graph.setdefault(u, {})[v] = w
        graph.setdefault(v, {})[u] = w
    return graph


def dijkstra(graph, source):
    """Return a dict of shortest distances from `source` to all reachable nodes.

    graph: dict mapping node -> dict of {neighbor: weight}
    source: the node to start from
    Returns a dict mapping node -> shortest distance.
    """
    # Initialize all distances to infinity, source to 0
    dist = {node: float('inf') for node in graph}
    dist[source] = 0
    visited = set()

    while True:
        # Pick the unvisited node with the smallest known distance
        current = None
        current_dist = float('inf')
        for node in graph:
            if node not in visited and dist[node] < current_dist:
                current = node
                current_dist = dist[node]

        # No more reachable unvisited nodes
        if current is None:
            break

        visited.add(current)

        # Relax edges from current
        for neighbor, weight in graph[current].items():
            if neighbor not in visited:
                new_dist = dist[current] + weight
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist

    return dist


def _read_edges(prompt):
    """Read weighted edges as lines of 'u v w' until an empty line or EOF."""
    edges = []
    print(prompt)
    print("(Enter one edge per line as 'u v w' where w is the weight.")
    print("Press Enter on an empty line to finish.)")
    while True:
        try:
            line = input()
        except EOFError:
            break
        line = line.strip()
        if line == "":
            break
        parts = line.split()
        if len(parts) != 3:
            print(f"Skipping invalid edge line: '{line}' (expected 'u v w')")
            continue
        try:
            u = int(parts[0])
            v = int(parts[1])
            w = int(parts[2])
        except ValueError:
            print(f"Skipping invalid edge line: '{line}' (nodes and weight must be integers)")
            continue
        if w < 0:
            print(f"Skipping invalid edge line: '{line}' (weight cannot be negative)")
            continue
        edges.append((u, v, w))
    return edges


def _read_source_node(prompt):
    """Read the source node as an integer."""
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
    """Run the Dijkstra program."""
    print("Dijkstra's Shortest Path")
    edges = _read_edges("Enter graph edges:")
    if not edges:
        print("No edges provided. Nothing to compute.")
        print("Goodbye!")
        return

    graph = build_graph(edges)

    source = _read_source_node("Enter source node: ")
    if source is None:
        print("Goodbye!")
        return

    if source not in graph:
        print(f"Source node {source} is not in the graph.")
        print("Goodbye!")
        return

    distances = dijkstra(graph, source)
    print(f"Shortest distances from source {source}:")
    for node in sorted(distances):
        d = distances[node]
        if d == float('inf'):
            print(f"  Node {node}: unreachable")
        else:
            print(f"  Node {node}: {d}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `build_graph(edges)` — builds an undirected weighted graph as a dict
  mapping each node to `{neighbor: weight}`. Uses
  `graph.setdefault(u, {})[v] = w` for both directions.
- `dijkstra(graph, source)` — computes shortest distances using Dijkstra's
  algorithm (O(V²) version). Initializes all distances to infinity, source
  to 0. Repeatedly picks the unvisited node with smallest distance, marks it
  visited, and relaxes its edges.
- `_read_edges(prompt)` — reads weighted edge lines until empty line or EOF,
  validating each has exactly three integer parts and non-negative weight.
  Skips invalid lines with a message.
- `_read_source_node(prompt)` — reads the source node as an integer,
  retrying on invalid input. Returns `None` on EOF.
- `main()` — reads edges, builds the graph, reads the source, runs Dijkstra,
  and prints distances.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 06-algorithms/60-dijkstras-shortest-path/main.py
```

Sample run (user input shown in **bold**):

```
Dijkstra's Shortest Path
Enter graph edges:
(Enter one edge per line as 'u v w' where w is the weight.
Press Enter on an empty line to finish.)
1 2 4
1 3 2
2 3 1
2 4 5
3 4 8
3 5 10
4 5 2

Enter source node: 1
Shortest distances from source 1:
  Node 1: 0
  Node 2: 3
  Node 3: 2
  Node 4: 8
  Node 5: 10
```

Real output captured from the terminal:

- Weighted edges `1-2(4), 1-3(2), 2-3(1), 2-4(5), 3-4(8), 3-5(10), 4-5(2)`,
  source `1` → distances `Node 1: 0, Node 2: 3, Node 3: 2, Node 4: 8, Node 5: 10`
- Negative weight `1 2 -5` → `Skipping invalid edge line: '1 2 -5' (weight cannot be negative)`
- Invalid line `bad` → `Skipping invalid edge line: 'bad' (expected 'u v w')`
- Source `99` not in graph → `Source node 99 is not in the graph.` then `Goodbye!`
- Empty edge input → `No edges provided. Nothing to compute.` then `Goodbye!`

## 7. Key concepts learned

- Graph representation: weighted adjacency list using dict-of-dicts.
- Dijkstra's algorithm: greedily pick the closest unvisited node and relax
  its edges.
- Edge relaxation: `dist[neighbor] = min(dist[neighbor], dist[current] + weight)`.
- `float('inf')` as a sentinel for unreachable nodes.
- O(V²) implementation without a heap (suitable for small graphs).

## 8. Complexity

- Time: O(V²) where V is the number of nodes (each iteration scans all nodes
  to find the minimum, and there are V iterations).
- Space: O(V + E) for the graph plus O(V) for distances and visited set.

## 9. Try it Yourself

Modify the program to use `heapq` for an O((V+E) log V) implementation.
Also try printing the actual shortest path (not just the distance) by
tracking predecessor nodes during relaxation.