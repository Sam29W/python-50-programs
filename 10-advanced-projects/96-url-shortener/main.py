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