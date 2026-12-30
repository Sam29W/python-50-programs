"""
Maximum Flow - Ford-Fulkerson with Edmonds-Karp (BFS)

Find the maximum flow from source to sink in a flow network.
Uses Edmonds-Karp (BFS for augmenting paths) for O(VE²) guarantee.
"""

from typing import List, Dict, Tuple, Optional
from collections import deque
from dataclasses import dataclass, field
import sys


@dataclass
class Edge:
    """Directed edge with capacity and flow."""
    to: int
    capacity: int
    flow: int = 0
    rev: int = -1  # Index of reverse edge in adjacency list

    @property
    def residual(self) -> int:
        return self.capacity - self.flow


class FlowNetwork:
    """Flow network using adjacency list with reverse edges."""

    def __init__(self, n: int):
        self.n = n
        self.adj: List[List[Edge]] = [[] for _ in range(n)]

    def add_edge(self, u: int, v: int, capacity: int) -> None:
        """Add directed edge u->v with given capacity."""
        # Forward edge
        forward = Edge(to=v, capacity=capacity, rev=len(self.adj[v]))
        # Backward edge (reverse)
        backward = Edge(to=u, capacity=0, rev=len(self.adj[u]))

        self.adj[u].append(forward)
        self.adj[v].append(backward)

    def add_undirected_edge(self, u: int, v: int, capacity: int) -> None:
        """Add undirected edge (bidirectional with same capacity)."""
        # Two directed edges, each with own reverse
        forward1 = Edge(to=v, capacity=capacity, rev=len(self.adj[v]))
        backward1 = Edge(to=u, capacity=capacity, rev=len(self.adj[u]))

        forward2 = Edge(to=u, capacity=capacity, rev=len(self.adj[v]) + 1)
        backward2 = Edge(to=v, capacity=capacity, rev=len(self.adj[u]) + 1)

        self.adj[u].append(forward1)
        self.adj[v].append(backward1)
        self.adj[v].append(forward2)
        self.adj[u].append(backward2)


def bfs_augmenting_path(
    network: FlowNetwork,
    source: int,
    sink: int,
    parent: List[Tuple[int, int]]
) -> int:
    """
    BFS to find augmenting path in residual graph.

    Returns bottleneck capacity of path, or 0 if no path exists.
    parent[v] = (u, edge_index) means we reached v from u via edge edge_index
    """
    n = network.n
    visited = [False] * n
    parent[:] = [(-1, -1)] * n

    queue = deque([source])
    visited[source] = True

    while queue:
        u = queue.popleft()

        for edge_idx, edge in enumerate(network.adj[u]):
            v = edge.to
            if not visited[v] and edge.residual > 0:
                visited[v] = True
                parent[v] = (u, edge_idx)
                queue.append(v)

                if v == sink:
                    # Found path, calculate bottleneck
                    bottleneck = float('inf')
                    v = sink
                    while v != source:
                        u, edge_idx = parent[v]
                        edge = network.adj[u][edge_idx]
                        bottleneck = min(bottleneck, edge.residual)
                        v = u
                    return bottleneck

    return 0


def edmonds_karp(network: FlowNetwork, source: int, sink: int) -> int:
    """
    Edmonds-Karp algorithm (Ford-Fulkerson with BFS).

    Time Complexity: O(V * E²)
    Space Complexity: O(V + E)

    Args:
        network: Flow network
        source: Source vertex
        sink: Sink vertex

    Returns:
        Maximum flow value
    """
    max_flow = 0
    parent = [(-1, -1)] * network.n

    while True:
        bottleneck = bfs_augmenting_path(network, source, sink, parent)
        if bottleneck == 0:
            break

        # Augment flow along path
        v = sink
        while v != source:
            u, edge_idx = parent[v]
            edge = network.adj[u][edge_idx]
            rev_edge = network.adj[edge.to][edge.rev]

            edge.flow += bottleneck
            rev_edge.flow -= bottleneck
            v = u

        max_flow += bottleneck

    return max_flow


def get_min_cut(network: FlowNetwork, source: int) -> Tuple[List[int], List[int]]:
    """
    Find minimum s-t cut after max flow computation.
    Returns (reachable_from_source, not_reachable).
    """
    n = network.n
    visited = [False] * n
    queue = deque([source])
    visited[source] = True

    while queue:
        u = queue.popleft()
        for edge in network.adj[u]:
            if edge.residual > 0 and not visited[edge.to]:
                visited[edge.to] = True
                queue.append(edge.to)

    reachable = [i for i in range(n) if visited[i]]
    not_reachable = [i for i in range(n) if not visited[i]]
    return reachable, not_reachable


