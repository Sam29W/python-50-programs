# Program 59: Edit Distance (Levenshtein Distance)

## Problem
Find the minimum number of single-character edits (insertions, deletions, substitutions) to transform one string into another.

## Approach
Dynamic Programming:
- `dp[i][j]` = edit distance between s1[0:i] and s2[0:j]
- If s1[i-1] == s2[j-1]: `dp[i][j] = dp[i-1][j-1]`
- Else: `dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])`
  - Deletion, Insertion, Substitution

## Variants
- **Damerau-Levenshtein**: Adds transposition (swap adjacent) as single operation
- **Weighted**: Different costs for each operation type
- **Space-optimized**: O(min(m,n)) space using 2 rows

## Complexity
- **Time**: O(m × n)
- **Space**: O(m × n) or O(min(m, n)) optimized

## Applications
- Spell checking / autocorrect
- DNA sequence alignment
- Natural language processing
- Plagiarism detection
- Fuzzy string matching

## How to Run
```bash
python 06-algorithms/59-edit-distance-levenshtein/main.py
```

## Sample Output
```
=== EDIT DISTANCE (LEVENSHTEIN DISTANCE) ===

--- Example 1: Basic Edit Distance ---
s1 = 'kitten'
s2 = 'sitting'
Distance: 3
Operations:
  Substitute 'k' -> 's' at pos 0
  Match 'i' at pos 1
  Match 't' at pos 2
  Match 't' at pos 3
  Match 'e' at pos 4
  Substitute 'n' -> 'i' at pos 5
  Insert 'g' at pos 6
```

## Try It Yourself
1. Implement Ukkonen's algorithm (O(nd)) for edit distance with threshold
2. Add affine gap penalties (different cost for opening vs extending gap)
3. Implement Myers' O(ND) diff algorithm (used in git diff)
4. Create a spell checker with BK-tree for fast dictionary lookup