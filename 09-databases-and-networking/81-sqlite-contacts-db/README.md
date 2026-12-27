# SQLite Contacts Database

## 1. The problem

Storing structured data persistently requires a database. SQLite is a
serverless, file-based relational database included in Python's standard
library via the `sqlite3` module. A contacts database is a classic example:
each contact has a name, phone, and optional email, and we need to add, list,
search, update, and delete contacts.

## 2. What the program does

This program:

- Defines `connect()`: opens a `sqlite3` connection to `contacts.db` with
  `row_factory = sqlite3.Row` so rows can be accessed by column name.
- Defines `create_table(conn)`: creates the `contacts` table (id, name,
  phone, email) if it doesn't exist.
- Defines `add_contact(conn, name, phone, email)`: inserts a contact using a
  parameterized query; returns the new row id.
- Defines `list_contacts(conn)`: returns all contacts ordered by name.
- Defines `search_contacts(conn, term)`: returns contacts whose name or phone
  contains `term` (case-insensitive `LIKE`).
- Defines `update_phone(conn, contact_id, phone)`: updates a contact's phone;
  returns True if a row was updated.
- Defines `delete_contact(conn, contact_id)`: deletes a contact by id;
  returns True if a row was deleted.
- Uses parameterized queries (`?` placeholders) to avoid SQL injection.
- `main()` adds contacts, lists them, searches, updates a phone, deletes a
  contact, and prints results.

## 3. The approach, step by step

1. `connect()` — `sqlite3.connect(DB_FILE)`, set `row_factory = sqlite3.Row`.
2. `create_table(conn)` — `CREATE TABLE IF NOT EXISTS contacts (...)`; commit.
3. `add_contact(...)` — `INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)`;
   commit; return `cur.lastrowid`.
4. `list_contacts(conn)` — `SELECT id, name, phone, email FROM contacts ORDER BY name`;
   `fetchall()`.
5. `search_contacts(conn, term)` — `WHERE name LIKE ? OR phone LIKE ?` with
   `"%{term}%"` parameters.
6. `update_phone(conn, contact_id, phone)` — `UPDATE contacts SET phone = ? WHERE id = ?`;
   commit; return `cur.rowcount > 0`.
7. `delete_contact(conn, contact_id)` — `DELETE FROM contacts WHERE id = ?`;
   commit; return `cur.rowcount > 0`.
8. `main()` — exercises add/list/search/update/delete and prints results.
9. `finally: conn.close()` — always close the connection.
10. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""SQLite contacts database.

A simple contacts database using sqlite3 (standard library). Supports creating
the table, adding a contact, listing all contacts, searching by name,
updating a contact's phone, and deleting a contact. Uses parameterized queries
and a context manager for the connection.
"""

import sqlite3

DB_FILE = "contacts.db"


def connect():
    """Return a sqlite3 connection to the contacts database."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # access columns by name
    return conn


def create_table(conn):
    """Create the contacts table if it doesn't exist."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT
        )
        """
    )
    conn.commit()


def add_contact(conn, name, phone, email=""):
    """Insert a new contact. Returns the new row id."""
    cur = conn.execute(
        "INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
        (name, phone, email),
    )
    conn.commit()
    return cur.lastrowid


def list_contacts(conn):
    """Return all contacts as a list of Row objects."""
    cur = conn.execute("SELECT id, name, phone, email FROM contacts ORDER BY name")
    return cur.fetchall()


def search_contacts(conn, term):
    """Return contacts whose name or phone contains `term` (case-insensitive)."""
    like = f"%{term}%"
    cur = conn.execute(
        "SELECT id, name, phone, email FROM contacts "
        "WHERE name LIKE ? OR phone LIKE ? ORDER BY name",
        (like, like),
    )
    return cur.fetchall()


def update_phone(conn, contact_id, phone):
    """Update a contact's phone. Returns True if a row was updated."""
    cur = conn.execute(
        "UPDATE contacts SET phone = ? WHERE id = ?", (phone, contact_id)
    )
    conn.commit()
    return cur.rowcount > 0


def delete_contact(conn, contact_id):
    """Delete a contact by id. Returns True if a row was deleted."""
    cur = conn.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
    conn.commit()
    return cur.rowcount > 0


