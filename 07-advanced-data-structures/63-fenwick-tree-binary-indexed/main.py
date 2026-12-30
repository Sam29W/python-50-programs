"""
Fenwick Tree (Binary Indexed Tree) - Range Queries and Updates

A Fenwick tree is a compact data structure for prefix sums with
point updates and range queries. Simpler and faster than segment tree.
"""

from typing import List, Callable, Optional
from dataclasses import dataclass


class FenwickTree:
    """
    Fenwick Tree (Binary Indexed Tree) for prefix sums.

    Supports:
    - Point update: add value to index
    - Prefix query: sum of [0, index]
    - Range query: sum of [left, right]
    - Lower bound: find smallest index with prefix sum >= target
    """

    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)  # 1-indexed

    @classmethod
    def from_array(cls, arr: List[int]) -> 'FenwickTree':
        """Build Fenwick tree from array in O(n)."""
        n = len(arr)
        ft = cls(n)
        for i in range(n):
            ft.tree[i + 1] = arr[i]

        for i in range(1, n + 1):
            j = i + (i & -i)
            if j <= n:
                ft.tree[j] += ft.tree[i]

        return ft

    def add(self, index: int, delta: int) -> None:
        """Add delta to element at index (0-indexed)."""
        i = index + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def set(self, index: int, value: int) -> None:
        """Set element at index to value."""
        current = self.range_sum(index, index)
        self.add(index, value - current)

    def prefix_sum(self, index: int) -> int:
        """Sum of elements [0, index] (inclusive)."""
        i = index + 1
        result = 0
        while i > 0:
            result += self.tree[i]
            i -= i & -i
        return result

    def range_sum(self, left: int, right: int) -> int:
        """Sum of elements [left, right] (inclusive)."""
        if left == 0:
            return self.prefix_sum(right)
        return self.prefix_sum(right) - self.prefix_sum(left - 1)

    def find_prefix(self, target: int) -> Optional[int]:
        """
        Find smallest index such that prefix_sum(index) >= target.
        Returns None if target > total sum.
        """
        if target <= 0:
            return 0

        index = 0
        bit = 1 << (self.n.bit_length() - 1)

        while bit > 0:
            next_index = index + bit
            if next_index <= self.n and self.tree[next_index] < target:
                target -= self.tree[next_index]
                index = next_index
            bit >>= 1

        if index >= self.n:
            return None
        return index  # 0-indexed

    def find_kth(self, k: int) -> Optional[int]:
        """Find index of k-th element (1-indexed)."""
        return self.find_prefix(k)

    def __len__(self) -> int:
        return self.n

    def __getitem__(self, index: int) -> int:
        return self.range_sum(index, index)

    def __setitem__(self, index: int, value: int) -> None:
        self.set(index, value)


class FenwickTree2D:
    """2D Fenwick Tree for matrix range sum queries."""

    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols
        self.tree = [[0] * (cols + 1) for _ in range(rows + 1)]

    @classmethod
    def from_matrix(cls, matrix: List[List[int]]) -> 'FenwickTree2D':
        rows = len(matrix)
        cols = len(matrix[0]) if rows > 0 else 0
        ft = cls(rows, cols)

        for i in range(rows):
            for j in range(cols):
                ft.add(i, j, matrix[i][j])

        return ft

    def add(self, row: int, col: int, delta: int) -> None:
        i = row + 1
        while i <= self.rows:
            j = col + 1
            while j <= self.cols:
                self.tree[i][j] += delta
                j += j & -j
            i += i & -i

    def prefix_sum(self, row: int, col: int) -> int:
        """Sum of rectangle [0,0] to [row,col] inclusive."""
        result = 0
        i = row + 1
        while i > 0:
            j = col + 1
            while j > 0:
                result += self.tree[i][j]
                j -= j & -j
            i -= i & -i
        return result

    def range_sum(self, r1: int, c1: int, r2: int, c2: int) -> int:
        """Sum of rectangle [r1,c1] to [r2,c2] inclusive."""
        result = self.prefix_sum(r2, c2)
        if r1 > 0:
            result -= self.prefix_sum(r1 - 1, c2)
        if c1 > 0:
            result -= self.prefix_sum(r2, c1 - 1)
        if r1 > 0 and c1 > 0:
            result += self.prefix_sum(r1 - 1, c1 - 1)
        return result


class FenwickTreeRange:
    """
    Fenwick tree supporting range add and range sum.
    Uses two BITs: B1 for prefix sums, B2 for linear coefficients.
    """

    def __init__(self, n: int):
        self.n = n
        self.b1 = FenwickTree(n)
        self.b2 = FenwickTree(n)

    @classmethod
    def from_array(cls, arr: List[int]) -> 'FenwickTreeRange':
        n = len(arr)
        ft = cls(n)
        for i, val in enumerate(arr):
            ft.range_add(i, i, val)
        return ft

    def _prefix_sum(self, index: int) -> int:
        return self.b1.prefix_sum(index) * (index + 1) - self.b2.prefix_sum(index)

    def range_add(self, left: int, right: int, delta: int) -> None:
        """Add delta to all elements in [left, right]."""
        self.b1.add(left, delta)
        if right + 1 < self.n:
            self.b1.add(right + 1, -delta)

        self.b2.add(left, delta * left)
        if right + 1 < self.n:
            self.b2.add(right + 1, -delta * (right + 1))

    def range_sum(self, left: int, right: int) -> int:
        """Sum of elements in [left, right]."""
        if left == 0:
            return self._prefix_sum(right)
        return self._prefix_sum(right) - self._prefix_sum(left - 1)

    def point_query(self, index: int) -> int:
        """Get value at single index."""
        return self.range_sum(index, index)


