# Program 51: Dijkstra's Shortest Path Algorithm

## Problem
Find the shortest path from a single source vertex to all other vertices in a weighted graph with non-negative edge weights.

## Approach
Dijkstra's algorithm uses a greedy strategy with a priority queue (min-heap):
1. Initialize all distances to infinity except the source (distance = 0)
2. Use a min-heap to always process the vertex with the smallest known distance
3. For each neighbor, "relax" the edge: if a shorter path is found, update the distance
4. Track predecessors to reconstruct actual paths

## Key Concepts
- **Priority Queue (Min-Heap)**: O(log V) extraction of minimum distance vertex
- **Edge Relaxation**: Updating distance when a shorter path is found
- **Greedy Choice**: Always expand the closest unvisited vertex
- **Non-negative Weights**: Required for correctness (negative weights break the greedy property)

## Complexity
- **Time**: O((V + E) log V) with binary heap
- **Space**: O(V) for distances, predecessors, and visited set

## How to Run
```bash
python 06-algorithms/51-dijkstra-shortest-path/main.py
```

## Sample Output
```
=== DIJKSTRA'S SHORTEST PATH ALGORITHM ===

--- Example 1: Simple Graph ---
Graph with 5 vertices:
  0 -> 1 (weight: 4), 0 -> 2 (weight: 2)
  1 -> 2 (weight: 1), 1 -> 3 (weight: 5)
  2 -> 3 (weight: 8), 2 -> 4 (weight: 10)
  3 -> 4 (weight: 2), 3 -> 1 (weight: 3)

Shortest distances from vertex 0:
  Vertex 0: distance = 0.0, path = 0
  Vertex 1: distance = 3.0, path = 0 -> 2 -> 1
  Vertex 2: distance = 2.0, path = 0 -> 2
  Vertex 3: distance = 8.0, path = 0 -> 2 -> 1 -> 3
  Vertex 4: distance = 10.0, path = 0 -> 2 -> 1 -> 3 -> 4

--- Example 2: Undirected Graph (Road Network) ---
...
```

## Try It Yourself
1. Modify the graph to have negative weights and observe incorrect results
2. Implement a version using adjacency matrix instead of adjacency list
3. Add early termination when target vertex is reached
4. Compare with Bellman-Ford algorithm for graphs with negative weights