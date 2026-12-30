"""
Suffix Array Construction - Multiple Algorithms

A suffix array is a sorted array of all suffixes of a string.
Used for fast string matching, LCP computation, and more.
"""

from typing import List, Tuple, Optional
from dataclasses import dataclass
import sys


@dataclass
class SuffixArrayResult:
    """Result of suffix array construction."""
    sa: List[int]          # Suffix array (starting positions)
    rank: List[int]        # Rank of each suffix (inverse SA)
    lcp: List[int]         # Longest Common Prefix array
    string: str


def build_suffix_array_naive(s: str) -> List[int]:
    """
    Naive O(n² log n) suffix array construction.
    Sort all suffixes directly.
    """
    n = len(s)
    suffixes = [(s[i:], i) for i in range(n)]
    suffixes.sort(key=lambda x: x[0])
    return [pos for _, pos in suffixes]


def build_suffix_array_doubling(s: str) -> Tuple[List[int], List[int]]:
    """
    Prefix-doubling algorithm (O(n log n)).

    Iteratively sort by first 1, 2, 4, 8... characters using ranks.
    """
    n = len(s)
    if n == 0:
        return [], []

    # Initial ranks: character values
    k = 1
    sa = list(range(n))
    rank = [ord(c) for c in s]
    tmp = [0] * n

    while True:
        # Sort by (rank[i], rank[i+k])
        sa.sort(key=lambda x: (rank[x], rank[x + k] if x + k < n else -1))

        # Recompute ranks
        tmp[sa[0]] = 0
        for i in range(1, n):
            prev, curr = sa[i - 1], sa[i]
            prev_rank = (rank[prev], rank[prev + k] if prev + k < n else -1)
            curr_rank = (rank[curr], rank[curr + k] if curr + k < n else -1)
            tmp[curr] = tmp[prev] + (1 if prev_rank != curr_rank else 0)

        rank, tmp = tmp, rank

        if rank[sa[-1]] == n - 1:
            break

        k <<= 1

    return sa, rank


def build_suffix_array_sa_is(s: str) -> List[int]:
    """
    SA-IS algorithm (O(n)) - Induced Sorting.
    Linear time suffix array construction.
    """
    if not s:
        return []

    # Convert to integer array with sentinel
    n = len(s)
    s_int = [ord(c) for c in s] + [0]  # 0 is sentinel (smallest)
    n += 1

    # Classify S-type and L-type suffixes
    is_s = [False] * n
    is_s[-1] = True  # Sentinel is S-type
    for i in range(n - 2, -1, -1):
        if s_int[i] < s_int[i + 1]:
            is_s[i] = True
        elif s_int[i] == s_int[i + 1]:
            is_s[i] = is_s[i + 1]

    def is_lms(i: int) -> bool:
        return i > 0 and is_s[i] and not is_s[i - 1]

    def get_buckets(s_arr: List[int], is_s_arr: List[bool], end: bool = True) -> List[int]:
        """Get bucket boundaries for each character."""
        alphabet = max(s_arr) + 1
        buckets = [0] * alphabet
        for c in s_arr:
            buckets[c] += 1

        sum_ = 0
        for i in range(alphabet):
            sum_ += buckets[i]
            buckets[i] = sum_ if end else sum_ - buckets[i]
        return buckets

    def induce_sa(lms: List[int]) -> List[int]:
        sa = [-1] * n
        buckets = get_buckets(s_int, is_s, end=True)

        # Place LMS suffixes
        for i in reversed(lms):
            c = s_int[i]
            buckets[c] -= 1
            sa[buckets[c]] = i

        # Induce L-type
        buckets = get_buckets(s_int, is_s, end=False)
        for i in range(n):
            if sa[i] >= 0:
                j = sa[i] - 1
                if j >= 0 and not is_s[j]:
                    c = s_int[j]
                    sa[buckets[c]] = j
                    buckets[c] += 1

        # Induce S-type
        buckets = get_buckets(s_int, is_s, end=True)
        for i in range(n - 1, -1, -1):
            if sa[i] >= 0:
                j = sa[i] - 1
                if j >= 0 and is_s[j]:
                    c = s_int[j]
                    buckets[c] -= 1
                    sa[buckets[c]] = j

        return sa

    # Find LMS positions
    lms = [i for i in range(1, n) if is_lms(i)]

    # Initial induced sorting
    sa = induce_sa(lms)

    # Compact LMS positions in SA
    lms_sa = [x for x in sa if is_lms(x)]

    # Name LMS substrings
    name = [-1] * n
    name[lms_sa[0]] = 0
    name_count = 1
    prev = -1
    for i in range(1, len(lms_sa)):
        diff = False
        curr = lms_sa[i]
        for d in range(n):
            if s_int[prev + d] != s_int[curr + d] or is_s[prev + d] != is_s[curr + d]:
                diff = True
                break
            if d > 0 and is_lms(prev + d):
                break
        if diff:
            name_count += 1
        name[curr] = name_count - 1
        prev = curr

    # Recursively solve reduced problem
    if name_count < len(lms):
        # Build reduced string
        s_reduced = [name[i] for i in lms if name[i] >= 0]
        sa_reduced = build_suffix_array_sa_is(''.join(chr(c + 1) for c in s_reduced))
        # Map back to original LMS
        lms_sa = [lms[sa_reduced[i]] for i in range(len(sa_reduced))]

    # Final induced sorting with sorted LMS
    sa = induce_sa(lms_sa)

    # Remove sentinel
    return sa[1:]


