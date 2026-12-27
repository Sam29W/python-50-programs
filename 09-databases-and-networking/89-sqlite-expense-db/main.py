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