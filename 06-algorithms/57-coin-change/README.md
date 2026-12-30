# Coin Change (Minimum Coins)

## 1. The problem

Given a set of coin denominations (with unlimited supply of each coin), find
the minimum number of coins needed to make a target amount. If the amount
cannot be made with the given denominations, report it as impossible. This is
a classic dynamic programming problem.

## 2. What the program does

This program:

- Reads coin denominations (space-separated positive integers) from the user.
- Reads a target amount (non-negative integer).
- Validates all input (rejects non-integers, negative amounts, empty input).
- Computes the minimum number of coins needed using dynamic programming.
- Prints the result or reports impossibility if the amount cannot be made.
- Handles amount = 0 (needs 0 coins).

## 3. The approach, step by step

1. Read coin denominations as a line of positive integers; validate each one
   is a positive integer.
2. Read the target amount as a non-negative integer; validate it is >= 0.
3. `coin_change(denominations, amount)` handles the computation:
   - Base case: if amount is 0, return 0 coins.
   - Remove non-positive denominations and deduplicate.
   - Create a DP array `dp` of size `amount + 1`, initialized to infinity,
     with `dp[0] = 0`.
   - For each amount `i` from 1 to target, try each coin `c` where `c <= i`:
     `dp[i] = min(dp[i], dp[i - c] + 1)`.
   - Return `dp[amount]` if reachable, otherwise return None (impossible).
4. Print denominations, target, and result (or impossibility message).
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Coin change.

Finds the minimum number of coins needed to make a target amount using
given denominations (unlimited supply of each coin). Uses dynamic programming.
If the amount cannot be made, reports it as impossible.
"""


def coin_change(denominations, amount):
    """Return the minimum number of coins needed to make `amount`, or None if impossible.

    denominations: list of positive integers (coin values, unlimited supply)
    amount: non-negative integer target
    Uses DP: dp[i] = min coins to make amount i.
    """
    if amount == 0:
        return 0

    # Remove non-positive denominations and deduplicate
    coins = sorted(set(d for d in denominations if d > 0))
    if not coins:
        return None

    INF = float('inf')
    dp = [INF] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != INF else None


def _read_denominations(prompt):
    """Read a line of positive integers (coin denominations)."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            print("Input ended.")
            return None
        line = line.strip()
        if line == "":
            print("Input cannot be empty. Please enter space-separated positive integers.")
            continue
        parts = line.split()
        try:
            coins = [int(p) for p in parts]
        except ValueError:
            print("Invalid input. Please enter positive integers separated by spaces.")
            continue
        if any(c <= 0 for c in coins):
            print("All denominations must be positive integers.")
            continue
        return coins


def _read_amount(prompt):
    """Read a non-negative integer amount."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            print("Input ended.")
            return None
        line = line.strip()
        if line == "":
            print("Input cannot be empty. Please enter a non-negative integer.")
            continue
        try:
            amount = int(line)
        except ValueError:
            print("Invalid input. Please enter a non-negative integer.")
            continue
        if amount < 0:
            print("Amount cannot be negative.")
            continue
        return amount


def main():
    """Run the coin change program."""
    print("Coin Change (Minimum Coins)")
    denominations = _read_denominations("Enter coin denominations (space-separated positive integers): ")
    if denominations is None:
        print("Goodbye!")
        return
    amount = _read_amount("Enter target amount (non-negative integer): ")
    if amount is None:
        print("Goodbye!")
        return

    result = coin_change(denominations, amount)
    print(f"Denominations: {sorted(denominations)}")
    print(f"Target amount: {amount}")
    if result is None:
        print("Result: Impossible to make this amount with the given denominations.")
    else:
        print(f"Minimum coins needed: {result}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `coin_change(denominations, amount)` — creates a DP array `dp` where
  `dp[i]` is the minimum coins needed to make amount `i`. Initializes
  `dp[0] = 0` and all others to infinity. For each amount `i` from 1 to
  target, tries each coin `c` where `c <= i` and sets
  `dp[i] = min(dp[i], dp[i - c] + 1)`. Returns `dp[amount]` if finite,
  otherwise None (impossible).
- `_read_denominations(prompt)` — reads a line of positive integers,
  validating each is > 0. Returns `None` on EOF.
- `_read_amount(prompt)` — reads a non-negative integer, retrying on invalid
  or negative input. Returns `None` on EOF.
- `main()` — reads denominations and amount, computes the result, and prints
  it.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 06-algorithms/57-coin-change/main.py
```

Sample run (user input shown in **bold**):

```
Coin Change (Minimum Coins)
Enter coin denominations (space-separated positive integers): 1 5 10 25
Enter target amount (non-negative integer): 11
Denominations: [1, 5, 10, 25]
Target amount: 11
Minimum coins needed: 2
```

Real output captured from the terminal:

- `1 5 10 25` / `11` → `Minimum coins needed: 2` (10 + 1)
- `2` / `3` → `Result: Impossible to make this amount with the given denominations.` (odd amount with even coins)
- `1 5 10` / `0` → `Minimum coins needed: 0` (amount zero)
- `abc` → `Invalid input. Please enter positive integers separated by spaces.` (then asks again)
- `-5` as amount → `Amount cannot be negative.` (then asks again)

## 7. Key concepts learned

- Dynamic programming: `dp[i]` = min coins to make amount `i`, computed
  bottom-up from smaller amounts.
- Unlimited coin supply: each coin can be reused for every subproblem.
- `float('inf')` as a sentinel for "unreachable" amounts.
- Deduplicating and sorting denominations with `set()` and `sorted()`.

## 8. Complexity

- Time: O(amount * len(denominations)) — for each amount from 1 to target,
  try each denomination.
- Space: O(amount) for the DP array.

## 9. Try it Yourself

Modify the program to also print which coins were used (not just the count)
by backtracking through the DP table. Also try printing all minimum-coin
combinations when there are ties.