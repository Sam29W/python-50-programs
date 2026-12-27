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