# Program 97: Iterator and Generator Protocols

## Problem
Implement custom iterators and generators for lazy, memory-efficient iteration.

## Approach
**Iterator Protocol**: Implement `__iter__` and `__next__` methods.
**Generator**: Use `yield` to create generator functions.
**Generator Expressions**: Lazy evaluation with parentheses syntax.

## How to Run
```bash
python 10-advanced-oop/97-iterator-generator-protocol/main.py
```

## Sample Output
```
=== ITERATOR AND GENERATOR PROTOCOLS ===

--- Generator Expressions ---
Generator: <generator object <genexpr> at 0x...>
Values: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
Generator size: 104 bytes
List size: 8296 bytes
```

## Try It Yourself
1. Implement iterator for database cursor
2. Add generator for streaming API responses
3. Create iterator for tree traversal
4. Implement generator for log file parsing