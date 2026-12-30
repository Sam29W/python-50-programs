"""
Disjoint Set Union (Union-Find) - Connected Components

Union-Find data structure for maintaining disjoint sets with
union by rank and path compression for near-constant time operations.
"""

from typing import List, Dict, Set, Optional, Tuple
from dataclasses import dataclass, field
from collections import defaultdict


@dataclass
class UnionFind:
    """
    Union-Find (Disjoint Set Union) with path compression and union by rank.

    Operations:
    - find(x): Find root of x
    - union(x, y): Merge sets containing x and y
    - connected(x, y): Check if x and y are in same set
    """

    n: int
    parent: List[int] = field(default_factory=list)
    rank: List[int] = field(default_factory=list)
    size: List[int] = field(default_factory=list)

    def __post_init__(self):
        self.parent = list(range(self.n))
        self.rank = [0] * self.n
        self.size = [1] * self.n

    def find(self, x: int) -> int:
        """Find with path compression."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """Union by rank. Returns True if merged."""
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False

        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
            self.size[ry] += self.size[rx]
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
            self.size[rx] += self.size[ry]
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
            self.size[rx] += self.size[ry]

        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def component_size(self, x: int) -> int:
        return self.size[self.find(x)]

    def components(self) -> Dict[int, List[int]]:
        """Return all components as {root: [elements]}."""
        comps = defaultdict(list)
        for i in range(self.n):
            comps[self.find(i)].append(i)
        return dict(comps)

    def num_components(self) -> int:
        return len(set(self.find(i) for i in range(self.n)))

    def reset(self) -> None:
        """Reset to initial state."""
        for i in range(self.n):
            self.parent[i] = i
            self.rank[i] = 0
            self.size[i] = 1


class UnionFindWithHistory:
    """Union-Find with rollback/undo capability."""

    def __init__(self, n: int):
        self.n = n
        self.parent = list(range(n))
        self.rank = [0] * n
        self.size = [1] * n
        self.history: List[Tuple[int, int, int, int, int, int]] = []
        self.cc = n  # connected components count

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> bool:
        x, y = self.find(x), self.find(y)
        if x == y:
            self.history.append((-1, -1, -1, -1, -1, -1))
            return False

        if self.rank[x] < self.rank[y]:
            x, y = y, x

        # Save state for rollback
        self.history.append((y, self.parent[y], self.rank[x], self.size[x], self.cc, x))

        self.parent[y] = x
        self.size[x] += self.size[y]
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1
        self.cc -= 1
        return True

    def snapshot(self) -> int:
        """Return current history size (snapshot)."""
        return len(self.history)

    def rollback(self, snapshot: int) -> None:
        """Rollback to snapshot."""
        while len(self.history) > snapshot:
            y, old_parent, old_rank, old_size, old_cc, x = self.history.pop()
            if y == -1:
                continue
            self.parent[y] = old_parent
            self.rank[x] = old_rank
            self.size[x] = old_size
            self.cc = old_cc

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


class WeightedUnionFind:
    """Union-Find with weights (potential differences)."""

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.weight = [0] * n  # weight[x] = value[x] - value[parent[x]]

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            px = self.parent[x]
            self.parent[x] = self.find(px)
            self.weight[x] += self.weight[px]
        return self.parent[x]

    def union(self, x: int, y: int, w: int) -> bool:
        """
        Merge sets with weight constraint: value[y] - value[x] = w
        """
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False

        # weight[x] + value[rx] = value[x]
        # weight[y] + value[ry] = value[y]
        # value[y] - value[x] = w
        # value[ry] - value[rx] = w + weight[x] - weight[y]

        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
            x, y = y, x
            w = -w

        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1

        self.parent[ry] = rx
        self.weight[ry] = w + self.weight[x] - self.weight[y]
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def diff(self, x: int, y: int) -> int:
        """Return value[y] - value[x] (must be connected)."""
        return self.weight[y] - self.weight[x]


class UnionFind2D:
    """Union-Find for 2D grid (percolation, islands, etc.)."""

    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols
        self.uf = UnionFind(rows * cols)
        self.active = [False] * (rows * cols)

    def _idx(self, r: int, c: int) -> int:
        return r * self.cols + c

    def activate(self, r: int, c: int) -> None:
        idx = self._idx(r, c)
        if self.active[idx]:
            return
        self.active[idx] = True

        # Union with active neighbors
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                nidx = self._idx(nr, nc)
                if self.active[nidx]:
                    self.uf.union(idx, nidx)

    def connected(self, r1: int, c1: int, r2: int, c2: int) -> bool:
        return self.uf.connected(self._idx(r1, c1), self._idx(r2, c2))

    def component_size(self, r: int, c: int) -> int:
        return self.uf.component_size(self._idx(r, c))

    def is_active(self, r: int, c: int) -> bool:
        return self.active[self._idx(r, c)]

    def components(self) -> Dict[int, List[Tuple[int, int]]]:
        comps = defaultdict(list)
        for r in range(self.rows):
            for c in range(self.cols):
                if self.active[self._idx(r, c)]:
                    root = self.uf.find(self._idx(r, c))
                    comps[root].append((r, c))
        return dict(comps)


def kruskal_mst(n: int, edges: List[Tuple[int, int, float]]) -> List[Tuple[int, int, float]]:
    """Kruskal's MST using Union-Find."""
    uf = UnionFind(n)
    edges_sorted = sorted(edges, key=lambda e: e[2])
    mst = []

    for u, v, w in edges_sorted:
        if uf.union(u, v):
            mst.append((u, v, w))
            if len(mst) == n - 1:
                break
    return mst


