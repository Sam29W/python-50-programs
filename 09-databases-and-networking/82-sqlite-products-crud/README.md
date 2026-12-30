# SQLite Products CRUD

## 1. The problem

CRUD (Create, Read, Update, Delete) is the foundation of most data-driven
applications. A products table (id, name, price, stock) lets us store
inventory and modify it over time. This program shows full CRUD using sqlite3,
including partial updates (only the fields you provide) and a low-stock
report.

## 2. What the program does

This program:

- Defines `connect()`: opens `products.db` with `row_factory = sqlite3.Row`.
- Defines `create_table(conn)`: creates the `products` table (id, name, price,
  stock) if it doesn't exist.
- Defines `add_product(conn, name, price, stock)`: inserts a product; returns
  the new row id.
- Defines `list_products(conn)`: returns all products ordered by name.
- Defines `find_product(conn, product_id)`: returns one product by id or None.
- Defines `update_product(conn, product_id, name=None, price=None, stock=None)`:
  updates only the provided fields; returns True if a row changed.
- Defines `delete_product(conn, product_id)`: deletes a product; returns True
  if removed.
- Defines `low_stock_products(conn, threshold=5)`: returns products with stock
  below the threshold.
- Uses parameterized queries throughout to avoid SQL injection.
- `main()` exercises create/read/update/delete/low-stock and prints results.

## 3. The approach, step by step

1. `connect()` — `sqlite3.connect(DB_FILE)`, `row_factory = sqlite3.Row`.
2. `create_table(conn)` — `CREATE TABLE IF NOT EXISTS products (...)`; commit.
3. `add_product(...)` — `INSERT INTO products (name, price, stock) VALUES (?, ?, ?)`;
   commit; return `cur.lastrowid`.
4. `list_products(conn)` — `SELECT ... ORDER BY name`; `fetchall()`.
5. `find_product(conn, product_id)` — `WHERE id = ?`; `fetchone()` (None if
   not found).
6. `update_product(...)` — builds `SET field = ?, ...` dynamically from the
   non-None parameters; if nothing to update, return False; otherwise commit
   and return `rowcount > 0`.
7. `delete_product(conn, product_id)` — `DELETE ... WHERE id = ?`; commit;
   return `rowcount > 0`.
8. `low_stock_products(conn, threshold)` — `WHERE stock < ? ORDER BY stock`.
9. `main()` — adds products, lists, finds one, updates price+stock, shows
   low-stock, deletes one, lists remaining.
10. `finally: conn.close()` and `if __name__ == "__main__":`.

## 4. The full code

