"""
0/1 Knapsack Problem - Dynamic Programming Solution

Given items with weights and values, find the maximum value that fits in a knapsack
of given capacity. Each item can be taken at most once (0/1).
"""

from typing import List, Tuple, Optional
from dataclasses import dataclass
import sys


@dataclass
class Item:
    """An item with weight and value."""
    name: str
    weight: int
    value: int

    def __str__(self):
        return f"{self.name} (w={self.weight}, v={self.value})"


@dataclass
class KnapsackResult:
    """Result of knapsack optimization."""
    max_value: int
    selected_items: List[Item]
    total_weight: int
    dp_table: List[List[int]]


def knapsack_01(items: List[Item], capacity: int) -> KnapsackResult:
    """
    Solve 0/1 Knapsack using dynamic programming.

    Time Complexity: O(n * W) where n = number of items, W = capacity
    Space Complexity: O(n * W) for full table, O(W) for optimized

    Args:
        items: List of items with weight and value
        capacity: Maximum weight capacity of knapsack

    Returns:
        KnapsackResult with max value and selected items
    """
    n = len(items)

    # DP table: dp[i][w] = max value using first i items with capacity w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Fill DP table
    for i in range(1, n + 1):
        item = items[i - 1]
        for w in range(capacity + 1):
            # Don't take item i
            dp[i][w] = dp[i - 1][w]

            # Take item i if it fits
            if item.weight <= w:
                value_with_item = dp[i - 1][w - item.weight] + item.value
                if value_with_item > dp[i][w]:
                    dp[i][w] = value_with_item

    # Reconstruct selected items
    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            # Item i was taken
            selected.append(items[i - 1])
            w -= items[i - 1].weight

    selected.reverse()
    total_weight = sum(item.weight for item in selected)

    return KnapsackResult(dp[n][capacity], selected, total_weight, dp)


def knapsack_01_optimized(items: List[Item], capacity: int) -> Tuple[int, List[Item]]:
    """
    Space-optimized 0/1 Knapsack using 1D array.

    Time Complexity: O(n * W)
    Space Complexity: O(W)

    Note: Can't easily reconstruct items with this version without extra tracking.
    """
    dp = [0] * (capacity + 1)

    # Track which items were taken for each weight (for reconstruction)
    # This uses O(n * W) space again, but shows the technique
    take = [[False] * (capacity + 1) for _ in range(len(items) + 1)]

    for i, item in enumerate(items, 1):
        # Iterate backwards to avoid using updated values in same iteration
        for w in range(capacity, item.weight - 1, -1):
            if dp[w - item.weight] + item.value > dp[w]:
                dp[w] = dp[w - item.weight] + item.value
                take[i][w] = True

    # Reconstruct
    selected = []
    w = capacity
    for i in range(len(items), 0, -1):
        if take[i][w]:
            selected.append(items[i - 1])
            w -= items[i - 1].weight

    selected.reverse()
    return dp[capacity], selected


def knapsack_unbounded(items: List[Item], capacity: int) -> Tuple[int, List[Item]]:
    """
    Unbounded Knapsack: each item can be taken unlimited times.

    Time Complexity: O(n * W)
    Space Complexity: O(W)
    """
    dp = [0] * (capacity + 1)
    take = [None] * (capacity + 1)  # Track which item was last added

    for w in range(1, capacity + 1):
        for i, item in enumerate(items):
            if item.weight <= w and dp[w - item.weight] + item.value > dp[w]:
                dp[w] = dp[w - item.weight] + item.value
                take[w] = i

    # Reconstruct
    selected = []
    w = capacity
    while w > 0 and take[w] is not None:
        item_idx = take[w]
        selected.append(items[item_idx])
        w -= items[item_idx].weight

    return dp[capacity], selected


def print_dp_table(dp: List[List[int]], items: List[Item], capacity: int) -> None:
    """Print DP table for visualization."""
    print("\nDP Table (rows = items, cols = capacity):")
    print("     ", end="")
    for w in range(capacity + 1):
        print(f"{w:4d}", end="")
    print()
    print("     " + "-" * (capacity + 1) * 4)

    for i in range(len(dp)):
        if i == 0:
            print("  ∅  |", end="")
        else:
            print(f" {items[i-1].name[:3]:3s}|", end="")
        for w in range(capacity + 1):
            print(f"{dp[i][w]:4d}", end="")
        print()


