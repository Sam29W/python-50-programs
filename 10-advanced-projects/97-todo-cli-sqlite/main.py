"""Todo CLI with SQLite.

A command-line todo application using sqlite3 for persistence. Supports
adding, listing, completing, and deleting todos. Each todo has an id, title,
done flag, and created timestamp.
"""

import sqlite3
from datetime import datetime

DB_FILE = "todos.db"


def connect():
    """Return a sqlite3 connection to the todos database."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table(conn):
    """Create the todos table if it doesn't exist."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()


def add_todo(conn, title):
    """Add a new todo. Returns the new row id."""
    now = datetime.now().isoformat()
    cur = conn.execute(
        "INSERT INTO todos (title, done, created_at) VALUES (?, 0, ?)",
        (title, now),
    )
    conn.commit()
    return cur.lastrowid


def list_todos(conn):
    """Return all todos as a list of Row objects."""
    cur = conn.execute("SELECT id, title, done, created_at FROM todos ORDER BY id")
    return cur.fetchall()


def complete_todo(conn, todo_id):
    """Mark a todo as done. Returns True if a row was updated."""
    cur = conn.execute(
        "UPDATE todos SET done = 1 WHERE id = ?", (todo_id,)
    )
    conn.commit()
    return cur.rowcount > 0


def delete_todo(conn, todo_id):
    """Delete a todo by id. Returns True if a row was deleted."""
    cur = conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    conn.commit()
    return cur.rowcount > 0


def main():
    """Run the todo CLI demo."""
    print("Todo CLI (SQLite)")

    conn = connect()
    try:
        create_table(conn)

        # Add todos
        print("\nAdding todos...")
        ids = []
        ids.append(add_todo(conn, "Buy groceries"))
        ids.append(add_todo(conn, "Finish homework"))
        ids.append(add_todo(conn, "Call mom"))
        print(f"  Added {len(ids)} todo(s)")

        # List all
        print("\nAll todos:")
        for t in list_todos(conn):
            status = "[x]" if t["done"] else "[ ]"
            print(f"  {t['id']}: {status} {t['title']}")

        # Complete one
        print(f"\nCompleting todo {ids[0]} ('{ids[0]}')...")
        completed = complete_todo(conn, ids[0])
        print(f"  Completed: {completed}")

        # Delete one
        print(f"\nDeleting todo {ids[2]}...")
        deleted = delete_todo(conn, ids[2])
        print(f"  Deleted: {deleted}")

        # Final list
        print("\nFinal todos:")
        for t in list_todos(conn):
            status = "[x]" if t["done"] else "[ ]"
            print(f"  {t['id']}: {status} {t['title']}")

    finally:
        conn.close()


if __name__ == "__main__":
    main()