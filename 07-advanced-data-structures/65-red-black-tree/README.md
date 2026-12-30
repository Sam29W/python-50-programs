# Program 65: Red-Black Tree - Self-Balancing BST

## Problem
Implement a self-balancing BST with faster insertions than AVL.

## Approach
**Red-Black Tree**: Nodes colored Red/Black with 5 properties:
1. Every node is Red or Black
2. Root is Black
3. All leaves (NIL) are Black
4. Red nodes have Black children
5. All paths from node to leaves have same number of Black nodes

**Operations**: Insert with fixup (recolor + rotate), Delete with fixup.

## Complexity
- **Search/Insert/Delete**: O(log n) guaranteed
- **Height**: ≤ 2 × log₂(n+1)
- **Space**: O(n)

## Comparison with AVL
- AVL: More strictly balanced, slightly slower inserts
- Red-Black: Faster inserts, slightly taller (up to 2x black-height)

## How to Run
```bash
python 07-advanced-data-structures/65-red-black-tree/main.py
```

## Sample Output
```
=== RED-BLACK TREE - SELF-BALANCING BST ===

--- Example 1: Basic Operations ---
Inserting: [10, 20, 30, 40, 50, 25, 5, 15, 35, 45]
Inorder: [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
Size: 10, Height: 5
Valid RB tree: True

--- Example 4: Stress Test ---
1000 random inserts: size=1000, height=16, valid=True
Max theoretical height: 19.9
```

## Try It Yourself
1. Implement left-leaning Red-Black tree (simpler)
2. Add split/join for parallel operations
3. Implement interval tree using Red-Black tree
4. Add bulk insert optimization