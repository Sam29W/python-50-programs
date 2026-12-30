"""
Graph Representations - Adjacency Matrix and Adjacency List

Fundamental graph data structures with algorithms for traversal,
shortest paths, connectivity, and more.
"""

from typing import List, Dict, Set, Tuple, Optional, Iterator
from collections import deque
from dataclasses import dataclass, field
import heapq


@dataclass
class GraphMatrix:
    """Graph using adjacency matrix (dense graphs)."""
    n: int
    directed: bool = False
    weighted: bool = False
    matrix: List[List[float]] = field(default_factory=list)
    weights: List[List[float]] = field(default_factory=list)

    def __post_init__(self):
        self.matrix = [[0] * self.n for _ in range(self.n)]
        if self.weighted:
            self.weights = [[float('inf')] * self.n for _ in range(self.n)]
            for i in range(self.n):
                self.weights[i][i] = 0

    def add_edge(self, u: int, v: int, weight: float = 1.0) -> None:
        if not (0 <= u < self.n and 0 <= v < self.n):
            raise ValueError("Invalid vertex")
        self.matrix[u][v] = 1
        if self.weighted:
            self.weights[u][v] = weight
        if not self.directed:
            self.matrix[v][u] = 1
            if self.weighted:
                self.weights[v][u] = weight

    def remove_edge(self, u: int, v: int) -> None:
        self.matrix[u][v] = 0
        if self.weighted:
            self.weights[u][v] = float('inf')
        if not self.directed:
            self.matrix[v][u] = 0
            if self.weighted:
                self.weights[v][u] = float('inf')

    def has_edge(self, u: int, v: int) -> bool:
        return self.matrix[u][v] == 1

    def get_weight(self, u: int, v: int) -> float:
        return self.weights[u][v] if self.weighted else (1.0 if self.matrix[u][v] else float('inf'))

    def neighbors(self, u: int) -> List[int]:
        return [v for v in range(self.n) if self.matrix[u][v]]

    def degree(self, u: int) -> int:
        return sum(self.matrix[u])

    def print_matrix(self) -> None:
        print("Adjacency Matrix:")
        print("  ", " ".join(str(i) for i in range(self.n)))
        for i in range(self.n):
            row = " ".join(str(self.matrix[i][j]) for j in range(self.n))
            print(f"{i}: {row}")


@dataclass
class GraphList:
    """Graph using adjacency list (sparse graphs)."""
    n: int
    directed: bool = False
    weighted: bool = False
    adj: Dict[int, List[Tuple[int, float]]] = field(default_factory=dict)

    def __post_init__(self):
        self.adj = {i: [] for i in range(self.n)}

    def add_edge(self, u: int, v: int, weight: float = 1.0) -> None:
        if not (0 <= u < self.n and 0 <= v < self.n):
            raise ValueError("Invalid vertex")
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))

    def remove_edge(self, u: int, v: int) -> None:
        self.adj[u] = [(to, w) for to, w in self.adj[u] if to != v]
        if not self.directed:
            self.adj[v] = [(to, w) for to, w in self.adj[v] if to != u]

    def has_edge(self, u: int, v: int) -> bool:
        return any(to == v for to, _ in self.adj[u])

    def get_weight(self, u: int, v: int) -> float:
        for to, w in self.adj[u]:
            if to == v:
                return w
        return float('inf')

    def neighbors(self, u: int) -> List[int]:
        return [to for to, _ in self.adj[u]]

    def degree(self, u: int) -> int:
        return len(self.adj[u])

    def edges(self) -> List[Tuple[int, int, float]]:
        result = []
        seen = set()
        for u in range(self.n):
            for v, w in self.adj[u]:
                if (u, v) not in seen and (v, u) not in seen:
                    result.append((u, v, w))
                    seen.add((u, v))
        return result

    def print_list(self) -> None:
        print("Adjacency List:")
        for u in range(self.n):
            neighbors = ", ".join(f"{v}({w})" for v, w in self.adj[u])
            print(f"  {u}: [{neighbors}]")


def bfs(graph: GraphList, start: int) -> List[int]:
    """Breadth-First Search - returns visit order."""
    visited = [False] * graph.n
    order = []
    queue = deque([start])
    visited[start] = True

    while queue:
        u = queue.popleft()
        order.append(u)
        for v, _ in graph.adj[u]:
            if not visited[v]:
                visited[v] = True
                queue.append(v)
    return order