class FenwickTreeMultiset:
    """
    Fenwick tree as a multiset for order statistics.
    Supports insert, delete, count, find_kth, find_by_order.
    """

    def __init__(self, max_value: int):
        self.max_value = max_value
        self.tree = FenwickTree(max_value + 1)
        self.size = 0

    def insert(self, value: int) -> None:
        if 0 <= value <= self.max_value:
            self.tree.add(value, 1)
            self.size += 1

    def delete(self, value: int) -> bool:
        if 0 <= value <= self.max_value and self.count(value) > 0:
            self.tree.add(value, -1)
            self.size -= 1
            return True
        return False

    def count(self, value: int) -> int:
        return self.tree.range_sum(value, value)

    def count_less(self, value: int) -> int:
        if value <= 0:
            return 0
        return self.tree.prefix_sum(value - 1)

    def count_less_equal(self, value: int) -> int:
        return self.tree.prefix_sum(value)

    def find_kth(self, k: int) -> Optional[int]:
        """Find k-th smallest element (1-indexed)."""
        if k <= 0 or k > self.size:
            return None
        return self.tree.find_kth(k)

    def find_by_order(self, order: int) -> Optional[int]:
        """Find element with given order (0-indexed)."""
        return self.find_kth(order + 1)

    def lower_bound(self, value: int) -> Optional[int]:
        """Find smallest element >= value."""
        count_before = self.count_less(value)
        if count_before == self.size:
            return None
        return self.find_kth(count_before + 1)

    def upper_bound(self, value: int) -> Optional[int]:
        """Find smallest element > value."""
        count_before = self.count_less_equal(value)
        if count_before == self.size:
            return None
        return self.find_kth(count_before + 1)

    def __len__(self) -> int:
        return self.size


