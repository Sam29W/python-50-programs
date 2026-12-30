"""
A* (A-Star) Pathfinding Algorithm

Finds the shortest path between two nodes using a heuristic to guide the search.
Combines Dijkstra's algorithm with a heuristic function (like Euclidean distance).
"""

import heapq
import math
from typing import Dict, List, Tuple, Optional, Set, Callable
from dataclasses import dataclass, field
from enum import Enum


class HeuristicType(Enum):
    MANHATTAN = "manhattan"
    EUCLIDEAN = "euclidean"
    CHEBYSHEV = "chebyshev"
    OCTILE = "octile"


@dataclass
class Node:
    """A node in the grid/graph."""
    x: int
    y: int
    walkable: bool = True

    def __hash__(self):
        return hash((self.x, self.y))

    def __eq__(self, other):
        if isinstance(other, Node):
            return self.x == other.x and self.y == other.y
        return False


@dataclass
class GridGraph:
    """2D grid-based graph for pathfinding."""
    width: int
    height: int
    nodes: Dict[Tuple[int, int], Node] = field(default_factory=dict)
    obstacles: Set[Tuple[int, int]] = field(default_factory=set)
    allow_diagonal: bool = True

    def __post_init__(self):
        for y in range(self.height):
            for x in range(self.width):
                walkable = (x, y) not in self.obstacles
                self.nodes[(x, y)] = Node(x, y, walkable)

    def add_obstacle(self, x: int, y: int) -> None:
        """Add an obstacle at position (x, y)."""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.obstacles.add((x, y))
            self.nodes[(x, y)].walkable = False

    def remove_obstacle(self, x: int, y: int) -> None:
        """Remove an obstacle at position (x, y)."""
        if (x, y) in self.obstacles:
            self.obstacles.remove((x, y))
            self.nodes[(x, y)].walkable = True

    def get_neighbors(self, node: Node) -> List[Node]:
        """Get walkable neighbors of a node."""
        neighbors = []
        directions = [
            (-1, 0), (1, 0), (0, -1), (0, 1),  # Cardinal
        ]
        if self.allow_diagonal:
            directions += [(-1, -1), (-1, 1), (1, -1), (1, 1)]  # Diagonal

        for dx, dy in directions:
            nx, ny = node.x + dx, node.y + dy
            if 0 <= nx < self.width and 0 <= ny < self.height:
                neighbor = self.nodes[(nx, ny)]
                if neighbor.walkable:
                    # For diagonal movement, check if we're cutting corners
                    if self.allow_diagonal and dx != 0 and dy != 0:
                        # Check adjacent cardinal cells
                        if (node.x + dx, node.y) in self.obstacles and (node.x, node.y + dy) in self.obstacles:
                            continue  # Can't cut corners
                    neighbors.append(neighbor)
        return neighbors

    def get_cost(self, from_node: Node, to_node: Node) -> float:
        """Get movement cost between adjacent nodes."""
        dx = abs(to_node.x - from_node.x)
        dy = abs(to_node.y - from_node.y)
        if dx == 1 and dy == 1:
            return 1.414  # sqrt(2) for diagonal
        return 1.0


def manhattan_distance(a: Node, b: Node) -> float:
    """Manhattan distance heuristic (L1 norm)."""
    return abs(a.x - b.x) + abs(a.y - b.y)


def euclidean_distance(a: Node, b: Node) -> float:
    """Euclidean distance heuristic (L2 norm)."""
    return math.hypot(a.x - b.x, a.y - b.y)


def chebyshev_distance(a: Node, b: Node) -> float:
    """Chebyshev distance heuristic (L-infinity norm)."""
    return max(abs(a.x - b.x), abs(a.y - b.y))


def octile_distance(a: Node, b: Node) -> float:
    """Octile distance heuristic (for grids with diagonal movement)."""
    dx = abs(a.x - b.x)
    dy = abs(a.y - b.y)
    return (dx + dy) + (1.414 - 2) * min(dx, dy)


HEURISTICS = {
    HeuristicType.MANHATTAN: manhattan_distance,
    HeuristicType.EUCLIDEAN: euclidean_distance,
    HeuristicType.CHEBYSHEV: chebyshev_distance,
    HeuristicType.OCTILE: octile_distance,
}


@dataclass
class AStarResult:
    """Result of A* search."""
    path: List[Node]
    cost: float
    nodes_explored: int
    success: bool


