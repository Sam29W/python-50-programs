"""
Edit Distance (Levenshtein Distance) - Dynamic Programming

Minimum number of single-character edits (insertions, deletions, substitutions)
required to change one string into another.
"""

from typing import List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class Operation(Enum):
    MATCH = "match"
    SUBSTITUTE = "substitute"
    INSERT = "insert"
    DELETE = "delete"


@dataclass
class EditOperation:
    """Single edit operation."""
    op: Operation
    char_from: str = ""
    char_to: str = ""
    position: int = -1


@dataclass
class EditDistanceResult:
    """Result of edit distance computation."""
    distance: int
    operations: List[EditOperation]
    dp_table: List[List[int]]


def levenshtein_distance(s1: str, s2: str) -> Tuple[int, List[List[int]]]:
    """
    Compute Levenshtein distance with full DP table.

    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Initialize base cases
    for i in range(m + 1):
        dp[i][0] = i  # Delete all characters
    for j in range(n + 1):
        dp[0][j] = j  # Insert all characters

    # Fill DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]  # Match, no cost
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],      # Deletion
                    dp[i][j - 1],      # Insertion
                    dp[i - 1][j - 1]   # Substitution
                )

    return dp[m][n], dp


def levenshtein_distance_optimized(s1: str, s2: str) -> int:
    """
    Space-optimized Levenshtein distance using 2 rows.

    Space Complexity: O(min(m, n))
    """
    m, n = len(s1), len(s2)
    if m < n:
        s1, s2 = s2, s1
        m, n = n, m

    prev = list(range(n + 1))
    curr = [0] * (n + 1)

    for i in range(1, m + 1):
        curr[0] = i
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
        prev, curr = curr, prev

    return prev[n]


def reconstruct_operations(s1: str, s2: str, dp: List[List[int]]) -> List[EditOperation]:
    """Reconstruct edit operations from DP table."""
    i, j = len(s1), len(s2)
    operations = []

    while i > 0 or j > 0:
        if i > 0 and j > 0 and s1[i - 1] == s2[j - 1]:
            operations.append(EditOperation(Operation.MATCH, s1[i - 1], s2[j - 1], i - 1))
            i -= 1
            j -= 1
        elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:
            operations.append(EditOperation(Operation.SUBSTITUTE, s1[i - 1], s2[j - 1], i - 1))
            i -= 1
            j -= 1
        elif j > 0 and dp[i][j] == dp[i][j - 1] + 1:
            operations.append(EditOperation(Operation.INSERT, "", s2[j - 1], i))
            j -= 1
        elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            operations.append(EditOperation(Operation.DELETE, s1[i - 1], "", i - 1))
            i -= 1
        else:
            # Should not happen with correct DP
            break

    operations.reverse()
    return operations


def damerau_levenshtein(s1: str, s2: str) -> int:
    """
    Damerau-Levenshtein distance (allows transpositions).
    Transposition: swapping two adjacent characters counts as 1 operation.
    """
    m, n = len(s1), len(s2)
    # Use larger table for transposition handling
    dp = [[0] * (n + 2) for _ in range(m + 2)]

    maxdist = m + n
    dp[0][0] = maxdist
    for i in range(m + 1):
        dp[i + 1][0] = maxdist
        dp[i + 1][1] = i
    for j in range(n + 1):
        dp[0][j + 1] = maxdist
        dp[1][j + 1] = j

    da = {chr(c): 0 for c in range(256)}  # Last row each character seen

    for i in range(1, m + 1):
        db = 0
        for j in range(1, n + 1):
            i1 = da.get(s2[j - 1], 0)
            j1 = db

            if s1[i - 1] == s2[j - 1]:
                cost = 0
                db = j
            else:
                cost = 1

            dp[i + 1][j + 1] = min(
                dp[i][j] + cost,           # Substitution
                dp[i + 1][j] + 1,          # Insertion
                dp[i][j + 1] + 1,          # Deletion
                dp[i1][j1] + (i - i1 - 1) + 1 + (j - j1 - 1)  # Transposition
            )

        da[s1[i - 1]] = i

    return dp[m + 1][n + 1]


def weighted_edit_distance(
    s1: str, s2: str,
    insert_cost: float = 1.0,
    delete_cost: float = 1.0,
    substitute_cost: float = 1.0
) -> float:
    """Edit distance with custom operation costs."""
    m, n = len(s1), len(s2)
    dp = [[0.0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i * delete_cost
    for j in range(n + 1):
        dp[0][j] = j * insert_cost

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = min(
                    dp[i - 1][j] + delete_cost,
                    dp[i][j - 1] + insert_cost,
                    dp[i - 1][j - 1] + substitute_cost
                )

    return dp[m][n]


def print_dp_table(s1: str, s2: str, dp: List[List[int]]) -> None:
    """Print DP table."""
    m, n = len(s1), len(s2)
    print("    ∅ ", end="")
    for ch in s2:
        print(f"{ch} ", end="")
    print()

    for i in range(m + 1):
        if i == 0:
            print("∅ ", end="")
        else:
            print(f"{s1[i-1]} ", end="")
        for j in range(n + 1):
            print(f"{dp[i][j]} ", end="")
        print()


def apply_operations(s1: str, operations: List[EditOperation]) -> str:
    """Apply edit operations to transform s1 into s2."""
    result = list(s1)
    offset = 0  # Track position shifts due to insertions/deletions

    for op in operations:
        pos = op.position + offset

        if op.op == Operation.INSERT:
            result.insert(pos, op.char_to)
            offset += 1
        elif op.op == Operation.DELETE:
            if 0 <= pos < len(result):
                result.pop(pos)
                offset -= 1
        elif op.op == Operation.SUBSTITUTE:
            if 0 <= pos < len(result):
                result[pos] = op.char_to
        # MATCH does nothing

    return ''.join(result)


def main() -> None:
    print("=" * 60)
    print("EDIT DISTANCE (LEVENSHTEIN DISTANCE)")
    print("=" * 60)

    # Example 1: Basic strings
    print("\n--- Example 1: Basic Edit Distance ---")
    s1, s2 = "kitten", "sitting"
    dist1, dp1 = levenshtein_distance(s1, s2)
    ops1 = reconstruct_operations(s1, s2, dp1)

    print(f"s1 = '{s1}'")
    print(f"s2 = '{s2}'")
    print(f"Distance: {dist1}")
    print("Operations:")
    for op in ops1:
        if op.op == Operation.MATCH:
            print(f"  Match '{op.char_from}' at pos {op.position}")
        elif op.op == Operation.SUBSTITUTE:
            print(f"  Substitute '{op.char_from}' -> '{op.char_to}' at pos {op.position}")
        elif op.op == Operation.INSERT:
            print(f"  Insert '{op.char_to}' at pos {op.position}")
        elif op.op == Operation.DELETE:
            print(f"  Delete '{op.char_from}' at pos {op.position}")

    # Verify transformation
    transformed = apply_operations(s1, ops1)
    print(f"\nTransformed: '{transformed}' (matches s2: {transformed == s2})")

    print_dp_table(s1, s2, dp1)

    # Example 2: Space optimized
    print("\n--- Example 2: Space Optimized ---")
    s3, s4 = "Saturday", "Sunday"
    full_dist, _ = levenshtein_distance(s3, s4)
    opt_dist = levenshtein_distance_optimized(s3, s4)
    print(f"'{s3}' -> '{s4}'")
    print(f"Full DP: {full_dist}, Optimized: {opt_dist}, Match: {full_dist == opt_dist}")

    # Example 3: Damerau-Levenshtein (transpositions)
    print("\n--- Example 3: Damerau-Levenshtein (Transpositions) ---")
    transposition_pairs = [
        ("CA", "ABC"),      # Transpose C,A
        ("kitten", "kiten"),  # Missing t
        ("abcd", "acbd"),   # Transpose b,c
    ]

    for a, b in transposition_pairs:
        lev = levenshtein_distance_optimized(a, b)
        dam = damerau_levenshtein(a, b)
        print(f"'{a}' -> '{b}': Levenshtein={lev}, Damerau-Levenshtein={dam}")

    # Example 4: Weighted edit distance
    print("\n--- Example 4: Weighted Edit Distance ---")
    s5, s6 = "algorithm", "altruistic"

    # Standard
    std_dist = weighted_edit_distance(s5, s6, 1, 1, 1)
    # Substitution more expensive
    sub_heavy = weighted_edit_distance(s5, s6, 1, 1, 2)
    # Insertion cheaper (e.g., for autocorrect)
    ins_cheap = weighted_edit_distance(s5, s6, 0.5, 1, 1)

    print(f"'{s5}' -> '{s6}'")
    print(f"  Standard (1,1,1): {std_dist}")
    print(f"  Sub heavy (1,1,2): {sub_heavy}")
    print(f"  Ins cheap (0.5,1,1): {ins_cheap}")

    # Example 5: Autocorrect simulation
    print("\n--- Example 5: Simple Autocorrect ---")
    dictionary = [
        "hello", "world", "python", "programming",
        "algorithm", "distance", "edit", "string",
        "computer", "science", "machine", "learning"
    ]

    misspelled = ["helo", "wrld", "pyton", "algoritm", "distnce", "progaming"]

    print("Misspelled -> Corrections (top 3):")
    for word in misspelled:
        distances = [(d, dict_word) for dict_word in dictionary
                     for d in [levenshtein_distance_optimized(word, dict_word)]]
        distances.sort()
        top3 = distances[:3]
        print(f"  '{word}' -> {[(w, d) for d, w in top3]}")

    # Example 6: DNA sequence comparison
    print("\n--- Example 6: DNA Sequences ---")
    dna1 = "ACGTACGTACGT"
    dna2 = "ACGTACGTACGA"  # One substitution at end

    dist_dna, dp_dna = levenshtein_distance(dna1, dna2)
    ops_dna = reconstruct_operations(dna1, dna2, dp_dna)

    print(f"DNA1: {dna1}")
    print(f"DNA2: {dna2}")
    print(f"Distance: {dist_dna}")
    print("Differences:")
    for op in ops_dna:
        if op.op != Operation.MATCH:
            print(f"  {op.op.value.upper()} at position {op.position}: "
                  f"'{op.char_from}' -> '{op.char_to}'")

    # Example 7: Interactive
    print("\n--- Interactive Mode ---")
    print("Enter two strings to compute edit distance (or press Enter to skip):")
    try:
        str1 = input("String 1: ").strip()
        if str1:
            str2 = input("String 2: ").strip()

            dist, dp = levenshtein_distance(str1, str2)
            ops = reconstruct_operations(str1, str2, dp)

            print(f"\nDistance: {dist}")
            print("Operations:")
            for op in ops:
                if op.op != Operation.MATCH:
                    print(f"  {op.op.value}: '{op.char_from}' -> '{op.char_to}' at {op.position}")

            if len(str1) <= 15 and len(str2) <= 15:
                print_dp_table(str1, str2, dp)
    except (KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()