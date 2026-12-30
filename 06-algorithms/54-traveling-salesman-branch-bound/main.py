"""
Traveling Salesman Problem - Branch and Bound Solution

Find the shortest possible route that visits each city exactly once and returns
to the origin city. Uses branch and bound with lower bound heuristics.
"""

import math
import heapq
from typing import List, Tuple, Optional, Set
from dataclasses import dataclass, field
import sys


@dataclass
class TSPInstance:
    """TSP problem instance with distance matrix."""
    n: int
    distances: List[List[float]]
    city_names: List[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.city_names:
            self.city_names = [f"City_{i}" for i in range(self.n)]


@dataclass
class TSPSolution:
    """TSP solution with path and cost."""
    path: List[int]
    cost: float
    nodes_explored: int


def calculate_lower_bound(
    instance: TSPInstance,
    visited: List[bool],
    current: int,
    current_cost: float,
    level: int
) -> float:
    """
    Calculate lower bound for branch and bound.

    Uses minimum spanning tree (MST) heuristic + minimum edges to/from current path.
    """
    n = instance.n

    # If all cities visited, return cost to return to start
    if level == n - 1:
        return current_cost + instance.distances[current][0]

    # Find minimum edge weight for each unvisited city (including current)
    unvisited = [i for i in range(n) if not visited[i]]
    unvisited.append(current)  # Include current city

    if len(unvisited) <= 1:
        return current_cost

    # Minimum outgoing edge from current path end
    min_out = min(instance.distances[current][j] for j in unvisited if j != current)

    # Minimum incoming edge to start (city 0)
    min_in = min(instance.distances[j][0] for j in unvisited if j != 0)

    # MST lower bound on unvisited cities (simplified: sum of min 2 edges per city)
    mst_bound = 0
    for city in unvisited:
        # Find two minimum edges from this city to other unvisited cities
        edges = []
        for other in unvisited:
            if other != city:
                edges.append(instance.distances[city][other])
        edges.sort()
        if len(edges) >= 2:
            mst_bound += edges[0] + edges[1]
        elif len(edges) == 1:
            mst_bound += edges[0]

    # Each edge counted twice in MST, divide by 2
    mst_bound = mst_bound / 2

    return current_cost + min_out + min_in + mst_bound


def tsp_branch_and_bound(instance: TSPInstance) -> TSPSolution:
    """
    Solve TSP using Branch and Bound.

    Time Complexity: O(n!) worst case, but much faster with good bounds
    Space Complexity: O(n!) worst case for queue
    """
    n = instance.n
    best_cost = float('inf')
    best_path = None
    nodes_explored = 0

    # Priority queue: (lower_bound, current_cost, current_city, visited_bitmask, path)
    # Using bitmask for efficient visited tracking
    start_mask = 1 << 0  # City 0 visited
    pq = [(0.0, 0.0, 0, start_mask, [0])]

    while pq:
        lb, cost, current, mask, path = heapq.heappop(pq)
        nodes_explored += 1

        # Prune if lower bound >= best found
        if lb >= best_cost:
            continue

        # If all cities visited, complete the tour
        if len(path) == n:
            # Return to start
            final_cost = cost + instance.distances[current][0]
            if final_cost < best_cost:
                best_cost = final_cost
                best_path = path + [0]
            continue

        # Branch: try each unvisited city
        for next_city in range(n):
            if mask & (1 << next_city):
                continue  # Already visited

            new_cost = cost + instance.distances[current][next_city]
            new_mask = mask | (1 << next_city)
            new_path = path + [next_city]

            # Calculate lower bound for this branch
            visited_list = [(new_mask >> i) & 1 == 1 for i in range(n)]
            new_lb = calculate_lower_bound(instance, visited_list, next_city, new_cost, len(new_path) - 1)

            if new_lb < best_cost:
                heapq.heappush(pq, (new_lb, new_cost, next_city, new_mask, new_path))

    if best_path is None:
        # Fallback: return any valid path (shouldn't happen for complete graphs)
        best_path = list(range(n)) + [0]
        best_cost = sum(instance.distances[best_path[i]][best_path[i+1]] for i in range(n))

    return TSPSolution(best_path, best_cost, nodes_explored)


def tsp_nearest_neighbor(instance: TSPInstance) -> TSPSolution:
    """Quick heuristic: Nearest Neighbor (for initial upper bound)."""
    n = instance.n
    visited = [False] * n
    path = [0]
    visited[0] = True
    cost = 0.0
    current = 0

    for _ in range(n - 1):
        # Find nearest unvisited city
        min_dist = float('inf')
        next_city = -1
        for j in range(n):
            if not visited[j] and instance.distances[current][j] < min_dist:
                min_dist = instance.distances[current][j]
                next_city = j

        if next_city == -1:
            break

        path.append(next_city)
        cost += min_dist
        visited[next_city] = True
        current = next_city

    # Return to start
    cost += instance.distances[current][0]
    path.append(0)

    return TSPSolution(path, cost, 0)


def tsp_2opt(instance: TSPInstance, initial_path: List[int]) -> Tuple[List[int], float]:
    """2-opt local search improvement."""
    path = initial_path[:-1]  # Remove duplicate start at end
    n = len(path)
    best_path = path[:]
    best_cost = sum(instance.distances[best_path[i]][best_path[(i+1)%n]] for i in range(n))

    improved = True
    while improved:
        improved = False
        for i in range(n):
            for j in range(i + 2, n + (i > 0)):  # Avoid adjacent edges
                j_mod = j % n
                # Check if swapping edges (i,i+1) and (j,j+1) improves
                a, b = path[i], path[(i+1)%n]
                c, d = path[j_mod], path[(j_mod+1)%n]

                old_cost = instance.distances[a][b] + instance.distances[c][d]
                new_cost = instance.distances[a][c] + instance.distances[b][d]

                if new_cost < old_cost:
                    # Reverse segment between i+1 and j
                    if j_mod > i:
                        path[i+1:j_mod+1] = reversed(path[i+1:j_mod+1])
                    else:
                        # Wrap around case
                        segment = path[i+1:] + path[:j_mod+1]
                        segment.reverse()
                        path[i+1:] = segment[:n-i-1]
                        path[:j_mod+1] = segment[n-i-1:]

                    improved = True
                    current_cost = sum(instance.distances[path[i]][path[(i+1)%n]] for i in range(n))
                    if current_cost < best_cost:
                        best_cost = current_cost
                        best_path = path[:]
        if improved:
            path = best_path[:]

    return best_path + [best_path[0]], best_cost


def generate_euclidean_instance(n: int, seed: int = 42) -> TSPInstance:
    """Generate random Euclidean TSP instance."""
    import random
    random.seed(seed)

    cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n)]

    distances = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                dx = cities[i][0] - cities[j][0]
                dy = cities[i][1] - cities[j][1]
                distances[i][j] = math.hypot(dx, dy)

    return TSPInstance(n, distances, [f"C{i}" for i in range(n)])


