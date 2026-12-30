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