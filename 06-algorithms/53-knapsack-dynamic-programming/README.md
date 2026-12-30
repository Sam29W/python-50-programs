# Program 53: 0/1 Knapsack Problem - Dynamic Programming

## Problem
Given a set of items, each with a weight and value, determine the maximum value that can fit in a knapsack of fixed capacity. Each item can be taken at most once (0/1).

## Approach
Dynamic Programming with a 2D table:
- `dp[i][w]` = maximum value using first `i` items with capacity `w`
- Transition: `dp[i][w] = max(dp[i-1][w], dp[i-1][w-weight[i]] + value[i])`
- Reconstruct solution by backtracking from `dp[n][W]`

## Variants
1. **0/1 Knapsack**: Each item 0 or 1 times (standard)
2. **Unbounded Knapsack**: Unlimited copies of each item
3. **Fractional Knapsack**: Items can be split (greedy works)

## Complexity
- **Time**: O(n × W) where n = items, W = capacity
- **Space**: O(n × W) for full table, O(W) for optimized 1D array

## How to Run
```bash
python 06-algorithms/53-knapsack-dynamic-programming/main.py
```

## Sample Output
```
=== 0/1 KNAPSACK PROBLEM - DYNAMIC PROGRAMMING ===

--- Example 1: Classic 0/1 Knapsack ---
Capacity: 5kg
Items:
  Laptop (w=3, v=2000)
  Camera (w=2, v=1500)
  Phone (w=1, v=1000)
  Watch (w=1, v=500)
  Tablet (w=2, v=1200)
  Headphones (w=1, v=300)

Optimal Value: $3700
Total Weight: 5kg / 5kg
Selected Items:
  Laptop (w=3, v=2000)
  Camera (w=2, v=1500)
```

## Try It Yourself
1. Modify to handle items with same weight but different values
2. Implement the meet-in-the-middle approach for n ≤ 40 (O(2^(n/2)))
3. Add constraints like "must take item A if item B is taken"
4. Compare DP vs branch-and-bound for larger instances