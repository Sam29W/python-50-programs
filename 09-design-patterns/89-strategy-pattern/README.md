# Program 89: Strategy Pattern

## Problem
Define a family of algorithms, encapsulate each one, and make them interchangeable.

## Approach
**Strategy**: Encapsulate algorithms in separate classes with a common interface. Context uses strategy through interface.

## How to Run
```bash
python 09-design-patterns/89-strategy-pattern/main.py
```

## Sample Output
```
=== STRATEGY PATTERN ===

--- Sorting Strategies ---
Original: [64, 34, 25, 12, 22, 11, 90, 5]
  QuickSort: [5, 11, 12, 22, 25, 34, 64, 90] (0.000012s)
  MergeSort: [5, 11, 12, 22, 25, 34, 64, 90] (0.000008s)
```

## Try It Yourself
1. Implement strategy with dependency injection
2. Add strategy with runtime configuration
3. Create strategy with plugin system
4. Implement strategy with composite patterns