def print_solution(instance: TSPInstance, solution: TSPSolution) -> None:
    """Print TSP solution nicely."""
    print(f"Cost: {solution.cost:.2f}")
    print(f"Nodes explored: {solution.nodes_explored}")
    print("Path:", " -> ".join(instance.city_names[i] for i in solution.path))
    print()


def main() -> None:
    print("=" * 60)
    print("TRAVELING SALESMAN PROBLEM - BRANCH AND BOUND")
    print("=" * 60)

    # Example 1: Small instance (exact solution)
    print("\n--- Example 1: Small Instance (n=6) ---")
    # Fixed distances for reproducibility
    dist1 = [
        [0, 10, 15, 20, 25, 30],
        [10, 0, 35, 25, 30, 20],
        [15, 35, 0, 30, 20, 25],
        [20, 25, 30, 0, 15, 10],
        [25, 30, 20, 15, 0, 35],
        [30, 20, 25, 10, 35, 0],
    ]
    instance1 = TSPInstance(6, dist1, ["A", "B", "C", "D", "E", "F"])

    print("Distance Matrix:")
    for i, row in enumerate(dist1):
        print(f"  {instance1.city_names[i]}: {row}")

    # Nearest neighbor for initial bound
    nn_solution = tsp_nearest_neighbor(instance1)
    print(f"\nNearest Neighbor: {nn_solution.cost:.2f}")
    print(f"Path: {' -> '.join(instance1.city_names[i] for i in nn_solution.path)}")

    # 2-opt improvement
    opt_path, opt_cost = tsp_2opt(instance1, nn_solution.path)
    print(f"After 2-opt: {opt_cost:.2f}")
    print(f"Path: {' -> '.join(instance1.city_names[i] for i in opt_path)}")

    # Branch and bound exact solution
    exact_solution = tsp_branch_and_bound(instance1)
    print(f"\nBranch & Bound (Exact): {exact_solution.cost:.2f}")
    print_solution(instance1, exact_solution)

    # Example 2: Euclidean instance (n=10)
    print("\n--- Example 2: Euclidean Instance (n=10) ---")
    instance2 = generate_euclidean_instance(10, seed=123)

    nn2 = tsp_nearest_neighbor(instance2)
    print(f"Nearest Neighbor: {nn2.cost:.2f}")

    opt_path2, opt_cost2 = tsp_2opt(instance2, nn2.path)
    print(f"After 2-opt: {opt_cost2:.2f}")

    exact2 = tsp_branch_and_bound(instance2)
    print(f"Branch & Bound: {exact2.cost:.2f}")
    print_solution(instance2, exact2)

    # Example 3: Larger instance (n=15) - use heuristic
    print("\n--- Example 3: Larger Instance (n=15) - Heuristic Only ---")
    instance3 = generate_euclidean_instance(15, seed=456)

    nn3 = tsp_nearest_neighbor(instance3)
    print(f"Nearest Neighbor: {nn3.cost:.2f}")

    opt_path3, opt_cost3 = tsp_2opt(instance3, nn3.path)
    print(f"After 2-opt: {opt_cost3:.2f}")
    print(f"Improvement: {((nn3.cost - opt_cost3) / nn3.cost * 100):.1f}%")

    # Example 4: Comparison of algorithms
    print("\n--- Example 4: Algorithm Comparison (n=12) ---")
    instance4 = generate_euclidean_instance(12, seed=789)

    print("Running multiple algorithms...")

    # Nearest Neighbor
    nn4 = tsp_nearest_neighbor(instance4)

    # 2-opt from NN
    opt_path4, opt_cost4 = tsp_2opt(instance4, nn4.path)

    # Random restarts with 2-opt
    best_random_cost = opt_cost4
    best_random_path = opt_path4
    import random
    for _ in range(10):
        random_path = list(range(1, instance4.n))
        random.shuffle(random_path)
        random_path = [0] + random_path
        r_path, r_cost = tsp_2opt(instance4, random_path)
        if r_cost < best_random_cost:
            best_random_cost = r_cost
            best_random_path = r_path

    print(f"Nearest Neighbor:  {nn4.cost:.2f}")
    print(f"NN + 2-opt:        {opt_cost4:.2f}")
    print(f"Best Random+2-opt: {best_random_cost:.2f}")

    # Branch and bound (if feasible)
    print("Running Branch & Bound...")
    exact4 = tsp_branch_and_bound(instance4)
    print(f"Branch & Bound:    {exact4.cost:.2f} (nodes: {exact4.nodes_explored})")

    # Example 5: Interactive
    print("\n--- Example 5: Interactive Mode ---")
    print("Create your own TSP instance (or press Enter to skip):")
    try:
        n = input("Number of cities (max 10 for exact): ").strip()
        if n:
            n = int(n)
            if n > 12:
                print("Warning: n > 12 may be very slow for exact algorithm!")

            print("Enter distance matrix (row by row, space-separated):")
            distances = []
            for i in range(n):
                while True:
                    row = input(f"Row {i}: ").strip()
                    if row:
                        vals = list(map(float, row.split()))
                        if len(vals) == n:
                            distances.append(vals)
                            break
                        print(f"  Need exactly {n} values")

            names = []
            for i in range(n):
                name = input(f"City {i} name (default C{i}): ").strip()
                names.append(name or f"C{i}")

            instance = TSPInstance(n, distances, names)

            print("\nSelect algorithm:")
            print("  1. Nearest Neighbor + 2-opt (fast)")
            print("  2. Branch & Bound (exact, slow for n>12)")
            choice = input("Choice (1-2): ").strip()

            if choice == "2":
                solution = tsp_branch_and_bound(instance)
                print_solution(instance, solution)
            else:
                nn = tsp_nearest_neighbor(instance)
                opt_path, opt_cost = tsp_2opt(instance, nn.path)
                print(f"Cost: {opt_cost:.2f}")
                print("Path:", " -> ".join(instance.city_names[i] for i in opt_path))
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()