"""
Segment Tree - Range Queries and Updates

A segment tree is a binary tree data structure for efficient range queries
and point/range updates on an array. Supports sum, min, max, gcd, etc.
"""

from typing import List, Callable, Optional, Tuple
from dataclasses import dataclass
import math


@dataclass
class SegmentTree:
    """
    Generic segment tree for any associative operation.

    Supports:
    - Point updates
    - Range queries
    - Range updates with lazy propagation (for sum)
    """
    n: int
    tree: List[int]
    identity: int
    operation: Callable[[int, int], int]

    @classmethod
    def from_array(
        cls,
        arr: List[int],
        operation: Callable[[int, int], int] = lambda a, b: a + b,
        identity: int = 0
    ) -> 'SegmentTree':
        """Build segment tree from array."""
        n = len(arr)
        size = 1
        while size < n:
            size <<= 1

        tree = [identity] * (2 * size)

        # Fill leaves
        for i in range(n):
            tree[size + i] = arr[i]

        # Build internal nodes
        for i in range(size - 1, 0, -1):
            tree[i] = operation(tree[2 * i], tree[2 * i + 1])

        return cls(n, tree, identity, operation)

    def _operation(self, a: int, b: int) -> int:
        return self.operation(a, b)

    def update(self, index: int, value: int) -> None:
        """Point update: set arr[index] = value."""
        pos = len(self.tree) // 2 + index
        self.tree[pos] = value
        pos //= 2
        while pos >= 1:
            self.tree[pos] = self._operation(self.tree[2 * pos], self.tree[2 * pos + 1])
            pos //= 2

    def query(self, left: int, right: int) -> int:
        """Range query: operation on arr[left:right] (exclusive right)."""
        left += len(self.tree) // 2
        right += len(self.tree) // 2
        result_left = self.identity
        result_right = self.identity

        while left < right:
            if left & 1:
                result_left = self._operation(result_left, self.tree[left])
                left += 1
            if right & 1:
                right -= 1
                result_right = self._operation(self.tree[right], result_right)
            left //= 2
            right //= 2

        return self._operation(result_left, result_right)

    def query_all(self) -> int:
        """Query entire array."""
        return self.tree[1]

    def find_first(self, predicate: Callable[[int], bool]) -> Optional[int]:
        """Find first index where predicate(prefix) is true."""
        if not predicate(self.tree[1]):
            return None

        pos = 1
        while pos < len(self.tree) // 2:
            if predicate(self.tree[2 * pos]):
                pos = 2 * pos
            else:
                pos = 2 * pos + 1
        return pos - len(self.tree) // 2

    def find_last(self, predicate: Callable[[int], bool]) -> Optional[int]:
        """Find last index where predicate(prefix) is true."""
        if not predicate(self.tree[1]):
            return None

        pos = 1
        while pos < len(self.tree) // 2:
            if predicate(self.tree[2 * pos + 1]):
                pos = 2 * pos + 1
            else:
                pos = 2 * pos
        return pos - len(self.tree) // 2


