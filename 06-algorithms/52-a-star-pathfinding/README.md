# Program 52: A* (A-Star) Pathfinding Algorithm

## Problem
Find the shortest path between two points on a grid/graph using an informed search with heuristics.

## Approach
A* combines uniform-cost search (Dijkstra) with a heuristic function:
- **f(n) = g(n) + h(n)** where:
  - g(n) = actual cost from start to node n
  - h(n) = estimated cost from n to goal (heuristic)
  - f(n) = estimated total cost of path through n

The algorithm uses a priority queue ordered by f-score, expanding the most promising nodes first.

## Heuristics (must be admissible - never overestimate)
- **Manhattan**: |x1-x2| + |y1-y2| (grid, 4-directional)
- **Euclidean**: √((x1-x2)² + (y1-y2)²) (grid, 8-directional)
- **Chebyshev**: max(|x1-x2|, |y1-y2|) (grid, 8-directional, king moves)
- **Octile**: For grids with diagonal movement (optimal for 8-directional)

## Complexity
- **Time**: O(b^d) where b = branching factor, d = depth
- **Space**: O(b^d)
- With consistent heuristic: optimal and complete

## How to Run
```bash
python 06-algorithms/52-a-star-pathfinding/main.py
```

## Sample Output
```
=== A* (A-STAR) PATHFINDING ALGORITHM ===

--- Example 1: Grid with Obstacles ---
Start: (0, 0), Goal: (9, 9)
Grid:
S . . # . . . . . .
. . . # . . . . . .
. . . # . . . . . .
. . . # . . . . . .
. . . # . . . . . .
. . . . . . # . . .
. . . . . . # . . .
. . . . . . # . . .
. . . . . . # . . .
. . . . . . # . . G

manhattan    | Path length: 18 | Cost: 18.00 | Nodes explored: 67
euclidean    | Path length: 18 | Cost: 17.41 | Nodes explored: 41
chebyshev    | Path length: 18 | Cost: 17.41 | Nodes explored: 41
octile       | Path length: 18 | Cost: 17.41 | Nodes explored: 39
```

## Try It Yourself
1. Create a maze with narrow corridors - observe how different heuristics perform
2. Implement bidirectional A* for even faster search
3. Add weighted terrain (mud, water, roads with different costs)
4. Implement Jump Point Search (JPS) optimization for uniform grids