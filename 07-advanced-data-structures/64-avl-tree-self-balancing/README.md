# Program 64: AVL Tree - Self-Balancing BST

## Problem
Implement a self-balancing binary search tree that maintains O(log n) height.

## Approach
**AVL Tree**: Height-balanced BST where balance factor ∈ {-1, 0, 1} for all nodes.
- **Rotations**: Left, Right, Left-Right, Right-Left
- **Insert**: Standard BST insert + rebalance up the path
- **Delete**: Standard BST delete + rebalance up the path
- **Order Statistics**: Augment with subtree size for rank/select

## Complexity
- **Search/Insert/Delete**: O(log n) guaranteed
- **Space**: O(n)
- **Height**: ≤ 1.44 × log₂(n+2)

## Applications
- Database indexes
- Symbol tables
- Order statistics
- When guaranteed O(log n) is required

## How to Run
```bash
python 07-advanced-data-structures/64-avl-tree-self-balancing/main.py
```

## Sample Output
```
=== AVL TREE - SELF-BALANCING BST ===

--- Example 1: Basic Operations ---
Inserting: [10, 20, 30, 40, 50, 25, 5, 15, 35, 45]
Inorder (sorted): [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
Size: 10, Height: 4, Balanced: True
Rotations: 3

--- Example 4: Stress Test (1000 insertions) ---
Inserted 1000 random keys
Height: 13, Balanced: True
Theoretical max height: 13.5
```

## Try It Yourself
1. Implement Red-Black Tree (faster insertions, slightly less balanced)
2. Add split/join operations
3. Implement persistent AVL tree (version history)
4. Add range delete (delete all keys in range)