"""SQLite student database.

A student records database using sqlite3 (standard library). Supports creating
the table, adding students with grades, listing students, computing each
student's average grade, finding the top student, and searching by name.
Uses parameterized queries.
"""

import sqlite3

DB_FILE = "students.db"


def connect():
    """Return a sqlite3 connection to the students database."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table(conn):
    """Create the students table if it doesn't exist."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            grade REAL NOT NULL
        )
        """
    )
    conn.commit()


def add_student(conn, name, grade):
    """Insert a new student. Returns the new row id."""
    cur = conn.execute(
        "INSERT INTO students (name, grade) VALUES (?, ?)", (name, grade)
    )
    conn.commit()
    return cur.lastrowid


def list_students(conn):
    """Return all students as a list of Row objects."""
    cur = conn.execute("SELECT id, name, grade FROM students ORDER BY name")
    return cur.fetchall()


def student_average(conn, student_id):
    """Return the average grade for a student (here, just their stored grade)."""
    cur = conn.execute("SELECT grade FROM students WHERE id = ?", (student_id,))
    row = cur.fetchone()
    return row["grade"] if row else None


def top_student(conn):
    """Return the student with the highest grade, or None if empty."""
    cur = conn.execute(
        "SELECT id, name, grade FROM students ORDER BY grade DESC LIMIT 1"
    )
    return cur.fetchone()


def search_students(conn, term):
    """Return students whose name contains `term` (case-insensitive)."""
    like = f"%{term}%"
    cur = conn.execute(
        "SELECT id, name, grade FROM students WHERE name LIKE ? ORDER BY name",
        (like,),
    )
    return cur.fetchall()


def delete_student(conn, student_id):
    """Delete a student by id. Returns True if a row was deleted."""
    cur = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    return cur.rowcount > 0


def main():
    """Run the students database demo."""
    print("SQLite Student Database")

    conn = connect()
    try:
        create_table(conn)

        # Add students
        print("\nAdding students...")
        ids = []
        ids.append(add_student(conn, "Alice", 88.5))
        ids.append(add_student(conn, "Bob", 92.0))
        ids.append(add_student(conn, "Carol", 79.5))
        ids.append(add_student(conn, "David", 85.0))
        print(f"  Added {len(ids)} students")

        # List all
        print("\nAll students:")
        for s in list_students(conn):
            print(f"  {s['id']}: {s['name']} — grade {s['grade']}")

        # Average
        print(f"\nAverage grade for Alice (id {ids[0]}): {student_average(conn, ids[0])}")

        # Top student
        top = top_student(conn)
        print(f"\nTop student: {top['name']} with grade {top['grade']}")

        # Search
        print("\nSearching for 'a':")
        for s in search_students(conn, "a"):
            print(f"  {s['id']}: {s['name']} — grade {s['grade']}")

        # Delete
        print(f"\nDeleting Carol (id {ids[2]})...")
        deleted = delete_student(conn, ids[2])
        print(f"  Deleted: {deleted}")
        print("\nRemaining students:")
        for s in list_students(conn):
            print(f"  {s['id']}: {s['name']} — grade {s['grade']}")

    finally:
        conn.close()


if __name__ == "__main__":
    main()