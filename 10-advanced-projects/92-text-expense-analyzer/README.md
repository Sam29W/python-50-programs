# Text Expense Analyzer

## 1. The problem

Analyzing expenses from a plain text file is a common data-processing task.
Each line records an amount, category, and optional note. We need to read
these records, group them by category, compute totals, counts, averages, and
a grand total, then write a summary report to an output file.

## 2. What the program does

This program:

- Defines `parse_line(line)`: parses `amount,category,note` into a dict or
  returns None for blank/malformed lines.
- Defines `read_expenses(path)`: reads all valid expenses from a file.
- Defines `analyze(expenses)`: computes per-category totals/counts/averages
  and a grand total using `collections.defaultdict`.
- Defines `format_report(summary)`: formats the analysis as a report string.
- `main()` creates a sample input file, reads and analyzes it, prints the
  report, writes it to an output file, then cleans up demo files.
- All file I/O uses `utf-8` encoding.

## 3. The approach, step by step

1. `parse_line(line)` — strip; skip blank/comment lines; split on `,` with
   maxsplit 2; parse amount as float; category and note as strings.
2. `read_expenses(path)` — if the file doesn't exist, return `[]`; otherwise
   read line by line, parse each, collect valid expenses.
3. `analyze(expenses)` — `defaultdict(lambda: {"total": 0.0, "count": 0})`;
   accumulate per-category totals/counts and a running grand total.
4. `format_report(summary)` — build lines: title, totals, per-category table
   (sorted), grand total.
5. `main()` — write a sample file, `read_expenses`, `analyze`,
   `format_report`, print, write output file, remove demo files.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Text expense analyzer.

Reads expense records from a text file (one per line as: amount,category,note),
analyzes them by category (totals, counts, averages), computes a grand total,
and writes a summary report to an output file. All with the standard library.
"""

import os
from collections import defaultdict


def parse_line(line):
    """Parse a single expense line: amount,category,note.

    Returns a dict with amount (float), category (str), note (str), or None
    if the line is blank or malformed.
    """
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    parts = line.split(",", 2)
    if len(parts) < 2:
        return None
    try:
        amount = float(parts[0])
    except ValueError:
        return None
    category = parts[1].strip()
    note = parts[2].strip() if len(parts) > 2 else ""
    return {"amount": amount, "category": category, "note": note}


def read_expenses(path):
    """Read all valid expenses from `path`. Returns a list of dicts."""
    expenses = []
    if not os.path.exists(path):
        return expenses
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            expense = parse_line(line)
            if expense is not None:
                expenses.append(expense)
    return expenses


def analyze(expenses):
    """Return a summary dict with totals, counts, averages, and grand total."""
    by_category = defaultdict(lambda: {"total": 0.0, "count": 0})
    grand_total = 0.0
    for e in expenses:
        cat = e["category"]
        by_category[cat]["total"] += e["amount"]
        by_category[cat]["count"] += 1
        grand_total += e["amount"]
    return {
        "count": len(expenses),
        "grand_total": grand_total,
        "by_category": dict(by_category),
    }


def format_report(summary):
    """Format the analysis summary as a multi-line string."""
    lines = []
    lines.append("Expense Analysis Report")
    lines.append("=" * 26)
    lines.append(f"Total expenses: {summary['count']}")
    lines.append(f"Grand total: ${summary['grand_total']:.2f}")
    lines.append("")
    lines.append("By category:")
    if summary["by_category"]:
        for cat in sorted(summary["by_category"]):
            data = summary["by_category"][cat]
            avg = data["total"] / data["count"]
            lines.append(
                f"  {cat}: ${data['total']:.2f} "
                f"({data['count']} item(s), avg ${avg:.2f})"
            )
    else:
        lines.append("  (none)")
    return "\n".join(lines)


def main():
    """Run the text expense analyzer demo."""
    print("Text Expense Analyzer")

    input_path = "expenses.txt"
    output_path = "expense_report.txt"

    # Create a sample input file for the demo
    sample = """12.50,Food,Lunch
5.00,Transport,Bus fare
20.00,Food,Groceries
8.75,Entertainment,Movie
3.25,Transport,Taxi
15.00,Food,Dinner
"""
    with open(input_path, "w", encoding="utf-8") as f:
        f.write(sample)

    expenses = read_expenses(input_path)
    print(f"  Read {len(expenses)} expense(s) from '{input_path}'")

    summary = analyze(expenses)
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
  accumulators.
- `parse_line(line)` — validates and splits `amount,category,note`; returns
  None for invalid lines.
- `read_expenses(path)` — reads the file line by line, collecting valid
  expense dicts; returns `[]` if the file is missing.
- `analyze(expenses)` — uses `defaultdict` to accumulate per-category totals
  and counts; also accumulates a grand total.
- `format_report(summary)` — formats count, grand total, and a sorted
  per-category table with averages.
- `main()` — end-to-end demo: create sample file, read, analyze, print,
  write report, clean up.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/92-text-expense-analyzer/main.py
```

Sample run:

```
Text Expense Analyzer
  Read 6 expense(s) from 'expenses.txt'

Expense Analysis Report
==========================
Total expenses: 6
Grand total: $64.50

By category:
  Entertainment: $8.75 (1 item(s), avg $8.75)
  Food: $47.50 (3 item(s), avg $15.83)
  Transport: $8.25 (2 item(s), avg $4.12)
Report written to 'expense_report.txt'
```

Real output captured from the terminal:

- Reads 6 expenses from the sample file
- Report shows totals, counts, and averages per category
- Grand total `$64.50`
- Report written to `expense_report.txt` (then cleaned up)

## 7. Key concepts learned

- `collections.defaultdict`: auto-initializes missing keys, simplifying
  accumulation logic.
- `split(",", 2)`: splits into at most 3 parts so notes containing commas
  are preserved.
- `float()` with `try/except ValueError`: robust numeric parsing.
- `utf-8` encoding for file I/O.
- Cleanup of temporary demo files.

## 8. Complexity

- Time: O(n) to read and analyze n expense lines.
- Space: O(c) for c categories plus O(n) for the expense list.

## 9. Try it Yourself

Add a date column and filter expenses by date range. Also add a `top_n`
parameter to show only the top N categories by total. Test both.