def a_star(
    graph: GridGraph,
    start: Node,
    goal: Node,
    heuristic: Callable[[Node, Node], float] = euclidean_distance
) -> AStarResult:
    """
    A* pathfinding algorithm.

    Time Complexity: O(b^d) where b is branching factor, d is depth
    Space Complexity: O(b^d)

    With a consistent heuristic, A* is optimal and complete.

    Args:
        graph: GridGraph to search
        start: Starting node
        goal: Target node
        heuristic: Heuristic function (must be admissible)

    Returns:
        AStarResult with path, cost, and statistics
    """
    # Open set: priority queue of (f_score, g_score, node)
    open_set: List[Tuple[float, float, Node]] = []
    heapq.heappush(open_set, (0.0, 0.0, start))

    # For tracking where we came from
    came_from: Dict[Node, Node] = {}

    # g_score: actual cost from start to node
    g_score: Dict[Node, float] = {start: 0.0}

    # f_score: g_score + heuristic estimate to goal
    f_score: Dict[Node, float] = {start: heuristic(start, goal)}

    # Open set for O(1) lookup
    open_set_nodes: Set[Node] = {start}

    # Closed set (visited)
    closed_set: Set[Node] = set()

    nodes_explored = 0

    while open_set:
        _, current_g, current = heapq.heappop(open_set)
        open_set_nodes.discard(current)
        nodes_explored += 1

        # Check if we reached the goal
        if current == goal:
            # Reconstruct path
            path = []
            node = goal
            while node in came_from:
                path.append(node)
                node = came_from[node]
            path.append(start)
            path.reverse()
            return AStarResult(path, current_g, nodes_explored, True)

        closed_set.add(current)

        # Explore neighbors
        for neighbor in graph.get_neighbors(current):
            if neighbor in closed_set:
                continue

            # Calculate tentative g_score
            tentative_g = current_g + graph.get_cost(current, neighbor)

            # If this path is better than any previous one
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + heuristic(neighbor, goal)

                if neighbor not in open_set_nodes:
                    heapq.heappush(open_set, (f_score[neighbor], tentative_g, neighbor))
                    open_set_nodes.add(neighbor)

    # No path found
    return AStarResult([], float('inf'), nodes_explored, False)


def print_grid(graph: GridGraph, path: List[Node] = None, start: Node = None, goal: Node = None) -> None:
    """Print grid with path visualization."""
    path_set = set(path) if path else set()

    print("Grid:")
    for y in range(graph.height):
        row = ""
        for x in range(graph.width):
            node = graph.nodes[(x, y)]
            if node == start:
                row += "S "
            elif node == goal:
                row += "G "
            elif node in path_set:
                row += "* "
            elif not node.walkable:
                row += "# "
            else:
                row += ". "
        print(row)
    print()


