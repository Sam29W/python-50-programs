# Program 62: Segment Tree - Range Queries and Updates

## Problem
Efficiently answer range queries (sum, min, max, gcd, etc.) and perform point/range updates on an array.

## Approach
**Segment Tree**: Binary tree where each node represents a segment of the array.
- Leaves: individual elements
- Internal nodes: operation on children (sum, min, max, etc.)
- Query: O(log n) by combining O(log n) segments
- Update: O(log n) by updating path to root

**Lazy Propagation**: For range updates (add value to range)
- Store pending updates in lazy array
- Push down only when needed

## Complexity
- **Build**: O(n)
- **Point Update**: O(log n)
- **Range Query**: O(log n)
- **Range Update (lazy)**: O(log n)
- **Space**: O(4n) ≈ O(n)

## Variants Implemented
1. Generic segment tree (any associative operation)
2. Lazy segment tree (range add, range sum)
3. 2D segment tree (matrix range sum)
4. Min/Max with index tracking

## How to Run
```bash
python 07-advanced-data-structures/62-segment-tree-range-queries/main.py
```

## Sample Output
```
=== SEGMENT TREE - RANGE QUERIES AND UPDATES ===

--- Example 1: Basic Segment Tree (Sum) ---
Array: [1, 3, 5, 7, 9, 11, 13, 15]
Sum [2, 6): 32
After update(3, 10): sum [2, 6) = 35

--- Example 4: Lazy Segment Tree (Range Add) ---
Initial: [1, 2, 3, 4, 5]
Sum [1, 4): 9
After range_add(1, 4, 10):
  Sum [1, 4): 39
```

## Try It Yourself
1. Implement segment tree beats (range chmin/chmax)
2. Add persistent segment tree (version history)
3. Implement fractional cascading for 2D queries
4. Add range assign (set to value) with lazy propagation