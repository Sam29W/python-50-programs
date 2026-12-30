"""Personal finance dashboard.

Reads a list of transactions (income/expense with category and amount) from a
text file, computes income, expenses, savings, and per-category breakdowns,
and prints a dashboard-style summary. All with the standard library.
"""

import os
from collections import defaultdict


def parse_line(line):
    """Parse a transaction line: type,category,amount,note.

    type: 'income' or 'expense'. Returns a dict or None if blank/malformed.
    """
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    parts = line.split(",", 3)
    if len(parts) < 3:
        return None
    ttype = parts[0].strip().lower()
    if ttype not in ("income", "expense"):
        return None
    category = parts[1].strip()
    try:
        amount = float(parts[2])
    except ValueError:
        return None
    note = parts[3].strip() if len(parts) > 3 else ""
    if amount < 0:
        return None
    return {"type": ttype, "category": category, "amount": amount, "note": note}


def read_transactions(path):
    """Read all valid transactions from `path`."""
    transactions = []
    if not os.path.exists(path):
        return transactions
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            txn = parse_line(line)
            if txn is not None:
                transactions.append(txn)
    return transactions


def analyze(transactions):
    """Return a summary dict with totals and per-category breakdowns."""
    income_total = 0.0
    expense_total = 0.0
    income_by_cat = defaultdict(float)
    expense_by_cat = defaultdict(float)

    for t in transactions:
        if t["type"] == "income":
            income_total += t["amount"]
            income_by_cat[t["category"]] += t["amount"]
        else:
            expense_total += t["amount"]
            expense_by_cat[t["category"]] += t["amount"]

    savings = income_total - expense_total
    return {
        "count": len(transactions),
        "income_total": income_total,
        "expense_total": expense_total,
        "savings": savings,
        "income_by_cat": dict(income_by_cat),
        "expense_by_cat": dict(expense_by_cat),
    }


def format_report(summary):
    """Format the analysis summary as a multi-line string."""
    lines = []
    lines.append("Personal Finance Dashboard")
    lines.append("=" * 26)
    lines.append(f"Transactions: {summary['count']}")
    lines.append(f"Total income: ${summary['income_total']:.2f}")
    lines.append(f"Total expenses: ${summary['expense_total']:.2f}")
    lines.append(f"Net savings: ${summary['savings']:.2f}")
    lines.append("")

    if summary["income_by_cat"]:
        lines.append("Income by category:")
        for cat in sorted(summary["income_by_cat"]):
            lines.append(f"  {cat}: ${summary['income_by_cat'][cat]:.2f}")
        lines.append("")

    if summary["expense_by_cat"]:
        lines.append("Expenses by category:")
        for cat in sorted(summary["expense_by_cat"]):
            lines.append(f"  {cat}: ${summary['expense_by_cat'][cat]:.2f}")
        lines.append("")

    if summary["savings"] >= 0:
        lines.append("Status: Saving money")
    else:
        lines.append("Status: Spending more than income")
    return "\n".join(lines)


def main():
    """Run the personal finance dashboard demo."""
    print("Personal Finance Dashboard")

    input_path = "transactions.txt"
    output_path = "finance_report.txt"

    # Create a sample transaction file for the demo
    sample = """income,Salary,4500.00,Monthly salary
income,Freelance,800.00,Web design project
expense,Rent,1200.00,Monthly rent
expense,Groceries,350.00,Weekly food shop
expense,Utilities,150.00,Electricity and water
expense,Transport,100.00,Bus and fuel
expense,Entertainment,200.00,Dining and movies
"""
    with open(input_path, "w", encoding="utf-8") as f:
        f.write(sample)

    transactions = read_transactions(input_path)
    print(f"  Read {len(transactions)} transaction(s) from '{input_path}'")

    summary = analyze(transactions)
    report = format_report(summary)
    print("\n" + report)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report + "\n")
    print(f"Report written to '{output_path}'")

    # Cleanup
    for p in (input_path, output_path):
        if os.path.exists(p):
            try:
                os.remove(p)
            except OSError:
                pass


if __name__ == "__main__":
    main()