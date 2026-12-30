# Program 63: Fenwick Tree (Binary Indexed Tree)

## Problem
Efficiently support point updates and prefix/range sum queries on an array.

## Approach
**Fenwick Tree (BIT)**: Uses binary representation of indices.
- `tree[i]` stores sum of range `[i - (i & -i) + 1, i]`
- Update: add delta to all responsible nodes (O(log n))
- Query: accumulate from index down to 0 (O(log n))

## Variants
1. **Basic**: Point update, prefix/range sum
2. **2D**: Matrix range sum queries
3. **Range Add/Range Sum**: Two BITs for range updates
4. **Multiset**: Order statistics (k-th element, rank, bounds)

## Complexity
- **Build**: O(n)
- **Point Update**: O(log n)
- **Range Query**: O(log n)
- **Range Update**: O(log n) (with two BITs)
- **Space**: O(n) - more compact than segment tree

## How to Run
```bash
python 07-advanced-data-structures/63-fenwick-tree-binary-indexed/main.py
```

## Sample Output
```
=== FENWICK TREE (BINARY INDEXED TREE) ===

--- Example 1: Basic Fenwick Tree ---
Array: [3, 2, -1, 6, 5, 4, 1, 2]
Range sum [2,5]: 14
After add(2, 10): range [2,5] = 24

--- Example 5: Fenwick Tree as Multiset ---
Inserted: [5, 3, 8, 3, 10, 1, 5, 5, 7, 2]
Count of 5: 3
3rd smallest: 3
Lower bound of 4: 5
```

## Try It Yourself
1. Implement range min/max with Fenwick tree (requires different structure)
2. Add support for range multiplication
3. Implement Fenwick tree with coordinate compression for large values
4. Create a dynamic order statistic tree with Fenwick tree