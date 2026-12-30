# Program 57: Topological Sort - Kahn's and DFS Algorithms

## Problem
Order vertices of a directed acyclic graph (DAG) such that for every directed edge u→v, vertex u comes before v.

## Approach
**Kahn's Algorithm (BFS):**
1. Compute indegree of all vertices
2. Queue all vertices with indegree 0
3. Repeatedly remove vertex from queue, add to result, decrease indegree of neighbors
4. If result has all vertices, valid ordering; else cycle exists

**DFS Algorithm:**
1. DFS with three states: unvisited, visiting, visited
2. Add vertex to result after all neighbors processed (post-order)
3. Reverse result for topological order
4. Detect cycle if we encounter a "visiting" vertex

## Complexity
- **Time**: O(V + E) for both
- **Space**: O(V)

## Applications
- Course scheduling
- Build systems (make, bazel)
- Package managers (pip, npm)
- Task scheduling (critical path)
- Compiler dependency resolution

## How to Run
```bash
python 06-algorithms/57-topological-sort-kahn/main.py
```

## Sample Output
```
=== TOPOLOGICAL SORT - KAHN'S AND DFS ALGORITHMS ===

--- Example 1: Course Prerequisites ---
Course dependencies:
  CS101 -> CS102
  CS102 -> CS201
  CS201 -> CS301
  CS301 -> CS401
  CS101 -> CS202
  CS202 -> CS302
  CS302 -> CS402

Kahn's (BFS): ['CS101', 'CS102', 'CS201', 'CS301', 'CS401', 'CS202', 'CS302', 'CS402']
DFS:          ['CS101', 'CS202', 'CS302', 'CS402', 'CS102', 'CS201', 'CS301', 'CS401']

All valid orderings (4):
  1. ['CS101', 'CS102', 'CS201', 'CS202', 'CS301', 'CS302', 'CS401', 'CS402']
  ...
```

## Try It Yourself
1. Implement lexicographically smallest topological sort (use min-heap)
2. Find all topological sorts with parallelizable tasks
3. Add edge weights for longest path (critical path method)
4. Implement dynamic topological sort for incremental edge additions