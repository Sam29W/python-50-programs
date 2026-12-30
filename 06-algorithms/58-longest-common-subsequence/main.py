"""
Longest Common Subsequence (LCS) - Dynamic Programming

Find the longest subsequence common to two sequences.
Subsequence: elements in same relative order, not necessarily contiguous.
"""

from typing import List, Tuple, Optional
from dataclasses import dataclass
import sys


@dataclass
class LCSResult:
    """Result of LCS computation."""
    length: int
    sequence: str
    dp_table: List[List[int]]


def lcs_length_dp(X: str, Y: str) -> Tuple[int, List[List[int]]]:
    """
    Compute LCS length using DP.

    Time Complexity: O(m * n)
    Space Complexity: O(m * n) for full table
    """
    m, n = len(X), len(Y)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n], dp


def reconstruct_lcs(X: str, Y: str, dp: List[List[int]]) -> str:
    """Reconstruct LCS from DP table."""
    i, j = len(X), len(Y)
    lcs_chars = []

    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs_chars.append(X[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return ''.join(reversed(lcs_chars))


def lcs_space_optimized(X: str, Y: str) -> int:
    """
    Space-optimized LCS length using only 2 rows.

    Space Complexity: O(min(m, n))
    """
    m, n = len(X), len(Y)
    if m < n:
        X, Y = Y, X
        m, n = n, m

    prev = [0] * (n + 1)
    curr = [0] * (n + 1)

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = max(prev[j], curr[j - 1])
        prev, curr = curr, prev

    return prev[n]


def lcs_all(X: str, Y: str) -> List[str]:
    """Find ALL distinct LCS strings (for small sequences)."""
    m, n = len(X), len(Y)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Backtrack to find all LCS
    memo = {}

    def backtrack(i: int, j: int) -> set:
        if i == 0 or j == 0:
            return {""}
        if (i, j) in memo:
            return memo[(i, j)]

        if X[i - 1] == Y[j - 1]:
            result = {s + X[i - 1] for s in backtrack(i - 1, j - 1)}
        else:
            result = set()
            if dp[i - 1][j] >= dp[i][j - 1]:
                result.update(backtrack(i - 1, j))
            if dp[i][j - 1] >= dp[i - 1][j]:
                result.update(backtrack(i, j - 1))

        memo[(i, j)] = result
        return result

    return sorted(list(backtrack(m, n)))


def lcs_multiple(strings: List[str]) -> str:
    """Find LCS of multiple strings (pairwise reduction)."""
    if not strings:
        return ""
    result = strings[0]
    for s in strings[1:]:
        _, dp = lcs_length_dp(result, s)
        result = reconstruct_lcs(result, s, dp)
        if not result:
            break
    return result


def print_dp_table(X: str, Y: str, dp: List[List[int]]) -> None:
    """Print DP table for visualization."""
    m, n = len(X), len(Y)
    print("    ", end="")
    for ch in Y:
        print(f" {ch} ", end="")
    print()
    print("  " + "-" * (n * 3 + 1))

    for i in range(m + 1):
        if i == 0:
            print("∅ |", end="")
        else:
            print(f"{X[i-1]} |", end="")
        for j in range(n + 1):
            print(f"{dp[i][j]:2d} ", end="")
        print()


def lcs_with_path(X: str, Y: str) -> Tuple[int, str, List[Tuple[int, int]]]:
    """
    LCS with alignment path (indices in both strings).
    Returns (length, lcs_string, [(i, j), ...]) where i,j are 0-indexed positions.
    """
    m, n = len(X), len(Y)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Reconstruct with positions
    i, j = m, n
    lcs_chars = []
    positions = []

    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs_chars.append(X[i - 1])
            positions.append((i - 1, j - 1))
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return dp[m][n], ''.join(reversed(lcs_chars)), list(reversed(positions))


def main() -> None:
    print("=" * 60)
    print("LONGEST COMMON SUBSEQUENCE (LCS)")
    print("=" * 60)

    # Example 1: Basic strings
    print("\n--- Example 1: Basic LCS ---")
    X1, Y1 = "ABCBDAB", "BDCABA"
    length1, dp1 = lcs_length_dp(X1, Y1)
    lcs1 = reconstruct_lcs(X1, Y1, dp1)

    print(f"X = {X1}")
    print(f"Y = {Y1}")
    print(f"LCS Length: {length1}")
    print(f"LCS: {lcs1}")
    print_dp_table(X1, Y1, dp1)

    # All LCS
    all_lcs = lcs_all(X1, Y1)
    print(f"All LCS ({len(all_lcs)}): {all_lcs}")

    # Example 2: DNA sequences
    print("\n--- Example 2: DNA Sequences ---")
    dna1 = "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA"
    dna2 = "GTCGTTCGGAATGCCGTTGCTCTGTAAA"

    length2, dp2 = lcs_length_dp(dna1, dna2)
    lcs2 = reconstruct_lcs(dna1, dna2, dp2)

    print(f"DNA 1: {dna1}")
    print(f"DNA 2: {dna2}")
    print(f"LCS Length: {length2}")
    print(f"LCS: {lcs2}")

    # With alignment
    _, _, positions = lcs_with_path(dna1, dna2)
    print("Alignment positions (0-indexed):")
    for i, (p1, p2) in enumerate(positions):
        print(f"  {i+1}: DNA1[{p1}] = DNA2[{p2}] = {dna1[p1]}")

    # Example 3: Space optimized
    print("\n--- Example 3: Space Optimized ---")
    X3 = "AGGTAB"
    Y3 = "GXTXAYB"

    full_length, _ = lcs_length_dp(X3, Y3)
    opt_length = lcs_space_optimized(X3, Y3)

    print(f"X = {X3}, Y = {Y3}")
    print(f"Full DP Length: {full_length}")
    print(f"Optimized Length: {opt_length}")
    print(f"Match: {full_length == opt_length}")

    # Example 4: Multiple strings
    print("\n--- Example 4: Multiple Strings ---")
    strings = [
        "ABCBDAB",
        "BDCABA",
        "BADACB"
    ]
    multi_lcs = lcs_multiple(strings)
    print(f"Strings: {strings}")
    print(f"Pairwise LCS: {multi_lcs}")

    # Example 5: Diff-like application
    print("\n--- Example 5: Diff Application ---")
    old_file = """def hello():
    print("Hello World")
    return 42

def main():
    hello()"""

    new_file = """def hello(name):
    print(f"Hello {name}")
    return 42

def main():
    hello("World")"""

    old_lines = old_file.split('\n')
    new_lines = new_file.split('\n')

    # LCS on lines
    length5, dp5 = lcs_length_dp('\n'.join(old_lines), '\n'.join(new_lines))
    lcs5 = reconstruct_lcs('\n'.join(old_lines), '\n'.join(new_lines), dp5)
    lcs_lines = lcs5.split('\n')

    print(f"Old file ({len(old_lines)} lines):")
    for i, line in enumerate(old_lines):
        marker = " " if line in lcs_lines else "-"
        print(f"  {marker} {i+1}: {line}")

    print(f"\nNew file ({len(new_lines)} lines):")
    for i, line in enumerate(new_lines):
        marker = " " if line in lcs_lines else "+"
        print(f"  {marker} {i+1}: {line}")

    print(f"\nCommon lines (LCS): {len(lcs_lines)}")
    for line in lcs_lines:
        if line.strip():
            print(f"    {line}")

    # Example 6: Interactive
    print("\n--- Interactive Mode ---")
    print("Enter two strings to find LCS (or press Enter to skip):")
    try:
        X = input("String X: ").strip()
        if X:
            Y = input("String Y: ").strip()

            length, dp = lcs_length_dp(X, Y)
            lcs = reconstruct_lcs(X, Y, dp)

            print(f"\nLength: {length}")
            print(f"LCS: {lcs}")

            if len(X) <= 20 and len(Y) <= 20:
                print_dp_table(X, Y, dp)

            all_lcs = lcs_all(X, Y)
            if len(all_lcs) > 1:
                print(f"All LCS ({len(all_lcs)}): {all_lcs}")
    except (KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()