def compute_lcp(s: str, sa: List[int], rank: List[int]) -> List[int]:
    """
    Kasai's algorithm for LCP array (O(n)).
    LCP[i] = longest common prefix of suffixes sa[i] and sa[i-1].
    """
    n = len(s)
    lcp = [0] * n
    h = 0

    for i in range(n):
        if rank[i] > 0:
            j = sa[rank[i] - 1]
            while i + h < n and j + h < n and s[i + h] == s[j + h]:
                h += 1
            lcp[rank[i]] = h
            if h > 0:
                h -= 1

    return lcp


def search_pattern(s: str, sa: List[int], pattern: str) -> List[int]:
    """
    Binary search on suffix array for pattern matching.
    Returns all starting positions of pattern in s.
    """
    n = len(s)
    m = len(pattern)

    # Find leftmost occurrence
    left, right = 0, n
    while left < right:
        mid = (left + right) // 2
        if s[sa[mid]:sa[mid] + m] < pattern:
            left = mid + 1
        else:
            right = mid
    first = left

    # Find rightmost occurrence
    left, right = 0, n
    while left < right:
        mid = (left + right) // 2
        if s[sa[mid]:sa[mid] + m] <= pattern:
            left = mid + 1
        else:
            right = mid
    last = left

    if first < n and s[sa[first]:sa[first] + m] == pattern:
        return sorted(sa[first:last])
    return []


def print_suffix_array(s: str, sa: List[int], lcp: List[int] = None, limit: int = 20) -> None:
    """Print suffix array nicely."""
    n = len(s)
    print(f"String: '{s}' (length {n})")
    print(f"{'Rank':>5} {'SA':>5} {'Suffix':<30} {'LCP'}")
    print("-" * 60)

    for i in range(min(n, limit)):
        pos = sa[i]
        suffix = s[pos:pos+30]
        lcp_val = lcp[i] if lcp and i < len(lcp) else 0
        print(f"{i:>5} {pos:>5} {suffix:<30} {lcp_val}")

    if n > limit:
        print(f"... ({n - limit} more)")


def longest_repeated_substring(s: str, sa: List[int], lcp: List[int]) -> Tuple[str, int]:
    """Find longest repeated substring using LCP array."""
    max_lcp = max(lcp)
    if max_lcp == 0:
        return "", 0

    idx = lcp.index(max_lcp)
    start = sa[idx]
    return s[start:start + max_lcp], max_lcp


def longest_common_substring(s1: str, s2: str) -> str:
    """Find longest common substring using suffix array on concatenated string."""
    combined = s1 + '#' + s2 + '$'
    sa = build_suffix_array_doubling(combined)[0]
    rank = [0] * len(combined)
    for i, pos in enumerate(sa):
        rank[pos] = i
    lcp = compute_lcp(combined, sa, rank)

    max_lcp = 0
    best_pos = 0

    for i in range(1, len(lcp)):
        # Check if suffixes come from different original strings
        pos1, pos2 = sa[i - 1], sa[i]
        from_s1 = (pos1 < len(s1)) != (pos2 < len(s1))
        if from_s1 and lcp[i] > max_lcp:
            max_lcp = lcp[i]
            best_pos = sa[i]

    return combined[best_pos:best_pos + max_lcp]


