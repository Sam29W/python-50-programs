# Program 58: Longest Common Subsequence (LCS)

## Problem
Find the longest subsequence common to two sequences. A subsequence maintains relative order but elements need not be contiguous.

## Approach
Dynamic Programming:
- `dp[i][j]` = LCS length of X[0:i] and Y[0:j]
- If X[i-1] == Y[j-1]: `dp[i][j] = dp[i-1][j-1] + 1`
- Else: `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`
- Reconstruct by backtracking from dp[m][n]

## Variants
- **Space-optimized**: O(min(m,n)) space using 2 rows
- **All LCS**: Backtrack to find all distinct LCS strings
- **Multiple strings**: Pairwise reduction

## Complexity
- **Time**: O(m × n)
- **Space**: O(m × n) or O(min(m, n)) optimized

## Applications
- Diff tools (git diff)
- DNA sequence alignment
- Plagiarism detection
- File comparison

## How to Run
```bash
python 06-algorithms/58-longest-common-subsequence/main.py
```

## Sample Output
```
=== LONGEST COMMON SUBSEQUENCE (LCS) ===

--- Example 1: Basic LCS ---
X = ABCBDAB
Y = BDCABA
LCS Length: 4
LCS: BCBA

All LCS (2): ['BCAB', 'BCBA']
```

## Try It Yourself
1. Implement Hunt-Szymanski algorithm (O((r+n) log n)) for LCS with few matches
2. Add affine gap penalties for bioinformatics alignment
3. Implement LCS for sequences of tokens (not just characters)
4. Create a visual diff tool with side-by-side comparison