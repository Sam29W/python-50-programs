"""
Minimum Spanning Tree - Kruskal's Algorithm with Union-Find

Find a subset of edges that connects all vertices with minimum total weight
and no cycles. Uses Union-Find (Disjoint Set Union) for cycle detection.
"""

from typing import List, Tuple, Set
from dataclasses import dataclass, field
import heapq


@dataclass
class Edge:
    """Weighted undirected edge."""
    u: int
    v: int
    weight: float

    def __lt__(self, other):
        return self.weight < other.weight


class UnionFind:
    """Union-Find (Disjoint Set Union) with path compression and union by rank."""

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        """Find with path compression."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """Union by rank. Returns True if merged, False if already in same set."""
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False

        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1

        self.components -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


@dataclass
class Graph:
    """Undirected weighted graph."""
    vertices: int
    edges: List[Edge] = field(default_factory=list)

    def add_edge(self, u: int, v: int, weight: float) -> None:
        if 0 <= u < self.vertices and 0 <= v < self.vertices:
            self.edges.append(Edge(u, v, weight))


@dataclass
class MSTResult:
    """Result of MST algorithm."""
    edges: List[Edge]
    total_weight: float
    is_spanning: bool


def kruskal(graph: Graph) -> MSTResult:
    """
    Kruskal's MST algorithm.

    Time Complexity: O(E log E) for sorting + O(E α(V)) for Union-Find
    Space Complexity: O(V + E)

    Args:
        graph: Undirected weighted graph

    Returns:
        MSTResult with MST edges and total weight
    """
    # Sort edges by weight
    sorted_edges = sorted(graph.edges)

    uf = UnionFind(graph.vertices)
    mst_edges = []
    total_weight = 0.0

    for edge in sorted_edges:
        if uf.union(edge.u, edge.v):
            mst_edges.append(edge)
            total_weight += edge.weight

            # Early termination if we have V-1 edges
            if len(mst_edges) == graph.vertices - 1:
                break

    is_spanning = len(mst_edges) == graph.vertices - 1
    return MSTResult(mst_edges, total_weight, is_spanning)


def prim(graph: Graph, start: int = 0) -> MSTResult:
    """
    Prim's MST algorithm (alternative implementation).

    Time Complexity: O(E log V) with binary heap
    Space Complexity: O(V + E)
    """
    # Build adjacency list
    adj = [[] for _ in range(graph.vertices)]
    for edge in graph.edges:
        adj[edge.u].append((edge.v, edge.weight))
        adj[edge.v].append((edge.u, edge.weight))

    visited = [False] * graph.vertices
    mst_edges = []
    total_weight = 0.0

    # Min-heap: (weight, u, v)
    pq = [(0.0, start, start)]

    while pq and len(mst_edges) < graph.vertices - 1:
        weight, u, v = heapq.heappop(pq)

        if visited[v]:
            continue

        visited[v] = True
        if u != v:  # Skip the initial dummy edge
            mst_edges.append(Edge(u, v, weight))
            total_weight += weight

        for to, w in adj[v]:
            if not visited[to]:
                heapq.heappush(pq, (w, v, to))

    is_spanning = len(mst_edges) == graph.vertices - 1
    return MSTResult(mst_edges, total_weight, is_spanning)


def print_mst(graph: Graph, result: MSTResult, name: str = "MST") -> None:
    """Print MST result."""
    print(f"\n{name}:")
    print(f"  Total Weight: {result.total_weight:.2f}")
    print(f"  Spanning: {result.is_spanning}")
    print(f"  Edges ({len(result.edges)}):")
    for e in result.edges:
        print(f"    {e.u} -- {e.v} (weight: {e.weight})")


def second_best_mst(graph: Graph) -> MSTResult:
    """
    Find second-best MST using edge replacement.
    For each edge in MST, try replacing with next best edge.
    """
    # Get MST first
    mst_result = kruskal(graph)
    if not mst_result.is_spanning:
        return MSTResult([], float('inf'), False)

    mst_edges_set = set((min(e.u, e.v), max(e.u, e.v)) for e in mst_result.edges)
    best_second = float('inf')
    best_edges = None

    # For each MST edge, try removing it and finding replacement
    for mst_edge in mst_result.edges:
        # Create graph without this edge
        temp_graph = Graph(graph.vertices)
        for e in graph.edges:
            if (e.u, e.v) != (mst_edge.u, mst_edge.v) and (e.u, e.v) != (mst_edge.v, mst_edge.u):
                temp_graph.add_edge(e.u, e.v, e.weight)

        # Find MST without this edge
        temp_result = kruskal(temp_graph)
        if temp_result.is_spanning and temp_result.total_weight < best_second:
            best_second = temp_result.total_weight
            best_edges = temp_result.edges

    return MSTResult(best_edges or [], best_second, best_edges is not None)


def main() -> None:
    print("=" * 60)
    print("MINIMUM SPANNING TREE - KRUSKAL'S ALGORITHM")
    print("=" * 60)

    # Example 1: Simple graph
    print("\n--- Example 1: Simple Graph ---")
    g1 = Graph(5)
    edges1 = [
        (0, 1, 2), (0, 3, 6),
        (1, 2, 3), (1, 3, 8), (1, 4, 5),
        (2, 4, 7),
        (3, 4, 9)
    ]
    for u, v, w in edges1:
        g1.add_edge(u, v, w)

    result1 = kruskal(g1)
    prim1 = prim(g1, 0)

    print("Graph edges:")
    for e in g1.edges:
        print(f"  {e.u} -- {e.v} (weight: {e.weight})")

    print_mst(g1, result1, "Kruskal MST")
    print_mst(g1, prim1, "Prim MST")
    print(f"Both match: {abs(result1.total_weight - prim1.total_weight) < 0.001}")

    # Second best MST
    second1 = second_best_mst(g1)
    if second1.is_spanning:
        print_mst(g1, second1, "Second Best MST")

    # Example 2: Disconnected graph (no MST)
    print("\n--- Example 2: Disconnected Graph ---")
    g2 = Graph(4)
    g2.add_edge(0, 1, 1)
    g2.add_edge(2, 3, 2)
    # No connection between {0,1} and {2,3}

    result2 = kruskal(g2)
    print(f"Graph has 2 components")
    print_mst(g2, result2, "Kruskal (Partial)")

    # Example 3: Larger graph with multiple equal weights
    print("\n--- Example 3: Graph with Equal Weights ---")
    g3 = Graph(6)
    # Complete graph K6 with some equal weights
    edges3 = [
        (0, 1, 1), (0, 2, 1), (0, 3, 2), (0, 4, 3), (0, 5, 3),
        (1, 2, 2), (1, 3, 2), (1, 4, 1), (1, 5, 4),
        (2, 3, 3), (2, 4, 2), (2, 5, 1),
        (3, 4, 1), (3, 5, 2),
        (4, 5, 1)
    ]
    for u, v, w in edges3:
        g3.add_edge(u, v, w)

    result3 = kruskal(g3)
    print_mst(g3, result3, "Kruskal MST")

    # Example 4: Real-world - network design
    print("\n--- Example 4: Network Design (Cities) ---")
    cities = ["NYC", "LA", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio"]
    g4 = Graph(len(cities))

    # Distances (simplified)
    city_edges = [
        (0, 1, 2450), (0, 2, 790), (0, 3, 1630), (0, 4, 2150), (0, 5, 95), (0, 6, 1740),
        (1, 2, 1740), (1, 3, 1370), (1, 4, 370), (1, 5, 2450), (1, 6, 1190),
        (2, 3, 940), (2, 4, 1450), (2, 5, 710), (2, 6, 1030),
        (3, 4, 1010), (3, 5, 1540), (3, 6, 200),
        (4, 5, 2070), (4, 6, 830),
        (5, 6, 1650)
    ]
    for u, v, w in city_edges:
        g4.add_edge(u, v, w)

    result4 = kruskal(g4)
    print_mst(g4, result4, "Optical Fiber Network MST")
    print("\nConnections:")
    for e in result4.edges:
        print(f"  {cities[e.u]} -- {cities[e.v]} ({e.weight} miles)")

    # Example 5: Maze generation using MST
    print("\n--- Example 5: Maze Generation (MST on Grid) ---")
    rows, cols = 5, 5
    g5 = Graph(rows * cols)

    # Add edges between adjacent cells
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            # Right neighbor
            if c + 1 < cols:
                n_idx = r * cols + (c + 1)
                import random
                g5.add_edge(idx, n_idx, random.random())
            # Down neighbor
            if r + 1 < rows:
                n_idx = (r + 1) * cols + c
                g5.add_edge(idx, n_idx, random.random())

    result5 = kruskal(g5)
    print(f"Maze MST: {len(result5.edges)} edges")

    # Print maze
    # Walls: initially all present, remove walls for MST edges
    horizontal = [[True] * (cols - 1) for _ in range(rows)]
    vertical = [[True] * cols for _ in range(rows - 1)]

    for e in result5.edges:
        u, v = e.u, e.v
        ru, cu = divmod(u, cols)
        rv, cv = divmod(v, cols)

        if ru == rv:  # Horizontal connection
            c = min(cu, cv)
            horizontal[ru][c] = False
        else:  # Vertical connection
            r = min(ru, rv)
            vertical[r][cu] = False

    print("Maze (■=wall, □=path):")
    for r in range(rows):
        # Top walls
        top = "■"
        for c in range(cols - 1):
            top += "■" if horizontal[r][c] else " "
            top += "■"
        print(top)
        # Cell row with side walls
        mid = "■"
        for c in range(cols):
            mid += "□"
            if c < cols - 1:
                mid += " " if not vertical[r][c] else "■" if r < rows - 1 else "■"
            else:
                mid += "■"
        print(mid)
    # Bottom wall
    bottom = "■" + "■■" * (cols - 1) + "■"
    print(bottom)

    # Example 6: Interactive
    print("\n--- Interactive Mode ---")
    print("Create your own graph (or press Enter to skip):")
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
                        print(f"  Invalid vertex (0-{n-1})")

            print("\nSelect algorithm:")
            print("  1. Kruskal")
            print("  2. Prim")
            choice = input("Choice (1-2): ").strip()

            if choice == "2":
                start = int(input(f"Start vertex (0-{n-1}): "))
                result = prim(g, start)
            else:
                result = kruskal(g)

            print_mst(g, result, "MST")
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()