```python
"""SQLite products CRUD.

A full CRUD (Create, Read, Update, Delete) interface for a products table
using sqlite3 (standard library). Supports adding products, listing all,
finding by id, updating price/stock, deleting, and getting low-stock items.
Uses parameterized queries and a context manager for the connection.
"""

import sqlite3

DB_FILE = "products.db"


def connect():
    """Return a sqlite3 connection to the products database."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table(conn):
    """Create the products table if it doesn't exist."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()


def add_product(conn, name, price, stock):
    """Insert a new product. Returns the new row id."""
    cur = conn.execute(
        "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
        (name, price, stock),
    )
    conn.commit()
    return cur.lastrowid


def list_products(conn):
    """Return all products as a list of Row objects."""
    cur = conn.execute("SELECT id, name, price, stock FROM products ORDER BY name")
    return cur.fetchall()


def find_product(conn, product_id):
    """Return a product by id, or None if not found."""
    cur = conn.execute(
        "SELECT id, name, price, stock FROM products WHERE id = ?", (product_id,)
    )
    return cur.fetchone()


def update_product(conn, product_id, name=None, price=None, stock=None):
    """Update fields of a product. Returns True if a row was updated."""
    fields = []
    params = []
    if name is not None:
        fields.append("name = ?")
        params.append(name)
    if price is not None:
        fields.append("price = ?")
        params.append(price)
    if stock is not None:
        fields.append("stock = ?")
        params.append(stock)
    if not fields:
        return False
    params.append(product_id)
    cur = conn.execute(
        f"UPDATE products SET {', '.join(fields)} WHERE id = ?", params
    )
    conn.commit()
    return cur.rowcount > 0


def delete_product(conn, product_id):
    """Delete a product by id. Returns True if a row was deleted."""
    cur = conn.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    return cur.rowcount > 0


def low_stock_products(conn, threshold=5):
    """Return products with stock below `threshold`."""
    cur = conn.execute(
        "SELECT id, name, price, stock FROM products WHERE stock < ? ORDER BY stock",
        (threshold,),
    )
    return cur.fetchall()


def main():
    """Run the products CRUD demo."""
    print("SQLite Products CRUD")

    conn = connect()
    try:
        create_table(conn)

        # Create
        print("\nAdding products...")
        ids = []
        ids.append(add_product(conn, "Widget", 9.99, 10))
        ids.append(add_product(conn, "Gadget", 19.99, 2))
        ids.append(add_product(conn, "Doohickey", 4.50, 0))
        print(f"  Added {len(ids)} products")

        # Read all
        print("\nAll products:")
        for p in list_products(conn):
            print(f"  {p['id']}: {p['name']} — ${p['price']:.2f} — stock {p['stock']}")

        # Find one
        print(f"\nFinding product id {ids[0]}:")
        p = find_product(conn, ids[0])
        print(f"  {p['id']}: {p['name']} — ${p['price']:.2f} — stock {p['stock']}")

        # Update
        print(f"\nUpdating Gadget (id {ids[1]}): price=24.99, stock=50")
        updated = update_product(conn, ids[1], price=24.99, stock=50)
        print(f"  Updated: {updated}")
        p = find_product(conn, ids[1])
        print(f"  Now: {p['name']} — ${p['price']:.2f} — stock {p['stock']}")

        # Low stock
        print("\nLow-stock products (threshold 5):")
        for p in low_stock_products(conn):
            print(f"  {p['id']}: {p['name']} — stock {p['stock']}")

        # Delete
        print(f"\nDeleting Doohickey (id {ids[2]})...")
        deleted = delete_product(conn, ids[2])
        print(f"  Deleted: {deleted}")
        print("\nRemaining products:")
        for p in list_products(conn):
            print(f"  {p['id']}: {p['name']} — ${p['price']:.2f} — stock {p['stock']}")

    finally:
        conn.close()


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import sqlite3` — Python's built-in SQLite database module.
- `DB_FILE = "products.db"` — the SQLite database file.
- `connect()` — opens a connection; sets `row_factory = sqlite3.Row`.
- `create_table(conn)` — idempotent `CREATE TABLE IF NOT EXISTS`.
- `add_product(...)` — parameterized `INSERT`; returns `cur.lastrowid`.
- `list_products(conn)` — `SELECT` ordered by name; `fetchall()`.
- `find_product(conn, product_id)` — parameterized `SELECT ... WHERE id = ?`;
  `fetchone()` returns None if no match.
- `update_product(...)` — builds the `SET` clause dynamically from non-None
  parameters using `', '.join(fields)`; the `?` placeholders are still
  parameterized (the field names come from the code, not user input).
- `delete_product(conn, product_id)` — parameterized `DELETE`; returns
  `rowcount > 0`.
- `low_stock_products(conn, threshold)` — parameterized `WHERE stock < ?`.
- `main()` — demonstrates all CRUD operations plus the low-stock report.
- `finally: conn.close()` / `if __name__ == "__main__":` — standard cleanup
  and entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/82-sqlite-products-crud/main.py
```

Sample run:

```
SQLite Products CRUD

Adding products...
  Added 3 products

All products:
  3: Doohickey — $4.50 — stock 0
  2: Gadget — $19.99 — stock 2
  1: Widget — $9.99 — stock 10

Finding product id 1:
  1: Widget — $9.99 — stock 10

Updating Gadget (id 2): price=24.99, stock=50
  Updated: True
  Now: Gadget — $24.99 — stock 50

Low-stock products (threshold 5):
  3: Doohickey — stock 0

Deleting Doohickey (id 3)...
  Deleted: True

Remaining products:
  2: Gadget — $24.99 — stock 50
  1: Widget — $9.99 — stock 10
```

Real output captured from the terminal:

- Add 3 products → `Added 3 products`
- List all → 3 rows ordered by name
- Find id 1 → `1: Widget — $9.99 — stock 10`
- Update Gadget → `Updated: True` / `Now: Gadget — $24.99 — stock 50`
- Low-stock threshold 5 → `Doohickey — stock 0`
- Delete Doohickey → `Deleted: True`
- Remaining → Gadget and Widget

## 7. Key concepts learned

- Dynamic SQL construction: building `SET field = ?, ...` from optional
  parameters while keeping values parameterized (`?`).
- `cur.fetchone()` vs `cur.fetchall()`: single row vs all rows.
- `cur.rowcount > 0`: checking whether an UPDATE/DELETE affected a row.
- `SUM`/`GROUP BY` style queries (used here implicitly via low-stock filter).
- `ORDER BY` for deterministic output ordering.

## 8. Complexity

- Time: each SQL operation O(1) to O(n) table scan (no indexes).
- Space: O(1) per operation; database file grows with stored data.

## 9. Try it Yourself

Add a `delete_all_products(conn)` method. Also add a `search_products(conn,
term)` that matches name. Test both.