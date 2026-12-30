# Program 68: Disjoint Set Union (Union-Find)

## Problem
Maintain a collection of disjoint sets with efficient union and find operations.

## Approach
**Union-Find** with two optimizations:
1. **Path Compression**: Make every node point directly to root during find
2. **Union by Rank**: Attach smaller tree to larger tree

## Variants
- **Basic**: Standard Union-Find
- **With History/Rollback**: For offline dynamic connectivity
- **Weighted**: Maintains potential differences (value[y] - value[x] = w)
- **2D**: For grid problems (percolation, islands)

## Complexity
- **Find/Union**: O(α(n)) ≈ O(1) amortized
- **Space**: O(n)

## Applications
- Kruskal's MST
- Cycle detection
- Connected components
- Percolation
- Dynamic connectivity

## How to Run
```bash
python 07-advanced-data-structures/68-disjoint-set-union-find/main.py
```

## Sample Output
```
=== DISJOINT SET UNION (UNION-FIND) ===

--- Example 1: Basic Union-Find ---
  union(0, 1) -> components: 9
  union(2, 3) -> components: 8
  union(1, 2) -> components: 7
Components: {0: [0, 1, 2, 3], 4: [4, 5], 6: [6, 7, 8, 9]}
Connected(0, 3): True
Component size of 0: 4
```

## Try It Yourself
1. Implement Union-Find with undo for persistent version
2. Add parallel Union-Find for multi-threaded use
3. Implement Union-Find for bipartiteness checking
4. Add approximate set size (for memory-constrained)