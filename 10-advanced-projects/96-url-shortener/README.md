# URL Shortener

## 1. The problem

A URL shortener maps short, memorable codes to long URLs. This program shows
an in-memory URL shortener backed by sqlite3 for persistence. It supports
shortening a URL, looking up the original URL by short code, listing all
mappings, custom short codes, and deleting mappings.

## 2. What the program does

This program:

- Defines `connect()`: opens `url_shortener.db` with `row_factory = sqlite3.Row`.
- Defines `create_table(conn)`: creates the `urls` table (short_code, long_url).
- Defines `generate_short_code(length=6)`: random alphanumeric code.
- Defines `shorten(conn, long_url, short_code=None)`: shortens a URL; generates
  a unique code if none provided (retrying on collision).
- Defines `get_long_url(conn, short_code)`: returns the long URL or None.
- Defines `list_urls(conn)`: returns all mappings ordered by short code.
- Defines `delete_url(conn, short_code)`: deletes a mapping; returns True if
  removed.
- Uses parameterized queries throughout.
- `main()` demonstrates shorten, list, lookup, custom code, and delete.

## 3. The approach, step by step

1. `connect()` — `sqlite3.connect(DB_FILE)`, `row_factory = sqlite3.Row`.
2. `create_table(conn)` — `CREATE TABLE IF NOT EXISTS urls (...)`; commit.
3. `generate_short_code(length)` — `random.choice` from `ascii_letters + digits`.
4. `shorten(...)` — if no code, generate candidates until one is unused; if a
   code is given, reject if already in use; `INSERT` and commit; return code.
5. `get_long_url(conn, short_code)` — `SELECT long_url WHERE short_code = ?`;
   return value or None.
6. `list_urls(conn)` — `SELECT ... ORDER BY short_code`.
7. `delete_url(conn, short_code)` — `DELETE WHERE short_code = ?`; commit;
   return `rowcount > 0`.
8. `main()` — exercises all operations and prints results.
9. `finally: conn.close()` and `if __name__ == "__main__":`.

## 4. The full code