def print_flow_network(network: FlowNetwork, source: int, sink: int) -> None:
    """Print flow network with flows."""
    print(f"Flow Network ({network.n} vertices, source={source}, sink={sink}):")
    for u in range(network.n):
        for edge in network.adj[u]:
            # Only print original edges (not reverse edges with 0 capacity)
            if edge.capacity > 0:
                print(f"  {u} -> {edge.to}: flow={edge.flow}/{edge.capacity}")


def max_flow_with_paths(network: FlowNetwork, source: int, sink: int) -> Tuple[int, List[List[int]]]:
    """
    Compute max flow and return all augmenting paths found.
    """
    max_flow = 0
    parent = [(-1, -1)] * network.n
    paths = []

    while True:
        bottleneck = bfs_augmenting_path(network, source, sink, parent)
        if bottleneck == 0:
            break

        # Reconstruct path
        path = []
        v = sink
        while v != source:
            u, _ = parent[v]
            path.append(v)
            v = u
        path.append(source)
        path.reverse()
        paths.append(path)

        # Augment flow
        v = sink
        while v != source:
            u, edge_idx = parent[v]
            edge = network.adj[u][edge_idx]
            rev_edge = network.adj[edge.to][edge.rev]
            edge.flow += bottleneck
            rev_edge.flow -= bottleneck
            v = u

        max_flow += bottleneck

    return max_flow, paths