def main() -> None:
    print("=" * 60)
    print("A* (A-STAR) PATHFINDING ALGORITHM")
    print("=" * 60)

    # Example 1: Simple grid with obstacles
    print("\n--- Example 1: Grid with Obstacles ---")
    graph1 = GridGraph(10, 10, allow_diagonal=True)

    # Add some obstacles (walls)
    obstacles = [
        (3, 0), (3, 1), (3, 2), (3, 3), (3, 4),
        (6, 5), (6, 6), (6, 7), (6, 8), (6, 9),
        (1, 5), (2, 5), (4, 5), (5, 5),
    ]
    for x, y in obstacles:
        graph1.add_obstacle(x, y)

    start1 = graph1.nodes[(0, 0)]
    goal1 = graph1.nodes[(9, 9)]

    print("Start: (0, 0), Goal: (9, 9)")
    print_grid(graph1, start=start1, goal=goal1)

    # Test different heuristics
    for heuristic_type in HeuristicType:
        result = a_star(graph1, start1, goal1, HEURISTICS[heuristic_type])
        if result.success:
            print(f"{heuristic_type.value:12} | Path length: {len(result.path):2d} | Cost: {result.cost:.2f} | Nodes explored: {result.nodes_explored}")
        else:
            print(f"{heuristic_type.value:12} | No path found")

    # Show path with best heuristic
    best_result = a_star(graph1, start1, goal1, euclidean_distance)
    if best_result.success:
        print("\nPath found (using Euclidean heuristic):")
        print_grid(graph1, best_result.path, start1, goal1)

    # Example 2: Maze-like environment
    print("\n--- Example 2: Maze Environment ---")
    graph2 = GridGraph(15, 10, allow_diagonal=True)

    # Create a maze with walls
    maze_walls = [
        # Vertical walls
        (5, y) for y in range(10) if y != 3
    ] + [
        (10, y) for y in range(10) if y != 7
    ] + [
        # Horizontal walls
        (x, 4) for x in range(6) if x != 5
    ] + [
        (x, 8) for x in range(11, 15) if x != 10
    ]

    for x, y in maze_walls:
        graph2.add_obstacle(x, y)

    start2 = graph2.nodes[(0, 0)]
    goal2 = graph2.nodes[(14, 9)]

    print("Start: (0, 0), Goal: (14, 9)")
    result2 = a_star(graph2, start2, goal2, octile_distance)

    if result2.success:
        print(f"Path found! Length: {len(result2.path)}, Cost: {result2.cost:.2f}, Nodes explored: {result2.nodes_explored}")
        print_grid(graph2, result2.path, start2, goal2)
    else:
        print("No path found!")

    # Example 3: Comparison with Dijkstra (no heuristic)
    print("\n--- Example 3: A* vs Dijkstra (Zero Heuristic) ---")
    graph3 = GridGraph(12, 12, allow_diagonal=True)

    # Open space with some obstacles
    for x in range(4, 8):
        graph3.add_obstacle(x, 6)
    for y in range(3, 9):
        graph3.add_obstacle(8, y)

    start3 = graph3.nodes[(0, 0)]
    goal3 = graph3.nodes[(11, 11)]

    print("Start: (0, 0), Goal: (11, 11)")

    # A* with Euclidean heuristic
    astar_result = a_star(graph3, start3, goal3, euclidean_distance)

    # Dijkstra (heuristic = 0)
    dijkstra_result = a_star(graph3, start3, goal3, lambda a, b: 0)

    print(f"A* (Euclidean):     Path cost: {astar_result.cost:.2f}, Nodes explored: {astar_result.nodes_explored}")
    print(f"Dijkstra (h=0):     Path cost: {dijkstra_result.cost:.2f}, Nodes explored: {dijkstra_result.nodes_explored}")
    print(f"Efficiency gain:    {((dijkstra_result.nodes_explored - astar_result.nodes_explored) / dijkstra_result.nodes_explored * 100):.1f}% fewer nodes explored")

    # Example 4: No diagonal movement (Manhattan)
    print("\n--- Example 4: No Diagonal Movement (Manhattan) ---")
    graph4 = GridGraph(8, 8, allow_diagonal=False)

    # Add obstacles
    for x in range(2, 6):
        graph4.add_obstacle(x, 3)
    for y in range(4, 8):
        graph4.add_obstacle(4, y)

    start4 = graph4.nodes[(0, 0)]
    goal4 = graph4.nodes[(7, 7)]

    result4 = a_star(graph4, start4, goal4, manhattan_distance)
    if result4.success:
        print(f"Path found! Length: {len(result4.path)}, Cost: {result4.cost:.2f}")
        print_grid(graph4, result4.path, start4, goal4)

    # Interactive mode
    print("\n--- Interactive Mode ---")
    print("Create your own grid (or press Enter to skip):")
    try:
        w = input("Grid width (default 10): ").strip()
        h = input("Grid height (default 10): ").strip()
        if w and h:
            w, h = int(w), int(h)
            graph = GridGraph(w, h, allow_diagonal=True)

            print("Add obstacles as 'x y' (empty line to finish):")
            while True:
                line = input("Obstacle: ").strip()
                if not line:
                    break
                parts = line.split()
                if len(parts) == 2:
                    x, y = int(parts[0]), int(parts[1])
                    if 0 <= x < w and 0 <= y < h:
                        graph.add_obstacle(x, y)
                    else:
                        print(f"  Invalid coordinates (0-{w-1}, 0-{h-1})")

            sx = int(input(f"Start X (0-{w-1}): "))
            sy = int(input(f"Start Y (0-{h-1}): "))
            gx = int(input(f"Goal X (0-{w-1}): "))
            gy = int(input(f"Goal Y (0-{h-1}): "))

            start = graph.nodes[(sx, sy)]
            goal = graph.nodes[(gx, gy)]

            print("\nSelect heuristic:")
            for i, h_type in enumerate(HeuristicType):
                print(f"  {i+1}. {h_type.value}")
            choice = int(input("Choice (1-4): ")) - 1
            heuristic = HEURISTICS[list(HeuristicType)[choice]]

            result = a_star(graph, start, goal, heuristic)
            if result.success:
                print(f"\nPath found! Cost: {result.cost:.2f}, Nodes explored: {result.nodes_explored}")
                print_grid(graph, result.path, start, goal)
            else:
                print("\nNo path found!")
    except (ValueError, KeyboardInterrupt, EOFError, IndexError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()