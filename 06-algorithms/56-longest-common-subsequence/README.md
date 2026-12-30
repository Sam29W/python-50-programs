# Longest Common Subsequence

## 1. The problem

Given two strings, find their longest common subsequence (LCS) — the longest
sequence of characters that appears in both strings in the same order (but
not necessarily contiguously). For example, the LCS of "ABCBDAB" and "BDCAB"
is "BCAB" (length 4).

## 2. What the program does

This program:

- Reads two strings from the user.
- Validates that each string is non-empty.
- Computes the length of their longest common subsequence using dynamic
  programming.
- Prints the length and one possible LCS string.

## 3. The approach, step by step

1. Read the first string from the user; validate it is non-empty.
2. Read the second string from the user; validate it is non-empty.
3. `longest_common_subsequence(s1, s2)` handles the computation:
   - Create a 2D DP table of size (m+1) x (n+1) where m and n are the string
     lengths; dp[i][j] stores the LCS length of s1[:i] and s2[:j].
   - Fill the table: if characters match, take dp[i-1][j-1] + 1; otherwise
     take max(dp[i-1][j], dp[i][j-1]).
   - Backtrack from dp[m][n] to reconstruct one LCS string.
4. Print the LCS length and the LCS string.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Longest Common Subsequence.

Computes the length of the longest common subsequence (LCS) between two strings
using dynamic programming. Also returns one possible LCS string.
"""


def longest_common_subsequence(s1, s2):
    """Return the length of the LCS and one possible LCS string.

    Uses a 2D DP table where dp[i][j] is the LCS length of s1[:i] and s2[:j].
    Time and space complexity: O(m*n) where m and n are the lengths of the
    two strings.
    """
    m, n = len(s1), len(s2)
    # Create a (m+1) x (n+1) table initialized to 0
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Build the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Reconstruct one LCS by backtracking
    i, j = m, n
    lcs_chars = []
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcs_chars.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs_string = ''.join(reversed(lcs_chars))
    return dp[m][n], lcs_string


def _read_string(prompt):
    """Read a single non-empty string line, validating it."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            print("Input ended.")
            return None
        line = line.strip()
        if line == "":
            print("Input cannot be empty. Please enter a string.")
            continue
        return line


def main():
    """Run the LCS program."""
    print("Longest Common Subsequence")
    s1 = _read_string("Enter first string: ")
    if s1 is None:
        print("Goodbye!")
        return
    s2 = _read_string("Enter second string: ")
    if s2 is None:
        print("Goodbye!")
        return

    length, lcs = longest_common_subsequence(s1, s2)
    print(f"Length of LCS: {length}")
    print(f"LCS: {lcs}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `longest_common_subsequence(s1, s2)` — creates a 2D DP table where
  `dp[i][j]` stores the LCS length of `s1[:i]` and `s2[:j]`. Fills the table
  row by row: if characters match, add 1 to the diagonal value; otherwise take
  the max of the cell above and the cell to the left. Backtracks from
  `dp[m][n]` to build the LCS string.
- `_read_string(prompt)` — reads one non-empty string, retrying on empty
  input. Returns `None` on EOF.
- `main()` — reads two strings, computes the LCS length and string, then
  prints them.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 06-algorithms/56-longest-common-subsequence/main.py
```

Sample run (user input shown in **bold**):

```
Longest Common Subsequence
Enter first string: ABCBDAB
Enter second string: ABCBDAB
Length of LCS: 7
LCS: ABCBDAB
```

Real output captured from the terminal:

- `ABCBDAB` / `ABCBDAB` → `Length of LCS: 7`, `LCS: ABCBDAB`
- `ABCDEF` / `ACE` → `Length of LCS: 3`, `LCS: ACE`
- `abc` / `xyz` → `Length of LCS: 0`, `LCS: ` (no common subsequence)
- empty string → `Input cannot be empty. Please enter a string.` (then asks again)

## 7. Key concepts learned

- Dynamic programming: break the problem into subproblems (LCS of prefixes)
  and store results in a table.
- 2D DP table: `dp[i][j]` depends on `dp[i-1][j-1]`, `dp[i-1][j]`, and
  `dp[i][j-1]`.
- Backtracking: reconstructing the actual LCS by tracing back through the
  table.
- List comprehension: creating the 2D table with `[[0] * (n + 1) for _ in range(m + 1)]`.

## 8. Complexity

- Time: O(m*n) where m and n are the lengths of the two strings (filling the
  DP table).
- Space: O(m*n) for the DP table.

## 9. Try it Yourself

Modify the program to return all possible LCS strings (not just one) when there
are ties during backtracking. Also try a space-optimized version that only
keeps two rows of the table at a time.