def dfs(graph: GraphList, start: int) -> List[int]:
    """Depth-First Search (recursive) - returns visit order."""
    visited = [False] * graph.n
    order = []

    def _dfs(u: int):
        visited[u] = True
        order.append(u)
        for v, _ in graph.adj[u]:
            if not visited[v]:
                _dfs(v)

    _dfs(start)
    return order


def dfs_iterative(graph: GraphList, start: int) -> List[int]:
    """DFS iterative using stack."""
    visited = [False] * graph.n
    order = []
    stack = [start]

    while stack:
        u = stack.pop()
        if visited[u]:
            continue
        visited[u] = True
        order.append(u)
        # Push in reverse for consistent order
        for v, _ in reversed(graph.adj[u]):
            if not visited[v]:
                stack.append(v)
    return order


def connected_components(graph: GraphList) -> List[List[int]]:
    """Find all connected components."""
    visited = [False] * graph.n
    components = []

    for i in range(graph.n):
        if not visited[i]:
            comp = []
            stack = [i]
            visited[i] = True
            while stack:
                u = stack.pop()
                comp.append(u)
                for v, _ in graph.adj[u]:
                    if not visited[v]:
                        visited[v] = True
                        stack.append(v)
            components.append(comp)
    return components


def is_bipartite(graph: GraphList) -> Tuple[bool, List[int]]:
    """Check if graph is bipartite (2-colorable)."""
    color = [-1] * graph.n

    for start in range(graph.n):
        if color[start] == -1:
            color[start] = 0
            queue = deque([start])

            while queue:
                u = queue.popleft()
                for v, _ in graph.adj[u]:
                    if color[v] == -1:
                        color[v] = 1 - color[u]
                        queue.append(v)
                    elif color[v] == color[u]:
                        return False, []
    return True, color


def topological_sort(graph: GraphList) -> Optional[List[int]]:
    """Topological sort using Kahn's algorithm (for DAGs)."""
    indegree = [0] * graph.n
    for u in range(graph.n):
        for v, _ in graph.adj[u]:
            indegree[v] += 1

    queue = deque([i for i in range(graph.n) if indegree[i] == 0])
    result = []

    while queue:
        u = queue.popleft()
        result.append(u)
        for v, _ in graph.adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    return result if len(result) == graph.n else None