class LazySegmentTree:
    """
    Segment tree with lazy propagation for range updates.
    Supports range add and range sum query.
    """

    def __init__(self, arr: List[int]):
        self.n = len(arr)
        size = 1
        while size < self.n:
            size <<= 1
        self.size = size
        self.tree = [0] * (2 * size)
        self.lazy = [0] * (2 * size)

        # Build
        for i in range(self.n):
            self.tree[size + i] = arr[i]
        for i in range(size - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def _apply(self, pos: int, value: int, length: int) -> None:
        self.tree[pos] += value * length
        if pos < self.size:
            self.lazy[pos] += value

    def _push(self, pos: int, length: int) -> None:
        if self.lazy[pos] != 0:
            self._apply(2 * pos, self.lazy[pos], length // 2)
            self._apply(2 * pos + 1, self.lazy[pos], length // 2)
            self.lazy[pos] = 0

    def _pull(self, pos: int, length: int) -> None:
        self.tree[pos] = self.tree[2 * pos] + self.tree[2 * pos + 1]

    def range_add(self, left: int, right: int, value: int) -> None:
        """Add value to all elements in [left, right)."""
        def _range_add(l: int, r: int, val: int, pos: int, pos_l: int, pos_r: int) -> None:
            if l >= r:
                return
            if l == pos_l and r == pos_r:
                self._apply(pos, val, pos_r - pos_l)
                return

            mid = (pos_l + pos_r) // 2
            self._push(pos, pos_r - pos_l)

            if r <= mid:
                _range_add(l, r, val, 2 * pos, pos_l, mid)
            elif l >= mid:
                _range_add(l, r, val, 2 * pos + 1, mid, pos_r)
            else:
                _range_add(l, mid, val, 2 * pos, pos_l, mid)
                _range_add(mid, r, val, 2 * pos + 1, mid, pos_r)

            self._pull(pos, pos_r - pos_l)

        _range_add(left, right, value, 1, 0, self.size)

    def range_sum(self, left: int, right: int) -> int:
        """Sum of elements in [left, right)."""
        def _range_sum(l: int, r: int, pos: int, pos_l: int, pos_r: int) -> int:
            if l >= r:
                return 0
            if l == pos_l and r == pos_r:
                return self.tree[pos]

            mid = (pos_l + pos_r) // 2
            self._push(pos, pos_r - pos_l)

            if r <= mid:
                return _range_sum(l, r, 2 * pos, pos_l, mid)
            elif l >= mid:
                return _range_sum(l, r, 2 * pos + 1, mid, pos_r)
            else:
                return (_range_sum(l, mid, 2 * pos, pos_l, mid) +
                        _range_sum(mid, r, 2 * pos + 1, mid, pos_r))

        return _range_sum(left, right, 1, 0, self.size)

    def point_query(self, index: int) -> int:
        """Get value at single index."""
        return self.range_sum(index, index + 1)


class SegmentTree2D:
    """2D Segment Tree for matrix range queries."""

    def __init__(self, matrix: List[List[int]]):
        self.rows = len(matrix)
        self.cols = len(matrix[0]) if self.rows > 0 else 0

        self.row_size = 1
        while self.row_size < self.rows:
            self.row_size <<= 1
        self.col_size = 1
        while self.col_size < self.cols:
            self.col_size <<= 1

        self.tree = [[0] * (2 * self.col_size) for _ in range(2 * self.row_size)]

        # Build leaves
        for i in range(self.rows):
            for j in range(self.cols):
                self.tree[self.row_size + i][self.col_size + j] = matrix[i][j]

        # Build column trees for each row
        for i in range(self.row_size):
            for j in range(self.col_size - 1, 0, -1):
                self.tree[i][j] = self.tree[i][2 * j] + self.tree[i][2 * j + 1]

        # Build row trees
        for i in range(self.row_size - 1, 0, -1):
            for j in range(2 * self.col_size):
                self.tree[i][j] = self.tree[2 * i][j] + self.tree[2 * i + 1][j]

    def update(self, row: int, col: int, value: int) -> None:
        r = self.row_size + row
        c = self.col_size + col
        self.tree[r][c] = value

        # Update column tree
        c //= 2
        while c >= 1:
            self.tree[r][c] = self.tree[r][2 * c] + self.tree[r][2 * c + 1]
            c //= 2

        # Update row trees
        r //= 2
        while r >= 1:
            for j in range(2 * self.col_size):
                self.tree[r][j] = self.tree[2 * r][j] + self.tree[2 * r + 1][j]
            r //= 2

    def query(self, r1: int, c1: int, r2: int, c2: int) -> int:
        """Sum of submatrix [r1, r2) x [c1, c2)."""
        def query_cols(tree_row: List[int], c1: int, c2: int) -> int:
            c1 += self.col_size
            c2 += self.col_size
            res = 0
            while c1 < c2:
                if c1 & 1:
                    res += tree_row[c1]
                    c1 += 1
                if c2 & 1:
                    c2 -= 1
                    res += tree_row[c2]
                c1 //= 2
                c2 //= 2
            return res

        r1 += self.row_size
        r2 += self.row_size
        res = 0

        while r1 < r2:
            if r1 & 1:
                res += query_cols(self.tree[r1], c1, c2)
                r1 += 1
            if r2 & 1:
                r2 -= 1
                res += query_cols(self.tree[r2], c1, c2)
            r1 //= 2
            r2 //= 2

        return res


def main() -> None:
    print("=" * 60)
    print("SEGMENT TREE - RANGE QUERIES AND UPDATES")
    print("=" * 60)

    # Example 1: Basic segment tree (sum)
    print("\n--- Example 1: Basic Segment Tree (Sum) ---")
    arr1 = [1, 3, 5, 7, 9, 11, 13, 15]
    st1 = SegmentTree.from_array(arr1, lambda a, b: a + b, 0)

    print(f"Array: {arr1}")
    print(f"Sum [2, 6): {st1.query(2, 6)}")  # 5+7+9+11 = 32
    print(f"Sum [0, 8): {st1.query(0, 8)}")  # All = 64
    print(f"Sum [3, 4): {st1.query(3, 4)}")  # 7

    st1.update(3, 10)  # arr[3] = 10 (was 7)
    print(f"After update(3, 10): sum [2, 6) = {st1.query(2, 6)}")  # 5+10+9+11 = 35

    # Example 2: Min/Max segment tree
    print("\n--- Example 2: Min/Max Segment Tree ---")
    arr2 = [5, 2, 8, 1, 9, 3, 7, 4]
    st_min = SegmentTree.from_array(arr2, min, float('inf'))
    st_max = SegmentTree.from_array(arr2, max, float('-inf'))

    print(f"Array: {arr2}")
    print(f"Min [1, 6): {st_min.query(1, 6)}")  # min(2,8,1,9,3) = 1
    print(f"Max [1, 6): {st_max.query(1, 6)}")  # max(2,8,1,9,3) = 9

    # Example 3: GCD segment tree
    print("\n--- Example 3: GCD Segment Tree ---")
    from math import gcd
    arr3 = [12, 18, 24, 36, 48, 60]
    st_gcd = SegmentTree.from_array(arr3, gcd, 0)

    print(f"Array: {arr3}")
    print(f"GCD [0, 6): {st_gcd.query(0, 6)}")  # gcd(12,18,24,36,48,60) = 6
    print(f"GCD [1, 4): {st_gcd.query(1, 4)}")  # gcd(18,24,36) = 6

    # Example 4: Lazy segment tree (range add, range sum)
    print("\n--- Example 4: Lazy Segment Tree (Range Add) ---")
    arr4 = [1, 2, 3, 4, 5]
    lst = LazySegmentTree(arr4)

    print(f"Initial: {arr4}")
    print(f"Sum [1, 4): {lst.range_sum(1, 4)}")  # 2+3+4 = 9

    lst.range_add(1, 4, 10)  # Add 10 to indices 1,2,3
    print(f"After range_add(1, 4, 10):")
    print(f"  Sum [1, 4): {lst.range_sum(1, 4)}")  # 12+13+14 = 39
    print(f"  Point 0: {lst.point_query(0)}")  # 1
    print(f"  Point 2: {lst.point_query(2)}")  # 13

    lst.range_add(0, 5, 5)  # Add 5 to all
    print(f"After range_add(0, 5, 5):")
    print(f"  Sum [0, 5): {lst.range_sum(0, 5)}")  # 6+17+18+19+10 = 70

    # Example 5: 2D Segment Tree
    print("\n--- Example 5: 2D Segment Tree ---")
    matrix = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ]

    st2d = SegmentTree2D(matrix)

    print("Matrix:")
    for row in matrix:
        print(f"  {row}")

    print(f"Sum [0:2, 0:3) = {st2d.query(0, 0, 2, 3)}")  # 1+2+3+5+6+7 = 24
    print(f"Sum [1:3, 1:4) = {st2d.query(1, 1, 3, 4)}")  # 6+7+8+10+11+12 = 54
    print(f"Sum [0:4, 0:4) = {st2d.query(0, 0, 4, 4)}")  # All = 136

    st2d.update(1, 1, 100)  # matrix[1][1] = 100
    print(f"After update(1, 1, 100): Sum [0:2, 0:2) = {st2d.query(0, 0, 2, 2)}")  # 1+2+5+100 = 108

    # Example 6: Advanced queries (find first prefix sum >= k)
    print("\n--- Example 6: Find First Prefix Sum >= K ---")
    arr5 = [2, 4, 1, 3, 5, 2, 6, 1]
    st5 = SegmentTree.from_array(arr5, lambda a, b: a + b, 0)

    print(f"Array: {arr5}")
    print(f"Prefix sums: {[sum(arr5[:i+1]) for i in range(len(arr5))]}")

    # Find first index where prefix sum >= 10
    idx = st5.find_first(lambda x: x >= 10)
    print(f"First prefix >= 10: index {idx} (prefix sum = {sum(arr5[:idx+1])})")

    # Find first index where prefix sum >= 20
    idx = st5.find_first(lambda x: x >= 20)
    print(f"First prefix >= 20: index {idx} (prefix sum = {sum(arr5[:idx+1])})")

    # Example 7: Range minimum query with index
    print("\n--- Example 7: Range Min with Index ---")

    class MinIndexTree:
        def __init__(self, arr: List[int]):
            self.n = len(arr)
            size = 1
            while size < self.n:
                size <<= 1
            self.size = size
            self.tree = [(float('inf'), -1)] * (2 * size)

            for i, val in enumerate(arr):
                self.tree[size + i] = (val, i)
            for i in range(size - 1, 0, -1):
                self.tree[i] = min(self.tree[2 * i], self.tree[2 * i + 1])

        def query(self, l: int, r: int) -> Tuple[int, int]:
            l += self.size
            r += self.size
            res = (float('inf'), -1)
            while l < r:
                if l & 1:
                    res = min(res, self.tree[l])
                    l += 1
                if r & 1:
                    r -= 1
                    res = min(res, self.tree[r])
                l //= 2
                r //= 2
            return res

        def update(self, idx: int, val: int) -> None:
            pos = self.size + idx
            self.tree[pos] = (val, idx)
            pos //= 2
            while pos >= 1:
                self.tree[pos] = min(self.tree[2 * pos], self.tree[2 * pos + 1])
                pos //= 2

    arr6 = [5, 2, 8, 1, 9, 3, 7, 4]
    min_tree = MinIndexTree(arr6)

    print(f"Array: {arr6}")
    val, idx = min_tree.query(1, 6)
    print(f"Min in [1, 6): value={val}, index={idx}")

    min_tree.update(3, 0)  # arr[3] = 0
    val, idx = min_tree.query(0, 8)
    print(f"After update(3, 0): global min = {val} at index {idx}")

    # Example 8: Interactive
    print("\n--- Interactive Mode ---")
    print("Create your own segment tree (or press Enter to skip):")
    try:
        n = input("Array size: ").strip()
        if n:
            n = int(n)
            arr = list(map(int, input(f"Enter {n} integers: ").split()))
            if len(arr) != n:
                arr = arr[:n] + [0] * (n - len(arr))

            print("Operations:")
            print("  1. Sum")
            print("  2. Min")
            print("  3. Max")
            print("  4. GCD")
            print("  5. Lazy (range add)")
            choice = input("Choice (1-5): ").strip()

            if choice == "5":
                lst = LazySegmentTree(arr)
            else:
                ops = {
                    "1": (lambda a, b: a + b, 0),
                    "2": (min, float('inf')),
                    "3": (max, float('-inf')),
                    "4": (gcd, 0),
                }
                op, ident = ops.get(choice, ops["1"])
                st = SegmentTree.from_array(arr, op, ident)

            while True:
                print("\nCommands:")
                print("  q l r - query range [l, r)")
                print("  u i v - update index i to value v")
                if choice == "5":
                    print("  a l r v - add v to range [l, r)")
                print("  p - print all")
                print("  x - exit")
                cmd = input("> ").strip().split()

                if not cmd:
                    continue
                if cmd[0] == 'q':
                    l, r = int(cmd[1]), int(cmd[2])
                    if choice == "5":
                        print(f"Sum: {lst.range_sum(l, r)}")
                    else:
                        print(f"Result: {st.query(l, r)}")
                elif cmd[0] == 'u':
                    i, v = int(cmd[1]), int(cmd[2])
                    if choice == "5":
                        # Point update via range add
                        curr = lst.point_query(i)
                        lst.range_add(i, i+1, v - curr)
                    else:
                        st.update(i, v)
                    print("Updated")
                elif cmd[0] == 'a' and choice == "5":
                    l, r, v = int(cmd[1]), int(cmd[2]), int(cmd[3])
                    lst.range_add(l, r, v)
                    print("Range add done")
                elif cmd[0] == 'p':
                    if choice == "5":
                        print([lst.point_query(i) for i in range(n)])
                    else:
                        print([st.query(i, i+1) for i in range(n)])
                elif cmd[0] == 'x':
                    break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()