```python
"""URL shortener.

An in-memory URL shortener with optional sqlite3 persistence. Short codes map
to long URLs. Supports shortening a URL, looking up the original URL by short
code, listing all mappings, and deleting a mapping.
"""

import random
import string
import sqlite3

DB_FILE = "url_shortener.db"


def connect():
    """Return a sqlite3 connection to the url shortener database."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table(conn):
    """Create the urls table if it doesn't exist."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS urls (
            short_code TEXT PRIMARY KEY,
            long_url TEXT NOT NULL
        )
        """
    )
    conn.commit()


def generate_short_code(length=6):
    """Generate a random short code of `length` characters."""
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def shorten(conn, long_url, short_code=None):
    """Shorten `long_url`. Returns the short code.

    If `short_code` is None, generate a random one (retrying on collision).
    """
    if short_code is None:
        for _ in range(100):
            candidate = generate_short_code()
            if not get_long_url(conn, candidate):
                short_code = candidate
                break
        else:
            raise RuntimeError("Could not generate a unique short code")
    else:
        # Ensure the provided code is available
        if get_long_url(conn, short_code):
            raise ValueError(f"Short code '{short_code}' already in use")

    conn.execute(
        "INSERT INTO urls (short_code, long_url) VALUES (?, ?)",
        (short_code, long_url),
    )
    conn.commit()
    return short_code


def get_long_url(conn, short_code):
    """Return the long URL for `short_code`, or None if not found."""
    cur = conn.execute(
        "SELECT long_url FROM urls WHERE short_code = ?", (short_code,)
    )
    row = cur.fetchone()
    return row["long_url"] if row else None


def list_urls(conn):
    """Return all (short_code, long_url) mappings as a list of Row objects."""
    cur = conn.execute("SELECT short_code, long_url FROM urls ORDER BY short_code")
    return cur.fetchall()


def delete_url(conn, short_code):
    """Delete a mapping by short code. Returns True if a row was deleted."""
    cur = conn.execute("DELETE FROM urls WHERE short_code = ?", (short_code,))
    conn.commit()
    return cur.rowcount > 0


def main():
    """Run the URL shortener demo."""
    print("URL Shortener")

    conn = connect()
    try:
        create_table(conn)

        # Shorten some URLs
        print("\nShortening URLs...")
        codes = []
        codes.append(shorten(conn, "https://www.example.com/a-very-long-page"))
        codes.append(shorten(conn, "https://www.python.org/downloads"))
        codes.append(shorten(conn, "https://github.com/Sam29W/python-50-programs"))
        print(f"  Shortened {len(codes)} URL(s)")

        # List all
        print("\nAll mappings:")
        for row in list_urls(conn):
            print(f"  {row['short_code']} -> {row['long_url']}")

        # Look up
        code = codes[0]
        print(f"\nLooking up '{code}':")
        long_url = get_long_url(conn, code)
        print(f"  {long_url}")

        # Custom short code
        print("\nAdding custom short code 'mylink'...")
        custom = shorten(conn, "https://custom.example.com", short_code="mylink")
        print(f"  Created: {custom}")
        print(f"  Resolves to: {get_long_url(conn, 'mylink')}")

        # Delete one
        print(f"\nDeleting '{codes[1]}'...")
        deleted = delete_url(conn, codes[1])
        print(f"  Deleted: {deleted}")
        print("\nRemaining mappings:")
        for row in list_urls(conn):
            print(f"  {row['short_code']} -> {row['long_url']}")

    finally:
        conn.close()


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import random` — for `random.choice` to generate short codes.
- `import string` — for `ascii_letters` and `digits` (the code alphabet).
- `import sqlite3` — Python's built-in SQLite database module.
- `DB_FILE = "url_shortener.db"` — the SQLite database file.
- `connect()` — opens a connection; sets `row_factory = sqlite3.Row`.
- `create_table(conn)` — idempotent `CREATE TABLE IF NOT EXISTS`.
- `generate_short_code(length)` — builds a random string from letters+digits.
- `shorten(...)` — generates unique codes (retrying up to 100 times on
  collision); rejects duplicate custom codes; inserts and commits.
- `get_long_url(conn, short_code)` — parameterized lookup; returns value or
  None.
- `list_urls(conn)` — all mappings ordered by short code.
- `delete_url(conn, short_code)` — parameterized delete; returns `rowcount > 0`.
- `main()` — demonstrates shorten, list, lookup, custom code, delete.
- `finally: conn.close()` / `if __name__ == "__main__":` — cleanup and entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/96-url-shortener/main.py
```

Sample run (codes vary randomly):

```
URL Shortener

Shortening URLs...
  Shortened 3 URL(s)

All mappings:
  bYWdxq -> https://www.example.com/a-very-long-page
  j9Weu4 -> https://github.com/Sam29W/python-50-programs
  nzColG -> https://www.python.org/downloads

Looking up 'bYWdxq':
  https://www.example.com/a-very-long-page

Adding custom short code 'mylink'...
  Created: mylink
  Resolves to: https://custom.example.com

Deleting 'nzColG'...
  Deleted: True

Remaining mappings:
  bYWdxq -> https://www.example.com/a-very-long-page
  j9Weu4 -> https://github.com/Sam29W/python-50-programs
  mylink -> https://custom.example.com
```

Real output captured from the terminal:

- Short codes are random (different each run)
- Custom code `mylink` is accepted and resolvable
- Deleting a code removes it from the listing

## 7. Key concepts learned

- Collision handling: retry generating a short code until one is unused.
- Primary key uniqueness: `short_code TEXT PRIMARY KEY` prevents duplicates
  at the database level too.
- Parameterized queries prevent SQL injection even with user-supplied short
  codes.

## 8. Complexity

- Time: shorten is O(1) expected (collision retries are rare); lookup/delete
  O(1) with the primary key index.
- Space: O(1) per mapping; database file grows with stored URLs.

## 9. Try it Yourself

Add click-count tracking (increment a counter on each lookup). Also add an
expiry timestamp so short links expire after a set time. Test both.