# Todo CLI (SQLite)

## 1. The problem

A command-line todo application is a practical personal-productivity tool.
Each todo has a title, a done flag, and a creation timestamp. This program
shows CRUD operations (add, list, complete, delete) using sqlite3 for
persistence, so todos survive between runs.

## 2. What the program does

This program:

- Defines `connect()`: opens `todos.db` with `row_factory = sqlite3.Row`.
- Defines `create_table(conn)`: creates the `todos` table (id, title, done,
  created_at).
- Defines `add_todo(conn, title)`: inserts a todo with `done = 0` and the
  current timestamp; returns the new row id.
- Defines `list_todos(conn)`: returns all todos ordered by id.
- Defines `complete_todo(conn, todo_id)`: marks a todo done; returns True if
  updated.
- Defines `delete_todo(conn, todo_id)`: deletes a todo; returns True if
  removed.
- Uses parameterized queries throughout.
- `main()` adds todos, lists them, completes one, deletes one, and lists the
  final state.

## 3. The approach, step by step

1. `connect()` — `sqlite3.connect(DB_FILE)`, `row_factory = sqlite3.Row`.
2. `create_table(conn)` — `CREATE TABLE IF NOT EXISTS todos (...)`; commit.
3. `add_todo(...)` — `INSERT INTO todos (title, done, created_at) VALUES
   (?, 0, ?)` with `datetime.now().isoformat()`; commit; return `lastrowid`.
4. `list_todos(conn)` — `SELECT ... ORDER BY id`; `fetchall()`.
5. `complete_todo(conn, todo_id)` — `UPDATE todos SET done = 1 WHERE id = ?`;
   commit; return `rowcount > 0`.
6. `delete_todo(conn, todo_id)` — `DELETE FROM todos WHERE id = ?`; commit;
   return `rowcount > 0`.
7. `main()` — exercises all operations and prints results.
8. `finally: conn.close()` and `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import sqlite3` — Python's built-in SQLite database module.
- `from datetime import datetime` — for `datetime.now().isoformat()` timestamps.
- `DB_FILE = "todos.db"` — the SQLite database file.
- `connect()` — opens a connection; sets `row_factory = sqlite3.Row`.
- `create_table(conn)` — idempotent `CREATE TABLE IF NOT EXISTS`.
- `add_todo(conn, title)` — inserts with `done = 0` and a timestamp; returns
  `cur.lastrowid`.
- `list_todos(conn)` — selects all todos ordered by id.
- `complete_todo(conn, todo_id)` — sets `done = 1`; returns `rowcount > 0`.
- `delete_todo(conn, todo_id)` — deletes by id; returns `rowcount > 0`.
- `main()` — demonstrates add/list/complete/delete.
- `finally: conn.close()` / `if __name__ == "__main__":` — cleanup and entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/97-todo-cli-sqlite/main.py
```

Sample run:

```
Todo CLI (SQLite)

Adding todos...
  Added 3 todo(s)

All todos:
  1: [ ] Buy groceries
  2: [ ] Finish homework
  3: [ ] Call mom

Completing todo 1 ('1')...
  Completed: True

Deleting todo 3...
  Deleted: True

Final todos:
  1: [x] Buy groceries
  2: [ ] Finish homework
```

Real output captured from the terminal:

- Add 3 todos → `Added 3 todo(s)`
- List → `[ ]` for not done
- Complete todo 1 → `Completed: True`
- Delete todo 3 → `Deleted: True`
- Final list → todo 1 shows `[x]`, todo 2 still `[ ]`

## 7. Key concepts learned

- `done INTEGER NOT NULL DEFAULT 0`: SQLite stores booleans as integers
  (0 = false, 1 = true).
- `datetime.now().isoformat()`: ISO 8601 timestamp for creation time.
- `rowcount > 0`: checking whether UPDATE/DELETE affected a row.
- Persistence: todos survive because they're stored in `todos.db`.

## 8. Complexity

- Time: each SQL operation O(1) to O(n) table scan (no indexes).
- Space: O(1) per operation; database file grows with stored todos.

## 9. Try it Yourself

Add a `delete_completed(conn)` method to remove all done todos. Also add
an `edit_title(conn, todo_id, new_title)` method. Test both.