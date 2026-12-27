# SQLite Expense Database

## 1. The problem

Tracking expenses by category is a practical personal-finance task. Each
expense has an amount, category, and optional note. We need to add expenses,
list them, view category totals, compute a grand total, and delete expenses.
This program shows these operations using sqlite3 with parameterized queries.

## 2. What the program does

This program:

- Defines `connect()`: opens `expenses.db` with `row_factory = sqlite3.Row`.
- Defines `create_table(conn)`: creates the `expenses` table (id, amount,
  category, note) if it doesn't exist.
- Defines `add_expense(conn, amount, category, note)`: inserts an expense;
  returns the new row id.
- Defines `list_expenses(conn)`: returns all expenses ordered by id descending
  (newest first).
- Defines `category_totals(conn)`: returns total amount per category using
  `SUM(amount)` and `GROUP BY category`.
- Defines `grand_total(conn)`: returns the sum of all expense amounts (0.0 if
  empty).
- Defines `delete_expense(conn, expense_id)`: deletes an expense; returns True
  if removed.
- Uses parameterized queries throughout.
- `main()` adds expenses, lists them, shows category totals and grand total,
  deletes one, and lists remaining.

## 3. The approach, step by step

1. `connect()` — `sqlite3.connect(DB_FILE)`, `row_factory = sqlite3.Row`.
2. `create_table(conn)` — `CREATE TABLE IF NOT EXISTS expenses (...)`; commit.
3. `add_expense(...)` — `INSERT INTO expenses (amount, category, note) VALUES
   (?, ?, ?)`; commit; return `cur.lastrowid`.
4. `list_expenses(conn)` — `SELECT ... ORDER BY id DESC`; `fetchall()`.
5. `category_totals(conn)` — `SELECT category, SUM(amount) AS total FROM
   expenses GROUP BY category ORDER BY total DESC`.
6. `grand_total(conn)` — `SELECT SUM(amount) AS total FROM expenses`; return
   `row["total"] or 0.0`.
7. `delete_expense(conn, expense_id)` — `DELETE FROM expenses WHERE id = ?`;
   commit; return `rowcount > 0`.
8. `main()` — exercises all operations and prints results.
9. `finally: conn.close()` and `if __name__ == "__main__":`.

## 4. The full code

