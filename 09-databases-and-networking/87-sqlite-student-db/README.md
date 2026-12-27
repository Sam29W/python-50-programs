# SQLite Student Database

## 1. The problem

A student records database is a classic relational data example: each student
has a name and a grade. We need to add students, list them, compute averages,
find the top student, search by name, and delete records. This program shows
these operations using sqlite3 with parameterized queries.

## 2. What the program does

This program:

- Defines `connect()`: opens `students.db` with `row_factory = sqlite3.Row`.
- Defines `create_table(conn)`: creates the `students` table (id, name, grade)
  if it doesn't exist.
- Defines `add_student(conn, name, grade)`: inserts a student; returns the new
  row id.
- Defines `list_students(conn)`: returns all students ordered by name.
- Defines `student_average(conn, student_id)`: returns a student's stored
  grade.
- Defines `top_student(conn)`: returns the student with the highest grade.
- Defines `search_students(conn, term)`: returns students whose name contains
  `term` (case-insensitive `LIKE`).
- Defines `delete_student(conn, student_id)`: deletes a student; returns True
  if removed.
- Uses parameterized queries throughout.
- `main()` adds students, lists, computes average, finds top student, searches,
  deletes one, and lists remaining.

## 3. The approach, step by step

1. `connect()` — `sqlite3.connect(DB_FILE)`, `row_factory = sqlite3.Row`.
2. `create_table(conn)` — `CREATE TABLE IF NOT EXISTS students (...)`; commit.
3. `add_student(...)` — `INSERT INTO students (name, grade) VALUES (?, ?)`;
   commit; return `cur.lastrowid`.
4. `list_students(conn)` — `SELECT id, name, grade FROM students ORDER BY name`;
   `fetchall()`.
5. `student_average(conn, student_id)` — `SELECT grade FROM students WHERE id
   = ?`; return `row["grade"]` or None.
6. `top_student(conn)` — `SELECT ... ORDER BY grade DESC LIMIT 1`; `fetchone()`.
7. `search_students(conn, term)` — `WHERE name LIKE ?` with `"%{term}%"`.
8. `delete_student(conn, student_id)` — `DELETE FROM students WHERE id = ?`;
   commit; return `rowcount > 0`.
9. `main()` — exercises all operations and prints results.
10. `finally: conn.close()` and `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import sqlite3` — Python's built-in SQLite database module.
- `DB_FILE = "students.db"` — the SQLite database file.
- `connect()` — opens a connection; sets `row_factory = sqlite3.Row`.
- `create_table(conn)` — idempotent `CREATE TABLE IF NOT EXISTS`.
- `add_student(...)` — parameterized `INSERT`; returns `cur.lastrowid`.
- `list_students(conn)` — `SELECT` ordered by name; `fetchall()`.
- `student_average(conn, student_id)` — parameterized `SELECT grade WHERE id = ?`;
  `fetchone()`; returns the grade or None if not found.
- `top_student(conn)` — `ORDER BY grade DESC LIMIT 1`; `fetchone()`.
- `search_students(conn, term)` — parameterized `WHERE name LIKE ?` with wildcards.
- `delete_student(conn, student_id)` — parameterized `DELETE`; returns
  `rowcount > 0`.
- `main()` — demonstrates all operations plus top-student and search.
- `finally: conn.close()` / `if __name__ == "__main__":` — cleanup and entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/87-sqlite-student-db/main.py
```

Sample run:

```
SQLite Student Database

Adding students...
  Added 4 students

All students:
  1: Alice — grade 88.5
  2: Bob — grade 92.0
  3: Carol — grade 79.5
  4: David — grade 85.0

Average grade for Alice (id 1): 88.5

Top student: Bob with grade 92.0

Searching for 'a':
  1: Alice — grade 88.5
  3: Carol — grade 79.5
  4: David — grade 85.0

Deleting Carol (id 3)...
  Deleted: True

Remaining students:
  1: Alice — grade 88.5
  2: Bob — grade 92.0
  4: David — grade 85.0
```

Real output captured from the terminal:

- Add 4 students → `Added 4 students`
- List all → 4 rows ordered by name
- Average → `88.5` for Alice
- Top student → `Bob with grade 92.0`
- Search 'a' → Alice, Carol, David (Bob doesn't contain 'a')
- Delete Carol → `Deleted: True`
- Remaining → Alice, Bob, David

## 7. Key concepts learned

- `ORDER BY grade DESC LIMIT 1`: efficient way to find the maximum grade row.
- `cur.fetchone()`: returns a single Row or None (used for top student and
  average lookups).
- `LIKE` with wildcards: `%term%` for case-insensitive substring search.
- `rowcount > 0`: checking whether a DELETE actually removed a row.

## 8. Complexity

- Time: each SQL operation O(1) to O(n) table scan (no indexes).
- Space: O(1) per operation; database file grows with stored data.

## 9. Try it Yourself

Add an `update_grade(conn, student_id, grade)` method. Also add a
`count_students(conn)` method that returns the total number of students.
Test both.