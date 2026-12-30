# Program 70: Graph Representations and Algorithms

## Problem
Implement fundamental graph data structures and algorithms.

## Data Structures
- **Adjacency Matrix**: O(V²) space, O(1) edge queries, good for dense graphs
- **Adjacency List**: O(V+E) space, O(deg) edge queries, good for sparse graphs

## Algorithms Implemented
- BFS/DFS traversal
- Connected components
- Bipartite check
- Topological sort (Kahn's)
- Dijkstra (non-negative weights)
- Bellman-Ford (negative weights)
- Floyd-Warshall (all-pairs)
- Prim's MST
- Bridges and articulation points

## Complexity
| Algorithm | Time | Space |
|-----------|------|-------|
| BFS/DFS | O(V+E) | O(V) |
| Dijkstra | O(E log V) | O(V) |
| Bellman-Ford | O(VE) | O(V) |
| Floyd-Warshall | O(V³) | O(V²) |
| Prim | O(E log V) | O(V) |

## How to Run
```bash
python 07-advanced-data-structures/70-graph-adjacency-matrix-list/main.py
```

## Sample Output
```
=== GRAPH REPRESENTATIONS AND ALGORITHMS ===

--- Example 3: BFS/DFS ---
BFS from 0: [0, 1, 2, 3, 4, 5, 6]
DFS from 0: [0, 1, 3, 4, 2, 5, 6]

--- Example 9: Bridges and Articulation Points ---
Bridges: [(1, 3)]
Articulation points: [1]
```

## Try It Yourself
1. Implement Johnson's algorithm (all-pairs with negative weights)
2. Add Dinic's max flow
3. Implement strongly connected components (Kosaraju/Tarjan)
4. Add graph coloring (greedy, DSATUR)