```python
"""SQLite expense database.

An expense tracker using sqlite3 (standard library). Supports adding expenses
with category and amount, listing expenses, viewing category totals, viewing
the grand total, and deleting expenses. Uses parameterized queries.
"""

import sqlite3

DB_FILE = "expenses.db"


def connect():
    """Return a sqlite3 connection to the expenses database."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table(conn):
    """Create the expenses table if it doesn't exist."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            note TEXT
        )
        """
    )
    conn.commit()


def add_expense(conn, amount, category, note=""):
    """Insert a new expense. Returns the new row id."""
    cur = conn.execute(
        "INSERT INTO expenses (amount, category, note) VALUES (?, ?, ?)",
        (amount, category, note),
    )
    conn.commit()
    return cur.lastrowid


def list_expenses(conn):
    """Return all expenses as a list of Row objects."""
    cur = conn.execute(
        "SELECT id, amount, category, note FROM expenses ORDER BY id DESC"
    )
    return cur.fetchall()


def category_totals(conn):
    """Return total amount per category as a list of Row objects."""
    cur = conn.execute(
        "SELECT category, SUM(amount) AS total FROM expenses "
        "GROUP BY category ORDER BY total DESC"
    )
    return cur.fetchall()


def grand_total(conn):
    """Return the sum of all expense amounts."""
    cur = conn.execute("SELECT SUM(amount) AS total FROM expenses")
    row = cur.fetchone()
    return row["total"] or 0.0


def delete_expense(conn, expense_id):
    """Delete an expense by id. Returns True if a row was deleted."""
    cur = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    return cur.rowcount > 0


def main():
    """Run the expense database demo."""
    print("SQLite Expense Database")

    conn = connect()
    try:
        create_table(conn)

        # Add expenses
        print("\nAdding expenses...")
        ids = []
        ids.append(add_expense(conn, 12.50, "Food", "Lunch"))
        ids.append(add_expense(conn, 5.00, "Transport", "Bus fare"))
        ids.append(add_expense(conn, 20.00, "Food", "Groceries"))
        ids.append(add_expense(conn, 8.75, "Entertainment", "Movie"))
        print(f"  Added {len(ids)} expenses")

        # List all
        print("\nAll expenses:")
        for e in list_expenses(conn):
            note = f" — {e['note']}" if e["note"] else ""
            print(f"  {e['id']}: ${e['amount']:.2f} {e['category']}{note}")

        # Category totals
        print("\nCategory totals:")
        for c in category_totals(conn):
            print(f"  {c['category']}: ${c['total']:.2f}")

        # Grand total
        print(f"\nGrand total: ${grand_total(conn):.2f}")

        # Delete one
        print(f"\nDeleting expense id {ids[1]} (Transport)...")
        deleted = delete_expense(conn, ids[1])
        print(f"  Deleted: {deleted}")
        print(f"\nNew grand total: ${grand_total(conn):.2f}")
        print("\nRemaining expenses:")
        for e in list_expenses(conn):
            note = f" — {e['note']}" if e["note"] else ""
            print(f"  {e['id']}: ${e['amount']:.2f} {e['category']}{note}")

    finally:
        conn.close()


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import sqlite3` — Python's built-in SQLite database module.
- `DB_FILE = "expenses.db"` — the SQLite database file.
- `connect()` — opens a connection; sets `row_factory = sqlite3.Row`.
- `create_table(conn)` — idempotent `CREATE TABLE IF NOT EXISTS`.
- `add_expense(...)` — parameterized `INSERT`; returns `cur.lastrowid`.
- `list_expenses(conn)` — `SELECT ... ORDER BY id DESC` (newest first).
- `category_totals(conn)` — aggregate query: `SUM(amount)` grouped by
  `category`, ordered by total descending.
- `grand_total(conn)` — `SELECT SUM(amount)`; `row["total"] or 0.0` handles
  the empty-table case (SUM returns NULL).
- `delete_expense(conn, expense_id)` — parameterized `DELETE`; returns
  `rowcount > 0`.
- `main()` — demonstrates add/list/totals/delete.
- `finally: conn.close()` / `if __name__ == "__main__":` — cleanup and entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/89-sqlite-expense-db/main.py
```

Sample run:

```
SQLite Expense Database

Adding expenses...
  Added 4 expenses

All expenses:
  4: $8.75 Entertainment — Movie
  3: $20.00 Food — Groceries
  2: $5.00 Transport — Bus fare
  1: $12.50 Food — Lunch

Category totals:
  Food: $32.50
  Entertainment: $8.75
  Transport: $5.00

Grand total: $46.25

Deleting expense id 2 (Transport)...
  Deleted: True

New grand total: $41.25

Remaining expenses:
  4: $8.75 Entertainment — Movie
  3: $20.00 Food — Groceries
  1: $12.50 Food — Lunch
```

Real output captured from the terminal:

- Add 4 expenses → `Added 4 expenses`
- List all → 4 rows ordered newest-first
- Category totals → Food $32.50, Entertainment $8.75, Transport $5.00
- Grand total → `$46.25`
- Delete Transport → `Deleted: True`; new grand total `$41.25`

## 7. Key concepts learned

- `SUM(amount) GROUP BY category`: aggregate per-category totals.
- `row["total"] or 0.0`: handling SQL NULL (empty table → SUM is NULL).
- `ORDER BY id DESC`: newest-first listing.
- Optional `note` column: conditionally printed only when non-empty.

## 8. Complexity

- Time: each SQL operation O(1) to O(n) table scan (no indexes).
- Space: O(1) per operation; database file grows with stored data.

## 9. Try it Yourself

Add an `expenses_in_date_range(conn, start, end)` method (add a `date`
column first). Also add a `delete_all_expenses(conn)` method. Test both.