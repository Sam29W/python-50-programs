"""
Dijkstra's Shortest Path Algorithm Implementation

Finds the shortest path from a source node to all other nodes in a weighted graph
with non-negative edge weights using a priority queue (min-heap).
"""

import heapq
from typing import Dict, List, Tuple, Optional, Set
from dataclasses import dataclass, field


@dataclass
class Graph:
    """Weighted directed graph using adjacency list representation."""
    vertices: int
    adj: Dict[int, List[Tuple[int, float]]] = field(default_factory=dict)

    def __post_init__(self):
        self.adj = {i: [] for i in range(self.vertices)}

    def add_edge(self, u: int, v: int, weight: float) -> None:
        """Add a directed edge from u to v with given weight."""
        if weight < 0:
            raise ValueError("Dijkstra's algorithm requires non-negative weights")
        self.adj[u].append((v, weight))

    def add_undirected_edge(self, u: int, v: int, weight: float) -> None:
        """Add an undirected edge (bidirectional)."""
        self.add_edge(u, v, weight)
        self.add_edge(v, u, weight)


@dataclass
class ShortestPathResult:
    """Result of Dijkstra's algorithm."""
    distances: Dict[int, float]
    predecessors: Dict[int, Optional[int]]
    source: int


def dijkstra(graph: Graph, source: int) -> ShortestPathResult:
    """
    Dijkstra's algorithm for single-source shortest paths.

    Time Complexity: O((V + E) log V) using binary heap
    Space Complexity: O(V)

    Args:
        graph: Weighted graph with non-negative edges
        source: Starting vertex

    Returns:
        ShortestPathResult with distances and predecessors
    """
    # Initialize distances to infinity, source to 0
    distances = {v: float('inf') for v in range(graph.vertices)}
    distances[source] = 0.0

    # Predecessors for path reconstruction
    predecessors = {v: None for v in range(graph.vertices)}

    # Visited set
    visited: Set[int] = set()

    # Priority queue: (distance, vertex)
    pq: List[Tuple[float, int]] = [(0.0, source)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        # Skip if we've already found a shorter path
        if u in visited:
            continue
        visited.add(u)

        # If current distance is greater than known distance, skip
        if current_dist > distances[u]:
            continue

        # Relax edges
        for v, weight in graph.adj[u]:
            if v in visited:
                continue

            new_dist = distances[u] + weight
            if new_dist < distances[v]:
                distances[v] = new_dist
                predecessors[v] = u
                heapq.heappush(pq, (new_dist, v))

    return ShortestPathResult(distances, predecessors, source)


def reconstruct_path(result: ShortestPathResult, target: int) -> List[int]:
    """Reconstruct shortest path from source to target."""
    path = []
    current = target

    while current is not None:
        path.append(current)
        current = result.predecessors[current]

    path.reverse()

    # Check if path is valid (source reachable)
    if path[0] != result.source:
        return []

    return path


def print_graph(graph: Graph) -> None:
    """Print graph in readable format."""
    print(f"Graph with {graph.vertices} vertices:")
    for u in range(graph.vertices):
        edges = graph.adj[u]
        if edges:
            edge_str = ", ".join(f"{u} -> {v} (weight: {w})" for v, w in edges)
            print(f"  {edge_str}")


def main() -> None:
    print("=" * 60)
    print("DIJKSTRA'S SHORTEST PATH ALGORITHM")
    print("=" * 60)

    # Example 1: Simple weighted graph
    print("\n--- Example 1: Simple Graph ---")
    g1 = Graph(5)
    g1.add_edge(0, 1, 4)
    g1.add_edge(0, 2, 2)
    g1.add_edge(1, 2, 1)
    g1.add_edge(1, 3, 5)
    g1.add_edge(2, 3, 8)
    g1.add_edge(2, 4, 10)
    g1.add_edge(3, 4, 2)
    g1.add_edge(3, 1, 3)  # Additional edge

    print_graph(g1)

    source = 0
    result = dijkstra(g1, source)

    print(f"\nShortest distances from vertex {source}:")
    for v in range(g1.vertices):
        dist = result.distances[v]
        if dist == float('inf'):
            print(f"  Vertex {v}: UNREACHABLE")
        else:
            path = reconstruct_path(result, v)
            print(f"  Vertex {v}: distance = {dist}, path = {' -> '.join(map(str, path))}")

    # Example 2: Undirected graph (like road network)
    print("\n--- Example 2: Undirected Graph (Road Network) ---")
    g2 = Graph(6)
    # Cities: 0=A, 1=B, 2=C, 3=D, 4=E, 5=F
    g2.add_undirected_edge(0, 1, 10)  # A-B: 10km
    g2.add_undirected_edge(0, 2, 15)  # A-C: 15km
    g2.add_undirected_edge(1, 2, 5)   # B-C: 5km
    g2.add_undirected_edge(1, 3, 20)  # B-D: 20km
    g2.add_undirected_edge(2, 3, 10)  # C-D: 10km
    g2.add_undirected_edge(2, 4, 25)  # C-E: 25km
    g2.add_undirected_edge(3, 4, 5)   # D-E: 5km
    g2.add_undirected_edge(3, 5, 15)  # D-F: 15km
    g2.add_undirected_edge(4, 5, 10)  # E-F: 10km

    city_names = ['A', 'B', 'C', 'D', 'E', 'F']
    print_graph(g2)

    source = 0  # Start from A
    result2 = dijkstra(g2, source)

    print(f"\nShortest routes from City {city_names[source]}:")
    for v in range(g2.vertices):
        dist = result2.distances[v]
        if dist != float('inf'):
            path = reconstruct_path(result2, v)
            path_names = ' -> '.join(city_names[i] for i in path)
            print(f"  To {city_names[v]}: {dist}km ({path_names})")

    # Example 3: Graph with unreachable vertices
    print("\n--- Example 3: Graph with Unreachable Vertices ---")
    g3 = Graph(4)
    g3.add_edge(0, 1, 5)
    g3.add_edge(1, 2, 3)
    # Vertex 3 is isolated

    result3 = dijkstra(g3, 0)
    print(f"From vertex 0:")
    for v in range(g3.vertices):
        dist = result3.distances[v]
        if dist == float('inf'):
            print(f"  Vertex {v}: UNREACHABLE")
        else:
            path = reconstruct_path(result3, v)
            print(f"  Vertex {v}: distance = {dist}, path = {' -> '.join(map(str, path))}")

    # Interactive mode
    print("\n--- Interactive Mode ---")
    print("Enter your own graph (or press Enter to skip):")
    try:
        n = input("Number of vertices: ").strip()
        if n:
            n = int(n)
            g = Graph(n)
            print("Enter edges as 'u v weight' (empty line to finish):")
            while True:
                line = input("Edge: ").strip()
                if not line:
                    break
                parts = line.split()
                if len(parts) == 3:
                    u, v, w = int(parts[0]), int(parts[1]), float(parts[2])
                    if 0 <= u < n and 0 <= v < n:
                        g.add_edge(u, v, w)
                    else:
                        print(f"  Invalid vertex (must be 0-{n-1})")
                else:
                    print("  Format: u v weight")

            source = int(input(f"Source vertex (0-{n-1}): "))
            if 0 <= source < n:
                result = dijkstra(g, source)
                print(f"\nShortest distances from vertex {source}:")
                for v in range(n):
                    dist = result.distances[v]
                    if dist == float('inf'):
                        print(f"  Vertex {v}: UNREACHABLE")
                    else:
                        path = reconstruct_path(result, v)
                        print(f"  Vertex {v}: distance = {dist}, path = {' -> '.join(map(str, path))}")
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()