# Program 67: Skip List - Probabilistic Balanced Structure

## Problem
Implement a skip list for O(log n) expected search/insert/delete with simpler code than balanced BSTs.

## Approach
**Skip List**: Multi-level linked list with probabilistic skip pointers.
- Each node has random level (geometric distribution with p=0.5)
- Higher levels skip more nodes
- Search starts at top level, drops down when next node is too large

## Complexity
- **Search/Insert/Delete**: O(log n) expected
- **Space**: O(n) expected
- **Height**: O(log n) with high probability

## Advantages
- Simpler than AVL/Red-Black trees
- Lock-free concurrent variants exist
- Cache-friendly (linked lists)
- Easy to implement range queries

## How to Run
```bash
python 07-advanced-data-structures/67-skip-list-probabilistic/main.py
```

## Sample Output
```
=== SKIP LIST - PROBABILISTIC BALANCED STRUCTURE ===

--- Example 1: Basic Skip List ---
Inserting: [10, 20, 30, 40, 50, 25, 5, 15, 35, 45]
Inorder: [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
Size: 10, Height: 4
  Level 3: 10 -> 30 -> 50
  Level 2: 5 -> 10 -> 20 -> 30 -> 40 -> 50
  Level 1: 5 -> 10 -> 15 -> 20 -> 25 -> 30 -> 35 -> 40 -> 45 -> 50
  Level 0: 5 -> 10 -> 15 -> 20 -> 25 -> 30 -> 35 -> 40 -> 45 -> 50
```

## Try It Yourself
1. Implement lock-free concurrent skip list
2. Add skiplist with finger search (fast for nearby keys)
3. Implement skip graph (distributed skip list)
4. Add compression for small integers