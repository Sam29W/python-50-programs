"""
Topological Sort - Kahn's Algorithm (BFS) and DFS

Order vertices of a directed acyclic graph (DAG) such that for every
directed edge u->v, vertex u comes before v in the ordering.
"""

from typing import List, Dict, Set, Optional, Tuple
from collections import deque, defaultdict
from dataclasses import dataclass, field
import sys


@dataclass
class DAG:
    """Directed Acyclic Graph."""
    vertices: int
    adj: Dict[int, List[int]] = field(default_factory=dict)
    indegree: List[int] = field(default_factory=list)

    def __post_init__(self):
        self.adj = {i: [] for i in range(self.vertices)}
        self.indegree = [0] * self.vertices

    def add_edge(self, u: int, v: int) -> None:
        """Add directed edge u -> v."""
        if 0 <= u < self.vertices and 0 <= v < self.vertices:
            self.adj[u].append(v)
            self.indegree[v] += 1

    def has_cycle(self) -> bool:
        """Check if graph has a cycle using Kahn's algorithm."""
        indegree = self.indegree[:]
        queue = deque([i for i in range(self.vertices) if indegree[i] == 0])
        count = 0

        while queue:
            u = queue.popleft()
            count += 1
            for v in self.adj[u]:
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)

        return count != self.vertices


def kahn_topological_sort(dag: DAG) -> Optional[List[int]]:
    """
    Kahn's algorithm (BFS-based) for topological sorting.

    Time Complexity: O(V + E)
    Space Complexity: O(V)

    Returns:
        Topological ordering, or None if cycle detected
    """
    indegree = dag.indegree[:]
    queue = deque([i for i in range(dag.vertices) if indegree[i] == 0])
    result = []

    while queue:
        u = queue.popleft()
        result.append(u)

        for v in dag.adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    if len(result) != dag.vertices:
        return None  # Cycle detected

    return result


def dfs_topological_sort(dag: DAG) -> Optional[List[int]]:
    """
    DFS-based topological sort.

    Time Complexity: O(V + E)
    Space Complexity: O(V) for recursion stack
    """
    visited = [0] * dag.vertices  # 0=unvisited, 1=visiting, 2=visited
    result = []
    has_cycle = [False]

    def dfs(u: int) -> None:
        if has_cycle[0]:
            return
        visited[u] = 1  # Visiting
        for v in dag.adj[u]:
            if visited[v] == 0:
                dfs(v)
            elif visited[v] == 1:
                has_cycle[0] = True
                return
        visited[u] = 2  # Visited
        result.append(u)

    for i in range(dag.vertices):
        if visited[i] == 0:
            dfs(i)
            if has_cycle[0]:
                return None

    result.reverse()
    return result


def all_topological_sorts(dag: DAG) -> List[List[int]]:
    """
    Generate all possible topological orderings (for small DAGs).
    Uses backtracking.
    """
    indegree = dag.indegree[:]
    result = []
    path = []

    def backtrack():
        if len(path) == dag.vertices:
            result.append(path[:])
            return

        # Find all vertices with indegree 0 not in path
        for v in range(dag.vertices):
            if indegree[v] == 0 and v not in path:
                # Choose v
                path.append(v)
                for neighbor in dag.adj[v]:
                    indegree[neighbor] -= 1

                backtrack()

                # Backtrack
                for neighbor in dag.adj[v]:
                    indegree[neighbor] += 1
                path.pop()

    backtrack()
    return result


def longest_path_in_dag(dag: DAG, source: int) -> Tuple[List[float], List[Optional[int]]]:
    """
    Find longest paths from source in DAG (can handle negative weights).
    Uses topological order for DP.
    """
    topo = kahn_topological_sort(dag)
    if topo is None:
        return [], []

    dist = [float('-inf')] * dag.vertices
    pred = [None] * dag.vertices
    dist[source] = 0

    for u in topo:
        if dist[u] != float('-inf'):
            for v in dag.adj[u]:
                # Assume weight 1 for each edge (or could be weighted)
                if dist[u] + 1 > dist[v]:
                    dist[v] = dist[u] + 1
                    pred[v] = u

    return dist, pred