def main() -> None:
    print("=" * 60)
    print("MAXIMUM FLOW - FORD-FULKERSON (EDMONDS-KARP)")
    print("=" * 60)

    # Example 1: Classic example from CLRS
    print("\n--- Example 1: Classic Network ---")
    # Network:
    # s(0) -> 1(16) -> 3(12) -> t(5)
    # s(0) -> 2(13) -> 4(14) -> t(5)
    # 1 -> 2(10), 1 -> 4(10)
    # 2 -> 3(4), 3 -> 4(9)

    n1 = 6
    source1, sink1 = 0, 5
    net1 = FlowNetwork(n1)

    edges1 = [
        (0, 1, 16), (0, 2, 13),
        (1, 2, 10), (1, 3, 12),
        (2, 1, 4), (2, 4, 14),
        (3, 2, 9), (3, 5, 20),
        (4, 3, 7), (4, 5, 4),
    ]
    for u, v, c in edges1:
        net1.add_edge(u, v, c)

    print_flow_network(net1, source1, sink1)

    max_flow1, paths1 = max_flow_with_paths(net1, source1, sink1)

    print(f"\nMax Flow: {max_flow1}")
    print(f"Augmenting paths found: {len(paths1)}")
    for i, path in enumerate(paths1):
        print(f"  Path {i+1}: {' -> '.join(map(str, path))}")

    print("\nFinal flows:")
    print_flow_network(net1, source1, sink1)

    # Min cut
    reachable, not_reachable = get_min_cut(net1, source1)
    print(f"\nMin Cut: S={reachable}, T={not_reachable}")
    cut_capacity = sum(
        edge.capacity for u in reachable
        for edge in net1.adj[u]
        if edge.capacity > 0 and edge.to in not_reachable
    )
    print(f"Min Cut Capacity: {cut_capacity} (should equal max flow)")

    # Example 2: Bipartite matching as max flow
    print("\n--- Example 2: Bipartite Matching (Jobs-Workers) ---")
    # 4 workers, 4 jobs
    # Workers: 0,1,2,3 | Jobs: 4,5,6,7 | Source: 8 | Sink: 9
    n2 = 10
    source2, sink2 = 8, 9
    net2 = FlowNetwork(n2)

    # Source to workers
    for w in range(4):
        net2.add_edge(source2, w, 1)

    # Jobs to sink
    for j in range(4, 8):
        net2.add_edge(j, sink2, 1)

    # Worker-Job edges (qualifications)
    qualifications = [
        (0, 4), (0, 5),  # Worker 0 -> Jobs 0,1
        (1, 4), (1, 6),  # Worker 1 -> Jobs 0,2
        (2, 5), (2, 7),  # Worker 2 -> Jobs 1,3
        (3, 6), (3, 7),  # Worker 3 -> Jobs 2,3
    ]
    for w, j in qualifications:
        net2.add_edge(w, j, 1)

    worker_names = ["Alice", "Bob", "Carol", "Dave"]
    job_names = ["Job_A", "Job_B", "Job_C", "Job_D"]

    max_flow2, paths2 = max_flow_with_paths(net2, source2, sink2)

    print(f"Max Matching: {max_flow2}")
    print("Assignments:")
    for path in paths2:
        # Path: source -> worker -> job -> sink
        if len(path) == 4:
            w = path[1]
            j = path[2] - 4
            print(f"  {worker_names[w]} -> {job_names[j]}")

    # Example 3: Image segmentation (min cut)
    print("\n--- Example 3: Image Segmentation (Min Cut) ---")
    # Simplified 2D grid segmentation
    # Each pixel connected to neighbors, source=s foreground, sink=background

    rows, cols = 3, 3
    n3 = rows * cols + 2
    source3, sink3 = n3 - 2, n3 - 1
    net3 = FlowNetwork(n3)

    # Pixel capacities (simplified: uniform)
    # Connect adjacent pixels
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c

            # Right neighbor
            if c + 1 < cols:
                n_idx = r * cols + (c + 1)
                net3.add_edge(idx, n_idx, 10)
                net3.add_edge(n_idx, idx, 10)

            # Down neighbor
            if r + 1 < rows:
                n_idx = (r + 1) * cols + c
                net3.add_edge(idx, n_idx, 10)
                net3.add_edge(n_idx, idx, 10)

    # Source/sink connections (foreground/background seeds)
    # Top row -> source (foreground)
    for c in range(cols):
        net3.add_edge(source3, c, 100)
    # Bottom row -> sink (background)
    for c in range(cols):
        idx = (rows - 1) * cols + c
        net3.add_edge(idx, sink3, 100)

    max_flow3 = edmonds_karp(net3, source3, sink3)
    reachable, not_reachable = get_min_cut(net3, source3)

    print(f"Max Flow: {max_flow3}")
    print("Segmentation (1=foreground, 0=background):")
    for r in range(rows):
        row = ""
        for c in range(cols):
            idx = r * cols + c
            row += "1 " if idx in reachable else "0 "
        print(f"  {row}")

    # Example 4: Multiple sources/sinks (super source/sink)
    print("\n--- Example 4: Multiple Sources and Sinks ---")
    # 3 sources, 3 sinks, intermediate nodes
    n4 = 10
    super_source, super_sink = 8, 9
    net4 = FlowNetwork(n4)

    # Super source to sources
    sources = [0, 1, 2]
    source_caps = [10, 15, 20]
    for s, cap in zip(sources, source_caps):
        net4.add_edge(super_source, s, cap)

    # Intermediate edges
    net4.add_edge(0, 3, 12)
    net4.add_edge(0, 4, 8)
    net4.add_edge(1, 3, 10)
    net4.add_edge(1, 5, 15)
    net4.add_edge(2, 4, 10)
    net4.add_edge(2, 5, 10)

    # Intermediate to sinks
    sinks = [6, 7]
    net4.add_edge(3, 6, 15)
    net4.add_edge(3, 7, 10)
    net4.add_edge(4, 6, 10)
    net4.add_edge(4, 7, 15)
    net4.add_edge(5, 6, 5)
    net4.add_edge(5, 7, 20)

    # Sinks to super sink
    sink_caps = [20, 25]
    for t, cap in zip(sinks, sink_caps):
        net4.add_edge(t, super_sink, cap)

    max_flow4 = edmonds_karp(net4, super_source, super_sink)
    print(f"Max Flow with super source/sink: {max_flow4}")

    # Example 5: Interactive
    print("\n--- Interactive Mode ---")
    print("Create your own flow network (or press Enter to skip):")
    try:
        n = input("Number of vertices: ").strip()
        if n:
            n = int(n)
            net = FlowNetwork(n)

            print("Enter edges as 'u v capacity' (empty line to finish):")
            while True:
                line = input("Edge: ").strip()
                if not line:
                    break
                parts = line.split()
                if len(parts) == 3:
                    u, v, c = int(parts[0]), int(parts[1]), int(parts[2])
                    if 0 <= u < n and 0 <= v < n:
                        net.add_edge(u, v, c)
                    else:
                        print(f"  Invalid vertex (0-{n-1})")

            source = int(input(f"Source (0-{n-1}): "))
            sink = int(input(f"Sink (0-{n-1}): "))

            if 0 <= source < n and 0 <= sink < n and source != sink:
                max_flow, paths = max_flow_with_paths(net, source, sink)
                print(f"\nMax Flow: {max_flow}")
                print("Augmenting paths:")
                for i, path in enumerate(paths):
                    print(f"  {i+1}: {' -> '.join(map(str, path))}")
                print("\nFinal flows:")
                print_flow_network(net, source, sink)

                reachable, not_reachable = get_min_cut(net, source)
                print(f"\nMin Cut: S={reachable}, T={not_reachable}")
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()