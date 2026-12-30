"""Depth-First Search (DFS).

Performs depth-first traversal on an undirected graph given as adjacency-list
input. Reads edges, builds the graph, reads a start node, and prints the DFS
visit order. Uses recursion with a visited set.
"""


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


def dfs(graph, start):
    """Return the DFS visit order starting from `start`.

    graph: dict mapping node -> set of neighbor nodes
    start: the node to begin traversal from
    Returns a list of nodes in DFS visit order.
    """
    visited = set()
    order = []

    def dfs_visit(node):
        visited.add(node)
        order.append(node)
        # Visit neighbors in sorted order for deterministic output
        for neighbor in sorted(graph.get(node, set())):
            if neighbor not in visited:
                dfs_visit(neighbor)

    dfs_visit(start)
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
    """Run the DFS program."""
    print("Depth-First Search (DFS)")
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

    order = dfs(graph, start)
    print(f"DFS visit order starting from {start}: {order}")


if __name__ == "__main__":
    main()