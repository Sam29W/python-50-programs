# Personal Finance Dashboard

## 1. The problem

A personal finance dashboard summarizes income and expenses from a list of
transactions. Each transaction has a type (income/expense), category, amount,
and optional note. The dashboard computes total income, total expenses, net
savings, and per-category breakdowns, then prints a summary report.

## 2. What the program does

This program:

- Defines `parse_line(line)`: parses `type,category,amount,note` into a dict
  or None for blank/malformed lines.
- Defines `read_transactions(path)`: reads all valid transactions from a file.
- Defines `analyze(transactions)`: computes income/expense totals, savings,
  and per-category breakdowns using `collections.defaultdict`.
- Defines `format_report(summary)`: formats the dashboard as a multi-line
  string with income, expenses, savings, category tables, and status.
- `main()` creates a sample transaction file, analyzes it, prints the
  dashboard, writes it to an output file, then cleans up demo files.
- All file I/O uses `utf-8` encoding.

## 3. The approach, step by step

1. `parse_line(line)` — strip; skip blank/comment lines; split on `,` with
   maxsplit 3; validate type is `income` or `expense`; parse amount as
   non-negative float; category and note as strings.
2. `read_transactions(path)` — if file missing, return `[]`; read line by
   line, parse each, collect valid transactions.
3. `analyze(transactions)` — two `defaultdict(float)` accumulators (income
   by category, expense by category) plus running totals; savings = income -
   expense.
4. `format_report(summary)` — build lines: title, counts/totals, per-category
   tables (sorted), status message based on savings sign.
5. `main()` — write sample file, read, analyze, print, write output file,
   clean up demo files.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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

    # Cleanup demo files
    for p in (input_path, output_path):
        if os.path.exists(p):
            try:
                os.remove(p)
            except OSError:
                pass


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import os` — for `os.path.exists` and `os.remove`.
- `from collections import defaultdict` — for auto-initializing category
  accumulators to 0.0.
- `parse_line(line)` — validates type (`income`/`expense`), parses amount as
  non-negative float, splits into 4 parts max.
- `read_transactions(path)` — reads line by line, collects valid
  transactions; returns `[]` if missing.
- `analyze(transactions)` — accumulates income/expense totals and per-category
  sums; computes savings = income - expense.
- `format_report(summary)` — formats counts, totals, savings, sorted category
  tables, and a status message based on whether savings is positive.
- `main()` — end-to-end demo: create sample file, read, analyze, print, write
  report, clean up.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/100-personal-finance-dashboard/main.py
```

Sample run:

```
Personal Finance Dashboard
  Read 7 transaction(s) from 'transactions.txt'

Personal Finance Dashboard
==========================
Transactions: 7
Total income: $5300.00
Total expenses: $2000.00
Net savings: $3300.00

Income by category:
  Freelance: $800.00
  Salary: $4500.00

Expenses by category:
  Entertainment: $200.00
  Groceries: $350.00
  Rent: $1200.00
  Transport: $100.00
  Utilities: $150.00

Status: Saving money

Report written to 'finance_report.txt'
```

Real output captured from the terminal:

- Reads 7 transactions (2 income, 5 expense)
- Income total `$5300.00`, expenses `$2000.00`, savings `$3300.00`
- Category tables sorted alphabetically
- Status: "Saving money" (savings >= 0)

## 7. Key concepts learned

- `collections.defaultdict(float)`: auto-initializes category sums to 0.0,
  simplifying `+=` accumulation.
- Two-way categorization: income and expenses tracked separately by category.
- `amount < 0` validation: rejects negative amounts as malformed.
- Status derived from savings sign: positive = saving, negative = overspending.

## 8. Complexity

- Time: O(n) to read and analyze n transactions.
- Space: O(c) for c categories plus O(n) for the transaction list.

## 9. Try it Yourself

Add a date column and compute monthly summaries. Also add a `top_expense`
method that returns the largest single expense. Test both.