def main() -> None:
    print("=" * 60)
    print("FENWICK TREE (BINARY INDEXED TREE)")
    print("=" * 60)

    # Example 1: Basic operations
    print("\n--- Example 1: Basic Fenwick Tree ---")
    arr1 = [3, 2, -1, 6, 5, 4, 1, 2]
    ft1 = FenwickTree.from_array(arr1)

    print(f"Array: {arr1}")
    print(f"Prefix sums:")
    for i in range(len(arr1)):
        print(f"  [0,{i}] = {ft1.prefix_sum(i)}")

    print(f"Range sum [2,5]: {ft1.range_sum(2, 5)}")  # -1+6+5+4 = 14
    print(f"Range sum [0,7]: {ft1.range_sum(0, 7)}")  # 22

    ft1.add(2, 10)  # arr[2] = -1 + 10 = 9
    print(f"After add(2, 10): range [2,5] = {ft1.range_sum(2, 5)}")  # 9+6+5+4 = 24

    # Example 2: Find prefix / k-th element
    print("\n--- Example 2: Find Prefix / K-th ---")
    arr2 = [1, 3, 2, 5, 4, 6, 2, 1]
    ft2 = FenwickTree.from_array(arr2)

    print(f"Array: {arr2}")
    print(f"Prefix sums: {[ft2.prefix_sum(i) for i in range(len(arr2))]}")

    # Find first prefix >= 10
    idx = ft2.find_prefix(10)
    print(f"First prefix >= 10: index {idx} (sum = {ft2.prefix_sum(idx)})")

    # Find 5th element
    idx = ft2.find_kth(5)
    print(f"5th element: index {idx} (value = {arr2[idx]})")

    # Example 3: 2D Fenwick Tree
    print("\n--- Example 3: 2D Fenwick Tree ---")
    matrix = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ]

    ft2d = FenwickTree2D.from_matrix(matrix)

    print("Matrix:")
    for row in matrix:
        print(f"  {row}")

    print(f"Sum [0:2, 0:3] = {ft2d.range_sum(0, 0, 1, 2)}")  # 1+2+3+5+6+7 = 24
    print(f"Sum [1:3, 1:4] = {ft2d.range_sum(1, 1, 2, 3)}")  # 6+7+8+10+11+12 = 54
    print(f"Sum [0:3, 0:3] = {ft2d.range_sum(0, 0, 3, 3)}")  # All = 136

    ft2d.add(1, 1, 100)  # matrix[1][1] += 100
    print(f"After add(1, 1, 100): Sum [0:1, 0:1] = {ft2d.range_sum(0, 0, 1, 1)}")  # 1+2+5+106 = 114

    # Example 4: Range add, range sum
    print("\n--- Example 4: Range Add / Range Sum ---")
    arr3 = [1, 2, 3, 4, 5]
    ftr = FenwickTreeRange.from_array(arr3)

    print(f"Initial: {arr3}")
    print(f"Sum [1,3]: {ftr.range_sum(1, 3)}")  # 2+3+4 = 9

    ftr.range_add(1, 3, 10)  # Add 10 to indices 1,2,3
    print(f"After range_add(1, 3, 10):")
    print(f"  Array: {[ftr.point_query(i) for i in range(5)]}")
    print(f"  Sum [1,3]: {ftr.range_sum(1, 3)}")  # 12+13+14 = 39

    ftr.range_add(0, 4, 5)  # Add 5 to all
    print(f"After range_add(0, 4, 5):")
    print(f"  Array: {[ftr.point_query(i) for i in range(5)]}")
    print(f"  Sum [0,4]: {ftr.range_sum(0, 4)}")  # 70

    # Example 5: Multiset / Order Statistics
    print("\n--- Example 5: Fenwick Tree as Multiset ---")
    multiset = FenwickTreeMultiset(100)

    # Insert elements
    elements = [5, 3, 8, 3, 10, 1, 5, 5, 7, 2]
    for e in elements:
        multiset.insert(e)

    print(f"Inserted: {elements}")
    print(f"Size: {len(multiset)}")
    print(f"Count of 3: {multiset.count(3)}")
    print(f"Count of 5: {multiset.count(5)}")
    print(f"Count less than 5: {multiset.count_less(5)}")
    print(f"Count <= 5: {multiset.count_less_equal(5)}")

    print("Sorted elements:", end=" ")
    for i in range(1, len(multiset) + 1):
        print(multiset.find_kth(i), end=" ")
    print()

    # Find k-th smallest
    for k in [1, 3, 5, 8]:
        val = multiset.find_kth(k)
        print(f"  {k}-th smallest: {val}")

    # Lower/upper bound
    print(f"Lower bound of 4: {multiset.lower_bound(4)}")
    print(f"Upper bound of 5: {multiset.upper_bound(5)}")
    print(f"Lower bound of 10: {multiset.lower_bound(10)}")
    print(f"Upper bound of 10: {multiset.upper_bound(10)}")

    # Delete
    multiset.delete(5)
    multiset.delete(5)
    print(f"After deleting two 5s: size = {len(multiset)}")
    print(f"Count of 5: {multiset.count(5)}")

    # Example 6: Inversion count
    print("\n--- Example 6: Counting Inversions ---")
    arr4 = [3, 1, 4, 2, 5]
    # Coordinate compression for large values
    sorted_unique = sorted(set(arr4))
    compressed = {v: i for i, v in enumerate(sorted_unique)}

    ft_inv = FenwickTree(len(sorted_unique))
    inversions = 0

    for i, val in enumerate(arr4):
        idx = compressed[val]
        # Count elements greater than val seen so far
        greater = ft_inv.range_sum(idx + 1, len(sorted_unique) - 1)
        inversions += greater
        ft_inv.add(idx, 1)

    print(f"Array: {arr4}")
    print(f"Inversions: {inversions}")

    # Example 7: Interactive
    print("\n--- Interactive Mode ---")
    print("Create your own Fenwick tree (or press Enter to skip):")
    try:
        n = input("Array size: ").strip()
        if n:
            n = int(n)
            arr = list(map(int, input(f"Enter {n} integers: ").split()))
            if len(arr) != n:
                arr = arr[:n] + [0] * (n - len(arr))

            ft = FenwickTree.from_array(arr)

            while True:
                print("\nCommands:")
                print("  p i - prefix sum [0,i]")
                print("  r l r - range sum [l,r]")
                print("  a i d - add d to index i")
                print("  f t - find first prefix >= t")
                print("  k k - find k-th element")
                print("  s - show array")
                print("  x - exit")
                cmd = input("> ").strip().split()

                if not cmd:
                    continue
                if cmd[0] == 'p':
                    i = int(cmd[1])
                    print(f"Prefix sum [0,{i}]: {ft.prefix_sum(i)}")
                elif cmd[0] == 'r':
                    l, r = int(cmd[1]), int(cmd[2])
                    print(f"Range sum [{l},{r}]: {ft.range_sum(l, r)}")
                elif cmd[0] == 'a':
                    i, d = int(cmd[1]), int(cmd[2])
                    ft.add(i, d)
                    print("Updated")
                elif cmd[0] == 'f':
                    t = int(cmd[1])
                    idx = ft.find_prefix(t)
                    if idx is not None:
                        print(f"First prefix >= {t}: index {idx}, sum = {ft.prefix_sum(idx)}")
                    else:
                        print(f"No prefix >= {t}")
                elif cmd[0] == 'k':
                    k = int(cmd[1])
                    idx = ft.find_kth(k)
                    if idx is not None:
                        print(f"{k}-th element: index {idx}, value = {arr[idx] if idx < len(arr) else 'N/A'}")
                    else:
                        print(f"No {k}-th element")
                elif cmd[0] == 's':
                    print([ft.range_sum(i, i) for i in range(n)])
                elif cmd[0] == 'x':
                    break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()