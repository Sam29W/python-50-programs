"""SQLite contacts database.

A simple contacts database using sqlite3 (standard library). Supports creating
the table, adding a contact, listing all contacts, searching by name, updating
a contact's phone, and deleting a contact. Uses parameterized queries to avoid
SQL injection and a context manager for the connection.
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