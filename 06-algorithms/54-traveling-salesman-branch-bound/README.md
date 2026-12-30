# Program 54: Traveling Salesman Problem - Branch and Bound

## Problem
Find the shortest possible route that visits each city exactly once and returns to the starting city.

## Approach
**Branch and Bound** with lower bound heuristics:
1. Use priority queue ordered by lower bound
2. Lower bound = current path cost + minimum edges to complete tour
3. Prune branches where lower bound ≥ best known solution
4. Use nearest neighbor + 2-opt for initial upper bound

**Heuristics used:**
- Nearest Neighbor (fast construction)
- 2-opt local search (improvement)
- MST-based lower bound (for pruning)

## Complexity
- **Time**: O(n!) worst case, but heavily pruned in practice
- **Space**: O(n!) worst case for priority queue
- Practical for n ≤ 15-20 with good bounds

## How to Run
```bash
python 06-algorithms/54-traveling-salesman-branch-bound/main.py
```

## Sample Output
```
=== TRAVELING SALESMAN PROBLEM - BRANCH AND BOUND ===

--- Example 1: Small Instance (n=6) ---
Distance Matrix:
  A: [0, 10, 15, 20, 25, 30]
  B: [10, 0, 35, 25, 30, 20]
  ...

Nearest Neighbor: 95.00
After 2-opt: 85.00

Branch & Bound (Exact): 85.00
Cost: 85.00
Nodes explored: 127
Path: A -> B -> F -> E -> D -> C -> A
```

## Try It Yourself
1. Implement Held-Karp lower bound (tighter, uses 1-tree)
2. Add parallel branch exploration
3. Implement Concorde-style cutting planes
4. Try Christofides algorithm (1.5-approximation for metric TSP)