def dijkstra(graph: GraphList, source: int) -> Tuple[List[float], List[Optional[int]]]:
    """Dijkstra's shortest path algorithm."""
    dist = [float('inf')] * graph.n
    pred = [None] * graph.n
    dist[source] = 0

    pq = [(0, source)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph.adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                pred[v] = u
                heapq.heappush(pq, (nd, v))

    return dist, pred


def bellman_ford(graph: GraphList, source: int) -> Tuple[List[float], List[Optional[int]], bool]:
    """Bellman-Ford algorithm (handles negative weights)."""
    dist = [float('inf')] * graph.n
    pred = [None] * graph.n
    dist[source] = 0

    edges = graph.edges()

    for _ in range(graph.n - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                pred[v] = u
                updated = True
        if not updated:
            break

    # Check negative cycle
    has_negative_cycle = False
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            has_negative_cycle = True
            break

    return dist, pred, has_negative_cycle


def floyd_warshall(graph: GraphMatrix) -> List[List[float]]:
    """Floyd-Warshall all-pairs shortest paths."""
    n = graph.n
    dist = [row[:] for row in graph.weights]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


def prim_mst(graph: GraphList) -> List[Tuple[int, int, float]]:
    """Prim's MST algorithm."""
    in_mst = [False] * graph.n
    key = [float('inf')] * graph.n
    parent = [-1] * graph.n
    key[0] = 0

    pq = [(0, 0)]

    while pq:
        _, u = heapq.heappop(pq)
        if in_mst[u]:
            continue
        in_mst[u] = True

        for v, w in graph.adj[u]:
            if not in_mst[v] and w < key[v]:
                key[v] = w
                parent[v] = u
                heapq.heappush(pq, (w, v))

    mst = []
    for v in range(1, graph.n):
        if parent[v] != -1:
            mst.append((parent[v], v, key[v]))
    return mst


def find_bridges(graph: GraphList) -> List[Tuple[int, int]]:
    """Find bridges (edges whose removal increases components)."""
    n = graph.n
    disc = [-1] * n
    low = [-1] * n
    parent = [-1] * n
    time = [0]
    bridges = []

    def dfs(u: int):
        disc[u] = low[u] = time[0]
        time[0] += 1

        for v, _ in graph.adj[u]:
            if disc[v] == -1:
                parent[v] = u
                dfs(v)
                low[u] = min(low[u], low[v])

                if low[v] > disc[u]:
                    bridges.append((u, v))
            elif v != parent[u]:
                low[u] = min(low[u], disc[v])

    for i in range(n):
        if disc[i] == -1:
            dfs(i)

    return bridges


def find_articulation_points(graph: GraphList) -> List[int]:
    """Find articulation points (vertices whose removal increases components)."""
    n = graph.n
    disc = [-1] * n
    low = [-1] * n
    parent = [-1] * n
    ap = [False] * n
    time = [0]

    def dfs(u: int):
        children = 0
        disc[u] = low[u] = time[0]
        time[0] += 1

        for v, _ in graph.adj[u]:
            if disc[v] == -1:
                children += 1
                parent[v] = u
                dfs(v)
                low[u] = min(low[u], low[v])

                if parent[u] == -1 and children > 1:
                    ap[u] = True
                if parent[u] != -1 and low[v] >= disc[u]:
                    ap[u] = True
            elif v != parent[u]:
                low[u] = min(low[u], disc[v])

    for i in range(n):
        if disc[i] == -1:
            dfs(i)

    return [i for i in range(n) if ap[i]]


def main() -> None:
    print("=" * 60)
    print("GRAPH REPRESENTATIONS AND ALGORITHMS")
    print("=" * 60)

    # Example 1: Adjacency Matrix
    print("\n--- Example 1: Adjacency Matrix ---")
    gm = GraphMatrix(5, directed=False, weighted=True)
    edges = [(0, 1, 2), (0, 3, 6), (1, 2, 3), (1, 3, 8), (1, 4, 5), (2, 4, 7), (3, 4, 9)]
    for u, v, w in edges:
        gm.add_edge(u, v, w)

    gm.print_matrix()
    print(f"Neighbors of 1: {gm.neighbors(1)}")
    print(f"Degree of 1: {gm.degree(1)}")
    print(f"Weight 1-3: {gm.get_weight(1, 3)}")

    # Example 2: Adjacency List
    print("\n--- Example 2: Adjacency List ---")
    gl = GraphList(5, directed=False, weighted=True)
    for u, v, w in edges:
        gl.add_edge(u, v, w)

    gl.print_list()
    print(f"Neighbors of 1: {gl.neighbors(1)}")
    print(f"Degree of 1: {gl.degree(1)}")
    print(f"Weight 1-3: {gl.get_weight(1, 3)}")
    print(f"All edges: {gl.edges()}")

    # Example 3: BFS/DFS
    print("\n--- Example 3: BFS/DFS ---")
    graph = GraphList(7, directed=False)
    for u, v in [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]:
        graph.add_edge(u, v)

    print(f"BFS from 0: {bfs(graph, 0)}")
    print(f"DFS from 0: {dfs(graph, 0)}")
    print(f"DFS iterative: {dfs_iterative(graph, 0)}")

    # Example 4: Connected components
    print("\n--- Example 4: Connected Components ---")
    graph2 = GraphList(8, directed=False)
    for u, v in [(0, 1), (1, 2), (3, 4), (4, 5), (5, 3), (6, 7)]:
        graph2.add_edge(u, v)
    # Node 7 is isolated

    comps = connected_components(graph2)
    print(f"Components: {comps}")

    # Example 5: Bipartite check
    print("\n--- Example 5: Bipartite Check ---")
    # Even cycle - bipartite
    graph3 = GraphList(4, directed=False)
    for u, v in [(0, 1), (1, 2), (2, 3), (3, 0)]:
        graph3.add_edge(u, v)
    bipartite, coloring = is_bipartite(graph3)
    print(f"Even cycle: bipartite={bipartite}, coloring={coloring}")

    # Odd cycle - not bipartite
    graph4 = GraphList(3, directed=False)
    for u, v in [(0, 1), (1, 2), (2, 0)]:
        graph4.add_edge(u, v)
    bipartite, coloring = is_bipartite(graph4)
    print(f"Odd cycle: bipartite={bipartite}, coloring={coloring}")

    # Example 6: Shortest paths
    print("\n--- Example 6: Dijkstra ---")
    graph5 = GraphList(5, directed=False, weighted=True)
    for u, v, w in edges:
        graph5.add_edge(u, v, w)

    dist, pred = dijkstra(graph5, 0)
    print(f"Distances from 0: {dist}")
    print(f"Predecessors: {pred}")

    # Bellman-Ford with negative edge
    graph6 = GraphList(4, directed=True, weighted=True)
    graph6.add_edge(0, 1, 5)
    graph6.add_edge(0, 2, 2)
    graph6.add_edge(1, 2, -3)
    graph6.add_edge(1, 3, 1)
    graph6.add_edge(2, 3, 2)

    dist, pred, neg = bellman_ford(graph6, 0)
    print(f"\nBellman-Ford with negative edge:")
    print(f"Distances: {dist}")
    print(f"Negative cycle: {neg}")

    # Example 7: All-pairs (Floyd-Warshall)
    print("\n--- Example 7: Floyd-Warshall ---")
    gm2 = GraphMatrix(4, directed=True, weighted=True)
    gm2.add_edge(0, 1, 3)
    gm2.add_edge(1, 2, 1)
    gm2.add_edge(2, 3, 2)
    gm2.add_edge(0, 3, 10)

    dist_matrix = floyd_warshall(gm2)
    print("All-pairs shortest paths:")
    for i in range(4):
        print(f"  {i}: {[d if d != float('inf') else 'INF' for d in dist_matrix[i]]}")

    # Example 8: MST
    print("\n--- Example 8: Prim's MST ---")
    graph7 = GraphList(5, directed=False, weighted=True)
    for u, v, w in edges:
        graph7.add_edge(u, v, w)

    mst = prim_mst(graph7)
    print(f"MST edges: {mst}")
    print(f"Total weight: {sum(w for _, _, w in mst)}")

    # Example 9: Bridges and articulation points
    print("\n--- Example 9: Bridges and Articulation Points ---")
    graph8 = GraphList(6, directed=False)
    for u, v in [(0, 1), (1, 2), (2, 0), (1, 3), (3, 4), (4, 5), (5, 3)]:
        graph8.add_edge(u, v)

    bridges = find_bridges(graph8)
    aps = find_articulation_points(graph8)
    print(f"Bridges: {bridges}")
    print(f"Articulation points: {aps}")

    # Example 10: Interactive
    print("\n--- Interactive Mode ---")
    print("Build your own graph (or press Enter to skip):")
    try:
        n = input("Number of vertices: ").strip()
        if n:
            n = int(n)
            g = GraphList(n, directed=False, weighted=True)

            print("Enter edges as 'u v weight' (empty to finish):")
            while True:
                line = input("Edge: ").strip()
                if not line:
                    break
                parts = line.split()
                if len(parts) >= 2:
                    u, v = int(parts[0]), int(parts[1])
                    w = float(parts[2]) if len(parts) > 2 else 1.0
                    if 0 <= u < n and 0 <= v < n:
                        g.add_edge(u, v, w)
                    else:
                        print(f"  Invalid vertex (0-{n-1})")

            while True:
                print("\nOperations:")
                print("  bfs s - BFS from s")
                print("  dfs s - DFS from s")
                print("  cc - connected components")
                print("  bp - bipartite check")
                print("  dj s - Dijkstra from s")
                print("  mst - Prim's MST")
                print("  br - bridges")
                print("  ap - articulation points")
                print("  p - print graph")
                print("  x - exit")
                cmd = input("> ").strip().split()

                if not cmd: continue
                if cmd[0] == 'bfs':
                    print(f"BFS: {bfs(g, int(cmd[1]))}")
                elif cmd[0] == 'dfs':
                    print(f"DFS: {dfs(g, int(cmd[1]))}")
                elif cmd[0] == 'cc':
                    print(f"Components: {connected_components(g)}")
                elif cmd[0] == 'bp':
                    bip, col = is_bipartite(g)
                    print(f"Bipartite: {bip}, Coloring: {col}")
                elif cmd[0] == 'dj':
                    dist, pred = dijkstra(g, int(cmd[1]))
                    print(f"Dist: {dist}")
                elif cmd[0] == 'mst':
                    mst = prim_mst(g)
                    print(f"MST: {mst}, Weight: {sum(w for _, _, w in mst)}")
                elif cmd[0] == 'br':
                    print(f"Bridges: {find_bridges(g)}")
                elif cmd[0] == 'ap':
                    print(f"Articulation points: {find_articulation_points(g)}")
                elif cmd[0] == 'p':
                    g.print_list()
                elif cmd[0] == 'x':
                    break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()