def print_dag(dag: DAG) -> None:
    """Print DAG adjacency list."""
    print(f"DAG with {dag.vertices} vertices:")
    for u in range(dag.vertices):
        if dag.adj[u]:
            print(f"  {u} -> {dag.adj[u]}")


def main() -> None:
    print("=" * 60)
    print("TOPOLOGICAL SORT - KAHN'S AND DFS ALGORITHMS")
    print("=" * 60)

    # Example 1: Course prerequisites
    print("\n--- Example 1: Course Prerequisites ---")
    courses = {
        0: "CS101", 1: "CS102", 2: "CS201", 3: "CS202",
        4: "CS301", 5: "CS302", 6: "CS401", 7: "CS402"
    }

    dag1 = DAG(8)
    # CS101 -> CS102 -> CS201 -> CS301 -> CS401
    # CS101 -> CS202 -> CS302 -> CS402
    edges1 = [
        (0, 1), (1, 2), (2, 4), (4, 6),
        (0, 3), (3, 5), (5, 7)
    ]
    for u, v in edges1:
        dag1.add_edge(u, v)

    print("Course dependencies:")
    for u, v in edges1:
        print(f"  {courses[u]} -> {courses[v]}")

    kahn_result = kahn_topological_sort(dag1)
    dfs_result = dfs_topological_sort(dag1)

    print(f"\nKahn's (BFS): {[courses[i] for i in kahn_result] if kahn_result else 'Cycle detected'}")
    print(f"DFS:          {[courses[i] for i in dfs_result] if dfs_result else 'Cycle detected'}")

    # All possible orderings
    all_orders = all_topological_sorts(dag1)
    print(f"\nAll valid orderings ({len(all_orders)}):")
    for i, order in enumerate(all_orders[:5]):  # Show first 5
        print(f"  {i+1}. {[courses[c] for c in order]}")
    if len(all_orders) > 5:
        print(f"  ... and {len(all_orders) - 5} more")

    # Example 2: Build system dependencies
    print("\n--- Example 2: Build System Dependencies ---")
    files = {
        0: "main.c", 1: "utils.h", 2: "utils.c",
        3: "parser.h", 4: "parser.c", 5: "lexer.h",
        6: "lexer.c", 7: "ast.h", 8: "ast.c"
    }

    dag2 = DAG(9)
    edges2 = [
        (1, 2),  # utils.h -> utils.c
        (3, 4),  # parser.h -> parser.c
        (5, 6),  # lexer.h -> lexer.c
        (7, 8),  # ast.h -> ast.c
        (2, 4),  # utils.c -> parser.c
        (6, 4),  # lexer.c -> parser.c
        (4, 8),  # parser.c -> ast.c
        (0, 2),  # main.c -> utils.c
        (0, 4),  # main.c -> parser.c
        (0, 8),  # main.c -> ast.c
    ]
    for u, v in edges2:
        dag2.add_edge(u, v)

    print("Build dependencies:")
    for u, v in edges2:
        print(f"  {files[u]} -> {files[v]}")

    order = kahn_topological_sort(dag2)
    if order:
        print("\nBuild order:")
        for i, f in enumerate(order):
            print(f"  {i+1}. {files[f]}")
    else:
        print("Cycle detected in build dependencies!")

    # Example 3: Task scheduling with durations
    print("\n--- Example 3: Task Scheduling (Critical Path) ---")
    tasks = {
        0: "Design", 1: "Frontend", 2: "Backend", 3: "Database",
        4: "API", 5: "Testing", 6: "Deploy"
    }
    durations = [5, 10, 8, 6, 7, 4, 2]  # days

    dag3 = DAG(7)
    edges3 = [
        (0, 1), (0, 2), (0, 3),  # Design -> Frontend, Backend, Database
        (2, 4), (3, 4),          # Backend, Database -> API
        (1, 5), (4, 5),          # Frontend, API -> Testing
        (5, 6)                   # Testing -> Deploy
    ]
    for u, v in edges3:
        dag3.add_edge(u, v)

    print("Task dependencies:")
    for u, v in edges3:
        print(f"  {tasks[u]} ({durations[u]}d) -> {tasks[v]} ({durations[v]}d)")

    # Longest path = critical path
    topo = kahn_topological_sort(dag3)
    if topo:
        # DP for earliest start times
        earliest = [0] * 7
        for u in topo:
            for v in dag3.adj[u]:
                earliest[v] = max(earliest[v], earliest[u] + durations[u])

        print("\nEarliest start times:")
        for i in range(7):
            print(f"  {tasks[i]}: day {earliest[i]} (duration {durations[i]}d, finishes day {earliest[i] + durations[i]})")

        project_duration = max(earliest[i] + durations[i] for i in range(7))
        print(f"\nProject duration: {project_duration} days")

        # Critical path (tasks with zero slack)
        latest = [project_duration] * 7
        for u in reversed(topo):
            for v in dag3.adj[u]:
                latest[u] = min(latest[u], latest[v] - durations[u])

        print("\nCritical path (zero slack):")
        for i in range(7):
            slack = latest[i] - earliest[i]
            if slack == 0:
                print(f"  {tasks[i]} (slack: {slack})")

    # Example 4: Cycle detection
    print("\n--- Example 4: Cycle Detection ---")
    dag4 = DAG(4)
    dag4.add_edge(0, 1)
    dag4.add_edge(1, 2)
    dag4.add_edge(2, 3)
    dag4.add_edge(3, 1)  # Cycle: 1 -> 2 -> 3 -> 1

    print("Graph with cycle:")
    print_dag(dag4)

    print(f"Has cycle (Kahn): {dag4.has_cycle()}")
    print(f"Topological sort: {kahn_topological_sort(dag4)}")
    print(f"DFS sort: {dfs_topological_sort(dag4)}")

    # Example 5: Package dependency resolution
    print("\n--- Example 5: Package Manager ---")
    packages = {
        0: "numpy", 1: "pandas", 2: "scipy", 3: "matplotlib",
        4: "scikit-learn", 5: "jupyter", 6: "requests", 7: "flask"
    }

    dag5 = DAG(8)
    # numpy -> pandas, scipy, scikit-learn
    # pandas -> scikit-learn
    # matplotlib -> jupyter
    # requests -> flask
    edges5 = [
        (0, 1), (0, 2), (0, 4),
        (1, 4),
        (3, 5),
        (6, 7)
    ]
    for u, v in edges5:
        dag5.add_edge(u, v)

    print("Package dependencies:")
    for u, v in edges5:
        print(f"  {packages[u]} -> {packages[v]}")

    install_order = kahn_topological_sort(dag5)
    if install_order:
        print("\nInstallation order:")
        for i, p in enumerate(install_order):
            print(f"  {i+1}. pip install {packages[p]}")

    # Example 6: Interactive
    print("\n--- Interactive Mode ---")
    print("Create your own DAG (or press Enter to skip):")
    try:
        n = input("Number of vertices: ").strip()
        if n:
            n = int(n)
            dag = DAG(n)

            print("Enter edges as 'u v' (empty line to finish):")
            while True:
                line = input("Edge: ").strip()
                if not line:
                    break
                parts = line.split()
                if len(parts) == 2:
                    u, v = int(parts[0]), int(parts[1])
                    if 0 <= u < n and 0 <= v < n:
                        dag.add_edge(u, v)
                    else:
                        print(f"  Invalid vertex (0-{n-1})")

            print("\nSelect algorithm:")
            print("  1. Kahn's (BFS)")
            print("  2. DFS")
            print("  3. All orderings (small graphs only)")
            choice = input("Choice (1-3): ").strip()

            if choice == "1":
                result = kahn_topological_sort(dag)
                if result:
                    print(f"Topological order: {result}")
                else:
                    print("Cycle detected!")
            elif choice == "2":
                result = dfs_topological_sort(dag)
                if result:
                    print(f"Topological order: {result}")
                else:
                    print("Cycle detected!")
            elif choice == "3":
                if n > 8:
                    print("Too many vertices for all orderings (max 8)")
                else:
                    orders = all_topological_sorts(dag)
                    print(f"Found {len(orders)} valid orderings:")
                    for i, order in enumerate(orders[:10]):
                        print(f"  {i+1}. {order}")
                    if len(orders) > 10:
                        print(f"  ... and {len(orders) - 10} more")
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()