def main() -> None:
    print("=" * 60)
    print("SUFFIX ARRAY CONSTRUCTION")
    print("=" * 60)

    # Example 1: Basic string
    print("\n--- Example 1: Basic Suffix Array ---")
    s1 = "banana"
    sa1, rank1 = build_suffix_array_doubling(s1)
    lcp1 = compute_lcp(s1, sa1, rank1)
    print_suffix_array(s1, sa1, lcp1)

    # Longest repeated substring
    lrs, length = longest_repeated_substring(s1, sa1, lcp1)
    print(f"\nLongest repeated substring: '{lrs}' (length {length})")

    # Example 2: Search pattern
    print("\n--- Example 2: Pattern Search ---")
    s2 = "mississippi"
    sa2, rank2 = build_suffix_array_doubling(s2)
    lcp2 = compute_lcp(s2, sa2, rank2)

    patterns = ["issi", "si", "ppi", "miss", "xyz"]
    for pat in patterns:
        matches = search_pattern(s2, sa2, pat)
        print(f"  Pattern '{pat}': found at {matches}")

    # Example 3: Longest common substring
    print("\n--- Example 3: Longest Common Substring ---")
    str1 = "abcdefgh"
    str2 = "xyzabcpqr"
    lcs = longest_common_substring(str1, str2)
    print(f"String 1: {str1}")
    print(f"String 2: {str2}")
    print(f"LCS: '{lcs}'")

    # Example 4: Algorithm comparison
    print("\n--- Example 4: Algorithm Comparison ---")
    test_strings = [
        "banana",
        "mississippi",
        "abracadabra",
        "aaaaabaaaaabaaaaa",
        "".join(chr(ord('a') + i % 26) for i in range(100)),  # 100 chars
    ]

    import time
    for test_s in test_strings:
        print(f"\nString: '{test_s[:20]}{'...' if len(test_s) > 20 else ''}' (len={len(test_s)})")

        # Naive
        start = time.perf_counter()
        sa_naive = build_suffix_array_naive(test_s)
        t1 = time.perf_counter() - start

        # Doubling
        start = time.perf_counter()
        sa_doubling, _ = build_suffix_array_doubling(test_s)
        t2 = time.perf_counter() - start

        # SA-IS
        start = time.perf_counter()
        sa_sais = build_suffix_array_sa_is(test_s)
        t3 = time.perf_counter() - start

        print(f"  Naive:     {t1*1000:.3f} ms")
        print(f"  Doubling:  {t2*1000:.3f} ms")
        print(f"  SA-IS:     {t3*1000:.3f} ms")
        print(f"  All match: {sa_naive == sa_doubling == sa_sais}")

    # Example 5: Burrows-Wheeler Transform (BWT)
    print("\n--- Example 5: Burrows-Wheeler Transform ---")
    s5 = "banana"
    sa5, _ = build_suffix_array_doubling(s5)
    bwt = ''.join(s5[(i - 1) % len(s5)] for i in sa5)
    print(f"String: {s5}")
    print(f"SA: {sa5}")
    print(f"BWT: {bwt}")

    # Inverse BWT
    def inverse_bwt(bwt_str: str) -> str:
        n = len(bwt_str)
        # Count occurrences
        counts = {}
        for c in bwt_str:
            counts[c] = counts.get(c, 0) + 1

        # Compute first column
        chars = sorted(counts.keys())
        first = []
        for c in chars:
            first.extend([c] * counts[c])

        # LF-mapping
        # Build rank array
        rank = [0] * n
        seen = {}
        for i, c in enumerate(bwt_str):
            seen[c] = seen.get(c, 0) + 1
            rank[i] = seen[c]

        # Reconstruct
        result = []
        idx = 0  # Start at row with sentinel (first row usually)
        for _ in range(n):
            c = first[idx]
            result.append(c)
            # Find position in last column
            count = 0
            for j, d in enumerate(bwt_str):
                if d == c:
                    count += 1
                    if count == rank[idx]:
                        idx = j
                        break

        return ''.join(result)

    original = inverse_bwt(bwt)
    print(f"Inverse BWT: {original}")
    print(f"Matches: {original == s5}")

    # Example 6: Interactive
    print("\n--- Interactive Mode ---")
    print("Enter a string to build suffix array (or press Enter to skip):")
    try:
        s = input("String: ").strip()
        if s:
            sa, rank = build_suffix_array_doubling(s)
            lcp = compute_lcp(s, sa, rank)

            print_suffix_array(s, sa, lcp)

            # Search
            pat = input("Pattern to search (optional): ").strip()
            if pat:
                matches = search_pattern(s, sa, pat)
                print(f"Pattern '{pat}' found at: {matches}")

            # Longest repeated
            lrs, length = longest_repeated_substring(s, sa, lcp)
            if length > 0:
                print(f"Longest repeated substring: '{lrs}' (length {length})")
    except (KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()