# Program 55: Maximum Flow - Ford-Fulkerson (Edmonds-Karp)

## Problem
Find the maximum flow from source to sink in a flow network with capacity constraints on edges.

## Approach
**Edmonds-Karp** (Ford-Fulkerson with BFS):
1. Build residual graph with forward/backward edges
2. Repeatedly find shortest augmenting path using BFS
3. Augment flow along path by bottleneck capacity
4. Update residual capacities
5. When no augmenting path exists, flow is maximum

**Min-Cut Max-Flow Theorem**: Max flow value = Min cut capacity

## Complexity
- **Time**: O(V × E²) - guaranteed polynomial
- **Space**: O(V + E)

## Applications
- Bipartite matching
- Image segmentation (min cut)
- Network reliability
- Circulation problems

## How to Run
```bash
python 06-algorithms/55-maximum-flow-ford-fulkerson/main.py
```

## Sample Output
```
=== MAXIMUM FLOW - FORD-FULKERSON (EDMONDS-KARP) ===

--- Example 1: Classic Network ---
Flow Network (6 vertices, source=0, sink=5):
  0 -> 1: flow=0/16
  0 -> 2: flow=0/13
  ...

Max Flow: 23
Augmenting paths found: 4
  Path 1: 0 -> 1 -> 3 -> 5
  Path 2: 0 -> 2 -> 4 -> 5
  Path 3: 0 -> 1 -> 2 -> 4 -> 3 -> 5
  Path 4: 0 -> 2 -> 1 -> 3 -> 5

Min Cut: S=[0, 1, 2], T=[3, 4, 5]
Min Cut Capacity: 23
```

## Try It Yourself
1. Implement Dinic's algorithm (O(V²E)) for faster max flow
2. Add capacity scaling for faster practical performance
3. Implement push-relabel (highest label) for dense graphs
4. Solve minimum cost max flow with successive shortest paths