# Breadth-First Search (BFS)

## 1. The problem

Given an undirected graph, traverse it breadth-first starting from a given
node and print the order in which nodes are visited. Breadth-first search
explores all neighbors at the present depth before moving on to nodes at the
next depth level.

## 2. What the program does

This program:

- Reads graph edges as lines of `u v` (two integers per line) until an empty
  line is entered.
- Builds an undirected adjacency-list graph from the edges.
- Reads a start node from the user.
- Validates that the start node exists in the graph.
- Performs BFS using `collections.deque` as a queue.
- Prints the BFS visit order (neighbors visited in sorted order for
  deterministic output).
- Handles invalid edge lines gracefully (skips them with a message).

## 3. The approach, step by step

1. Print instructions for entering edges.
2. Read edges line by line until an empty line or EOF:
   - Skip blank/invalid lines with a message.
   - Each valid edge `u v` adds both directions (undirected graph).
3. `build_graph(edges)` builds a dict mapping each node to a set of its
   neighbors.
4. Read the start node; validate it is an integer and exists in the graph.
5. `bfs(graph, start)` performs BFS:
   - Uses a `visited` set to avoid revisiting nodes.
   - Uses `collections.deque` as a FIFO queue.
   - Pops from the left, appends unvisited neighbors to the right.
   - Returns the list of nodes in visit order.
6. Print the BFS visit order.
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Breadth-First Search (BFS).

Performs breadth-first traversal on an undirected graph given as adjacency-list
input. Reads edges, builds the graph, reads a start node, and prints the BFS
visit order. Uses collections.deque for the queue.
"""

from collections import deque


def build_graph(edges):
    """Build an undirected adjacency-list graph from a list of edges.

    edges: list of (u, v) tuples
    Returns a dict mapping node -> set of neighbor nodes.
    """
    graph = {}
    for u, v in edges:
        graph.setdefault(u, set()).add(v)
        graph.setdefault(v, set()).add(u)
    return graph


def bfs(graph, start):
    """Return the BFS visit order starting from `start`.

    graph: dict mapping node -> set of neighbor nodes
    start: the node to begin traversal from
    Returns a list of nodes in BFS visit order.
    """
    visited = set()
    order = []
    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        order.append(node)
        # Visit neighbors in sorted order for deterministic output
        for neighbor in sorted(graph.get(node, set())):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def _read_edges(prompt):
    """Read edges as lines of 'u v' until an empty line or EOF."""
    edges = []
    print(prompt)
    print("(Enter one edge per line as 'u v'. Press Enter on an empty line to finish.)")
    while True:
        try:
            line = input()
        except EOFError:
            break
        line = line.strip()
        if line == "":
            break
        parts = line.split()
        if len(parts) != 2:
            print(f"Skipping invalid edge line: '{line}' (expected 'u v')")
            continue
        try:
            u = int(parts[0])
            v = int(parts[1])
        except ValueError:
            print(f"Skipping invalid edge line: '{line}' (nodes must be integers)")
            continue
        edges.append((u, v))
    return edges


def _read_start_node(prompt):
    """Read the start node as an integer."""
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
    """Run the BFS program."""
    print("Breadth-First Search (BFS)")
    edges = _read_edges("Enter graph edges:")
    if not edges:
        print("No edges provided. Nothing to traverse.")
        print("Goodbye!")
        return

    graph = build_graph(edges)

    start = _read_start_node("Enter start node: ")
    if start is None:
        print("Goodbye!")
        return

    if start not in graph:
        print(f"Start node {start} is not in the graph.")
        print("Goodbye!")
        return

    order = bfs(graph, start)
    print(f"BFS visit order starting from {start}: {order}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `from collections import deque` — imports the double-ended queue for O(1)
  popleft/append operations.
- `build_graph(edges)` — builds an undirected graph as a dict mapping each
  node to a set of neighbors. Uses `graph.setdefault(u, set()).add(v)` to add
  edges in both directions.
- `bfs(graph, start)` — performs BFS using `deque` as a FIFO queue. Pops nodes
  from the left, appends them to the visit order, and enqueues unvisited
  neighbors in sorted order.
- `_read_edges(prompt)` — reads edge lines until an empty line or EOF,
  validating each has exactly two integer parts. Skips invalid lines with a
  message.
- `_read_start_node(prompt)` — reads the start node as an integer, retrying
  on invalid input. Returns `None` on EOF.
- `main()` — reads edges, builds the graph, reads the start node, runs BFS,
  and prints the order.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 06-algorithms/59-breadth-first-search/main.py
```

Sample run (user input shown in **bold**):

```
Breadth-First Search (BFS)
Enter graph edges:
(Enter one edge per line as 'u v'. Press Enter on an empty line to finish.)
1 2
1 3
2 4
2 5
3 6

Enter start node: 1
BFS visit order starting from 1: [1, 2, 3, 4, 5, 6]
```

Real output captured from the terminal:

- Edges `1-2, 1-3, 2-4, 2-5, 3-6`, start `1` → `BFS visit order starting from 1: [1, 2, 3, 4, 5, 6]`
- Invalid edge line `bad` → `Skipping invalid edge line: 'bad' (expected 'u v')`
- Start node `99` not in graph → `Start node 99 is not in the graph.` then `Goodbye!`
- Empty edge input → `No edges provided. Nothing to traverse.` then `Goodbye!`

## 7. Key concepts learned

- Graph representation: adjacency list using a dict of sets.
- Breadth-first search: explore all neighbors at the current depth before
  moving to the next depth level.
- `collections.deque`: efficient FIFO queue with O(1) popleft and append.
- `visited` set: prevents revisiting nodes and infinite loops in cyclic graphs.
- Sorted neighbor iteration: deterministic output for testing.

## 8. Complexity

- Time: O(V + E) where V is the number of nodes and E is the number of edges
  (each node and edge processed once).
- Space: O(V + E) for the graph plus O(V) for the visited set and queue.

## 9. Try it Yourself

Modify the program to handle directed graphs (only add `u -> v`, not `v -> u`).
Also try printing the shortest path (in terms of number of edges) from the
start node to each reachable node.