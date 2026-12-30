# Program 69: Heap / Priority Queue

## Problem
Implement various heap data structures for priority queue operations.

## Approaches
1. **Binary Heap**: Array-based complete binary tree
2. **Max-Heap**: Via key negation
3. **Indexed Priority Queue**: O(1) access + decrease-key
4. **d-ary Heap**: Each node has d children (better cache)
5. **Pairing Heap**: Self-adjusting, good for decrease-key

## Complexity
| Operation | Binary | d-ary | Pairing | Indexed |
|-----------|--------|-------|---------|---------|
| Push      | O(log n) | O(log_d n) | O(1)* | O(log n) |
| Pop       | O(log n) | O(d log_d n) | O(log n)* | O(log n) |
| Decrease  | O(log n) | O(log_d n) | O(1)* | O(log n) |

*amortized

## How to Run
```bash
python 07-advanced-data-structures/69-heap-priority-queue/main.py
```

## Sample Output
```
=== HEAP / PRIORITY QUEUE ===

--- Example 1: Binary Min-Heap ---
Heap: [1, 2, 3, 4, 5, 8, 7, 6, 9]
Pop order: 1 2 3 4 5 6 7 8 9 

--- Example 8: Running Median ---
After 5: median = 5.0
After 2: median = 3.5
After 8: median = 5.0
```

## Try It Yourself
1. Implement Fibonacci heap (theoretically optimal decrease-key)
2. Add meldable heap (leftist, skew, binomial)
3. Implement soft heap (approximate priority queue)
4. Add parallel heap for multi-core