def main() -> None:
    print("=" * 60)
    print("0/1 KNAPSACK PROBLEM - DYNAMIC PROGRAMMING")
    print("=" * 60)

    # Example 1: Classic knapsack
    print("\n--- Example 1: Classic 0/1 Knapsack ---")
    items1 = [
        Item("Laptop", 3, 2000),
        Item("Camera", 2, 1500),
        Item("Phone", 1, 1000),
        Item("Watch", 1, 500),
        Item("Tablet", 2, 1200),
        Item("Headphones", 1, 300),
    ]
    capacity1 = 5

    print(f"Capacity: {capacity1}kg")
    print("Items:")
    for item in items1:
        print(f"  {item}")

    result1 = knapsack_01(items1, capacity1)

    print(f"\nOptimal Value: ${result1.max_value}")
    print(f"Total Weight: {result1.total_weight}kg / {capacity1}kg")
    print("Selected Items:")
    for item in result1.selected_items:
        print(f"  {item}")

    print_dp_table(result1.dp_table, items1, capacity1)

    # Example 2: Space-optimized version
    print("\n--- Example 2: Space-Optimized (1D Array) ---")
    items2 = [
        Item("Gold Bar", 5, 100),
        Item("Silver Bar", 3, 60),
        Item("Diamond", 1, 50),
        Item("Ruby", 2, 40),
        Item("Emerald", 2, 35),
    ]
    capacity2 = 8

    print(f"Capacity: {capacity2}")
    print("Items:")
    for item in items2:
        print(f"  {item}")

    max_val2, selected2 = knapsack_01_optimized(items2, capacity2)
    total_w2 = sum(item.weight for item in selected2)

    print(f"\nOptimal Value: {max_val2}")
    print(f"Total Weight: {total_w2}")
    print("Selected Items:")
    for item in selected2:
        print(f"  {item}")

    # Example 3: Unbounded knapsack
    print("\n--- Example 3: Unbounded Knapsack (Unlimited Items) ---")
    items3 = [
        Item("Small Box", 2, 10),
        Item("Medium Box", 3, 15),
        Item("Large Box", 5, 25),
    ]
    capacity3 = 10

    print(f"Capacity: {capacity3}")
    print("Items (unlimited quantity):")
    for item in items3:
        print(f"  {item}")

    max_val3, selected3 = knapsack_unbounded(items3, capacity3)
    total_w3 = sum(item.weight for item in selected3)

    print(f"\nOptimal Value: {max_val3}")
    print(f"Total Weight: {total_w3}")
    print("Selected Items (with repetition):")
    for item in selected3:
        print(f"  {item}")

    # Example 4: Large problem
    print("\n--- Example 4: Larger Problem (20 items, capacity 100) ---")
    import random
    random.seed(42)

    items4 = [
        Item(f"Item_{i+1}", random.randint(1, 20), random.randint(10, 100))
        for i in range(20)
    ]
    capacity4 = 100

    print(f"Capacity: {capacity4}")
    print(f"Items: {len(items4)} items (weights 1-20, values 10-100)")

    result4 = knapsack_01(items4, capacity4)

    print(f"\nOptimal Value: {result4.max_value}")
    print(f"Total Weight: {result4.total_weight} / {capacity4}")
    print(f"Items Selected: {len(result4.selected_items)}")
    for item in result4.selected_items:
        print(f"  {item}")

    # Example 5: Fractional knapsack comparison (greedy)
    print("\n--- Example 5: Comparison with Fractional Knapsack (Greedy) ---")

    def fractional_knapsack(items: List[Item], capacity: int) -> float:
        """Greedy solution for fractional knapsack (items can be split)."""
        # Sort by value/weight ratio descending
        sorted_items = sorted(items, key=lambda x: x.value / x.weight, reverse=True)
        total_value = 0.0
        remaining = capacity

        for item in sorted_items:
            if remaining >= item.weight:
                total_value += item.value
                remaining -= item.weight
            else:
                fraction = remaining / item.weight
                total_value += item.value * fraction
                break
        return total_value

    items5 = [
        Item("A", 10, 60),
        Item("B", 20, 100),
        Item("C", 30, 120),
    ]
    capacity5 = 50

    print(f"Capacity: {capacity5}")
    for item in items5:
        ratio = item.value / item.weight
        print(f"  {item} (ratio: {ratio:.2f})")

    fractional_val = fractional_knapsack(items5, capacity5)
    result5 = knapsack_01(items5, capacity5)

    print(f"\nFractional (Greedy) Optimal: {fractional_val:.2f}")
    print(f"0/1 (DP) Optimal: {result5.max_value}")
    print(f"Difference: {fractional_val - result5.max_value:.2f}")
    print("Note: Fractional allows splitting items; 0/1 does not.")

    # Interactive mode
    print("\n--- Interactive Mode ---")
    print("Enter your own knapsack problem (or press Enter to skip):")
    try:
        n = input("Number of items: ").strip()
        if n:
            n = int(n)
            items = []
            for i in range(n):
                name = input(f"Item {i+1} name: ").strip() or f"Item_{i+1}"
                weight = int(input(f"Item {i+1} weight: "))
                value = int(input(f"Item {i+1} value: "))
                items.append(Item(name, weight, value))

            capacity = int(input("Knapsack capacity: "))

            print("\nSelect variant:")
            print("  1. 0/1 Knapsack (standard)")
            print("  2. Unbounded Knapsack (unlimited items)")
            choice = input("Choice (1-2): ").strip()

            if choice == "2":
                max_val, selected = knapsack_unbounded(items, capacity)
                total_w = sum(item.weight for item in selected)
                print(f"\nOptimal Value: {max_val}")
                print(f"Total Weight: {total_w}")
                print("Selected Items:")
                for item in selected:
                    print(f"  {item}")
            else:
                result = knapsack_01(items, capacity)
                print(f"\nOptimal Value: {result.max_value}")
                print(f"Total Weight: {result.total_weight}")
                print("Selected Items:")
                for item in result.selected_items:
                    print(f"  {item}")
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()