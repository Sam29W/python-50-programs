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