def find_cycle(n: int, edges: List[Tuple[int, int]]) -> Optional[List[int]]:
    """Find cycle in undirected graph using Union-Find."""
    uf = UnionFind(n)
    for u, v in edges:
        if not uf.union(u, v):
            # Found cycle - u and v already connected
            return [u, v]
    return None


def percolation_probability(n: int, trials: int = 100) -> float:
    """Estimate percolation threshold for n x n grid."""
    import random
    random.seed(42)
    count = 0

    for _ in range(trials):
        uf2d = UnionFind2D(n, n)
        cells = [(r, c) for r in range(n) for c in range(n)]
        random.shuffle(cells)

        for r, c in cells:
            uf2d.activate(r, c)
            # Check if top connects to bottom
            if any(uf2d.connected(0, c1, n-1, c2)
                   for c1 in range(n) for c2 in range(n)
                   if uf2d.is_active(0, c1) and uf2d.is_active(n-1, c2)):
                count += 1
                break

    return count / trials


def main() -> None:
    print("=" * 60)
    print("DISJOINT SET UNION (UNION-FIND)")
    print("=" * 60)

    # Example 1: Basic operations
    print("\n--- Example 1: Basic Union-Find ---")
    uf = UnionFind(10)

    # Union some elements
    unions = [(0, 1), (2, 3), (1, 2), (4, 5), (6, 7), (7, 8), (8, 9)]
    for u, v in unions:
        uf.union(u, v)
        print(f"  union({u}, {v}) -> components: {uf.num_components()}")

    print(f"Components: {uf.components()}")
    print(f"Connected(0, 3): {uf.connected(0, 3)}")
    print(f"Connected(0, 4): {uf.connected(0, 4)}")
    print(f"Component size of 0: {uf.component_size(0)}")

    # Example 2: Kruskal's MST
    print("\n--- Example 2: Kruskal's MST ---")
    edges = [
        (0, 1, 4), (0, 2, 3), (1, 2, 1), (1, 3, 2),
        (2, 3, 4), (3, 4, 2), (3, 5, 3), (4, 5, 5)
    ]
    mst = kruskal_mst(6, edges)
    print(f"Edges: {edges}")
    print(f"MST: {mst}")
    print(f"Total weight: {sum(w for _, _, w in mst)}")

    # Example 3: Cycle detection
    print("\n--- Example 3: Cycle Detection ---")
    graph_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 1)]
    cycle = find_cycle(5, graph_edges)
    print(f"Edges: {graph_edges}")
    print(f"Cycle edge: {cycle}")

    # Example 4: Weighted Union-Find
    print("\n--- Example 4: Weighted Union-Find ---")
    # Relationships: x = y + w
    wuf = WeightedUnionFind(5)
    # a = b + 10
    # b = c + 5
    # a = c + ?
    wuf.union(0, 1, 10)  # a = b + 10
    wuf.union(1, 2, 5)   # b = c + 5
    print(f"a - c = {wuf.diff(2, 0)}")  # Should be 15
    print(f"c - a = {wuf.diff(0, 2)}")  # Should be -15

    # Contradiction detection
    wuf2 = WeightedUnionFind(3)
    wuf2.union(0, 1, 5)
    wuf2.union(1, 2, 5)
    wuf2.union(0, 2, 11)  # Contradiction: should be 10
    print(f"0-2 diff: {wuf2.diff(0, 2)} (expected 10, got 11 if consistent)")

    # Example 5: Union-Find with rollback
    print("\n--- Example 5: Union-Find with Rollback ---")
    ufh = UnionFindWithHistory(6)

    snap1 = ufh.snapshot()
    ufh.union(0, 1)
    ufh.union(1, 2)
    print(f"After unions: components = {ufh.cc}")
    print(f"0-2 connected: {ufh.connected(0, 2)}")

    ufh.rollback(snap1)
    print(f"After rollback: components = {ufh.cc}")
    print(f"0-2 connected: {ufh.connected(0, 2)}")

    # Example 6: 2D Union-Find (Percolation/Islands)
    print("\n--- Example 6: 2D Union-Find (Islands) ---")
    grid = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 1],
        [0, 0, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1]
    ]

    uf2d = UnionFind2D(5, 5)
    for r in range(5):
        for c in range(5):
            if grid[r][c] == 1:
                uf2d.activate(r, c)

    print("Grid:")
    for row in grid:
        print(f"  {row}")

    comps = uf2d.components()
    print(f"Number of islands: {len(comps)}")
    for i, (root, cells) in enumerate(comps.items()):
        print(f"  Island {i+1}: {cells}")

    # Example 7: Dynamic connectivity (online)
    print("\n--- Example 7: Dynamic Connectivity ---")
    # Process edges one by one, answer connectivity queries
    uf_dyn = UnionFind(8)
    queries = [
        ("union", 0, 1),
        ("union", 2, 3),
        ("query", 0, 2),
        ("union", 1, 2),
        ("query", 0, 2),
        ("union", 4, 5),
        ("query", 0, 4),
    ]

    for q in queries:
        if q[0] == "union":
            uf_dyn.union(q[1], q[2])
            print(f"  union({q[1]}, {q[2]})")
        else:
            res = uf_dyn.connected(q[1], q[2])
            print(f"  connected({q[1]}, {q[2]}) = {res}")

    # Example 8: Interactive
    print("\n--- Interactive Mode ---")
    print("Build your own Union-Find (or press Enter to skip):")
    try:
        n = input("Number of elements: ").strip()
        if n:
            n = int(n)
            uf = UnionFind(n)

            while True:
                print("\nCommands:")
                print("  u x y - union")
                print("  c x y - connected")
                print("  s x - component size")
                print("  p - print components")
                print("  x - exit")
                cmd = input("> ").strip().split()

                if not cmd: continue
                if cmd[0] == 'u':
                    x, y = int(cmd[1]), int(cmd[2])
                    print(f"  Merged: {uf.union(x, y)}, components: {uf.num_components()}")
                elif cmd[0] == 'c':
                    x, y = int(cmd[1]), int(cmd[2])
                    print(f"  Connected: {uf.connected(x, y)}")
                elif cmd[0] == 's':
                    x = int(cmd[1])
                    print(f"  Size: {uf.component_size(x)}")
                elif cmd[0] == 'p':
                    comps = uf.components()
                    for root, members in comps.items():
                        print(f"    {root}: {members}")
                elif cmd[0] == 'x':
                    break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()