def main():
    """Run the contacts database demo."""
    print("SQLite Contacts Database")

    conn = connect()
    try:
        create_table(conn)

        # Add some contacts
        print("\nAdding contacts...")
        ids = []
        ids.append(add_contact(conn, "Alice Smith", "555-1234", "alice@example.com"))
        ids.append(add_contact(conn, "Bob Jones", "555-5678", "bob@example.com"))
        ids.append(add_contact(conn, "Carol Lee", "555-9012", "carol@example.com"))
        print(f"  Added {len(ids)} contacts")

        # List all contacts
        print("\nAll contacts:")
        for c in list_contacts(conn):
            print(f"  {c['id']}: {c['name']} — {c['phone']} — {c['email'] or '(none)'}")

        # Search
        print("\nSearching for 'bob':")
        for c in search_contacts(conn, "bob"):
            print(f"  {c['id']}: {c['name']} — {c['phone']}")

        # Update a phone
        print(f"\nUpdating Alice's phone (id {ids[0]})...")
        updated = update_phone(conn, ids[0], "555-0000")
        print(f"  Updated: {updated}")
        for c in list_contacts(conn):
            if c["id"] == ids[0]:
                print(f"  Now: {c['name']} — {c['phone']}")

        # Delete a contact
        print(f"\nDeleting Carol (id {ids[2]})...")
        deleted = delete_contact(conn, ids[2])
        print(f"  Deleted: {deleted}")
        print("\nRemaining contacts:")
        for c in list_contacts(conn):
            print(f"  {c['id']}: {c['name']} — {c['phone']}")

    finally:
        conn.close()


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import sqlite3` — Python's built-in SQLite database module.
- `DB_FILE = "contacts.db"` — the SQLite database file (created on first connect).
- `connect()` — opens a connection; sets `row_factory = sqlite3.Row` so rows
  behave like dicts (`row["name"]`).
- `create_table(conn)` — executes a `CREATE TABLE IF NOT EXISTS` statement and
  commits. Idempotent — safe to run repeatedly.
- `add_contact(...)` — uses `?` placeholders (parameterized query) so user
  input is never interpolated into SQL (prevents SQL injection). Returns the
  auto-generated row id via `cur.lastrowid`.
- `list_contacts(conn)` — selects all columns ordered by name; returns Row
  objects.
- `search_contacts(conn, term)` — wraps the term in `%` wildcards and uses
  `LIKE` for case-insensitive substring matching on name or phone.
- `update_phone(conn, contact_id, phone)` — updates one row; returns whether
  `rowcount > 0` (True if the id existed).
- `delete_contact(conn, contact_id)` — deletes one row; returns whether a row
  was removed.
- `main()` — adds 3 contacts, lists all, searches for "bob", updates Alice's
  phone, deletes Carol, lists remaining.
- `finally: conn.close()` — ensures the database connection is closed even if
  an error occurs.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/81-sqlite-contacts-db/main.py
```

Sample run:

```
SQLite Contacts Database

Adding contacts...
  Added 3 contacts

All contacts:
  1: Alice Smith — 555-1234 — alice@example.com
  2: Bob Jones — 555-5678 — bob@example.com
  3: Carol Lee — 555-9012 — carol@example.com

Searching for 'bob':
  2: Bob Jones — 555-5678

Updating Alice's phone (id 1)...
  Updated: True
  Now: Alice Smith — 555-0000

Deleting Carol (id 3)...
  Deleted: True

Remaining contacts:
  1: Alice Smith — 555-0000
  2: Bob Jones — 555-5678
```

Real output captured from the terminal:

- Add 3 contacts → `Added 3 contacts`
- List all → 3 rows printed with id, name, phone, email
- Search 'bob' → `2: Bob Jones — 555-5678`
- Update Alice's phone → `Updated: True` / `Now: Alice Smith — 555-0000`
- Delete Carol → `Deleted: True`
- Remaining contacts → Alice and Bob only

## 7. Key concepts learned

- `sqlite3` module: serverless, file-based relational database in the stdlib.
- `row_factory = sqlite3.Row`: access columns by name (`row["name"]`) instead
  of by index.
- Parameterized queries (`?` placeholders): separate SQL from data, preventing
  SQL injection.
- `cur.lastrowid`: the auto-generated primary key of the last inserted row.
- `cur.rowcount`: number of rows affected by the last UPDATE/DELETE.
- `conn.commit()`: persist changes (SQLite transactions are manual by default).
- `conn.close()`: release the database file lock.

## 8. Complexity

- Time: each SQL operation is O(1) to O(n) depending on indexes and table size
  (no indexes here, so searches are O(n) table scans).
- Space: O(1) per operation; the database file grows with stored data.

## 9. Try it Yourself

Add an `update_email(conn, contact_id, email)` method. Also add a
`delete_all_contacts(conn)` method that removes every row. Test both.