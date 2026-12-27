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