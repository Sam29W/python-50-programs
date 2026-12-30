# Program 56: Minimum Spanning Tree - Kruskal's Algorithm

## Problem
Find a subset of edges that connects all vertices with minimum total weight and no cycles.

## Approach
**Kruskal's Algorithm:**
1. Sort all edges by weight
2. Process edges in order, adding if they don't create a cycle
3. Use Union-Find (Disjoint Set Union) for O(α(V)) cycle detection
4. Stop when V-1 edges selected

**Prim's Algorithm (alternative):**
1. Start from arbitrary vertex
2. Repeatedly add minimum weight edge connecting tree to new vertex
3. Use min-heap for O(E log V)

## Complexity
- **Kruskal**: O(E log E) for sorting + O(E α(V)) for Union-Find
- **Prim**: O(E log V) with binary heap
- **Space**: O(V + E)

## Applications
- Network design (cables, roads)
- Clustering (single-linkage)
- Maze generation
- Approximation for TSP

## How to Run
```bash
python 06-algorithms/56-minimum-spanning-tree-kruskal/main.py
```

## Sample Output
```
=== MINIMUM SPANNING TREE - KRUSKAL'S ALGORITHM ===

--- Example 1: Simple Graph ---
Graph edges:
  0 -- 1 (weight: 2)
  0 -- 3 (weight: 6)
  ...

Kruskal MST:
  Total Weight: 16.00
  Spanning: True
  Edges (4):
    0 -- 1 (weight: 2)
    1 -- 2 (weight: 3)
    1 -- 4 (weight: 5)
    0 -- 3 (weight: 6)
```

## Try It Yourself
1. Implement Boruvka's algorithm (parallel, O(E log V))
2. Add support for dynamic MST (edge insertions/deletions)
3. Find k-th minimum spanning tree
4. Implement MST verification (check if given tree is MST)