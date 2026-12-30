# Program 60: Suffix Array Construction

## Problem
Build a sorted array of all suffixes of a string for fast pattern matching and string algorithms.

## Approach
Three algorithms implemented:
1. **Naive**: O(n² log n) - sort all suffixes directly
2. **Prefix Doubling**: O(n log n) - iteratively sort by 2^k prefixes using ranks
3. **SA-IS**: O(n) - linear time induced sorting algorithm

## Key Data Structures
- **SA[i]**: Starting position of i-th smallest suffix
- **Rank[i]**: Position of suffix i in SA (inverse of SA)
- **LCP[i]**: Longest common prefix between SA[i] and SA[i-1]

## Complexity
- **Naive**: O(n² log n) time, O(n) space
- **Doubling**: O(n log n) time, O(n) space
- **SA-IS**: O(n) time, O(n) space
- **LCP (Kasai)**: O(n) time, O(n) space

## Applications
- Pattern matching (binary search on SA)
- Longest repeated substring
- Longest common substring
- Burrows-Wheeler Transform (compression)
- Full-text search engines

## How to Run
```bash
python 06-algorithms/60-suffix-array-construction/main.py
```

## Sample Output
```
=== SUFFIX ARRAY CONSTRUCTION ---

--- Example 1: Basic Suffix Array ---
String: 'banana' (length 6)
Rank    SA Suffix                          LCP
------------------------------------------------------------
    0    5 a                                0
    1    3 ana                              1
    2    1 anana                            3
    3    0 banana                           0
    4    4 na                               0
    5    2 nana                             2

Longest repeated substring: 'ana' (length 3)
```

## Try It Yourself
1. Implement suffix tree construction (Ukkonen's algorithm)
2. Add wildcard pattern matching on suffix array
3. Implement compressed suffix array (FM-index)
4. Add approximate string matching with k mismatches