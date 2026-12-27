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