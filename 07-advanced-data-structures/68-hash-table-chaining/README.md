# Hash Table (Separate Chaining)

## 1. The problem

A hash table maps keys to values using a hash function. When two keys hash to
the same bucket (a collision), separate chaining stores multiple entries in
the same bucket as a list. The table resizes (doubles capacity) when the load
factor exceeds a threshold to keep operations fast.

## 2. What the program does

This program:

- Defines a `HashTable` class using Python's built-in `hash()` and separate
  chaining (buckets as lists of `(key, value)` tuples).
- Supports put (insert/update), get, remove, contains, size, is_empty,
  capacity, and load factor operations.
- Automatically resizes (doubles capacity) when load factor > 0.7.
- Provides an interactive menu with input validation.
- Handles missing keys gracefully (get/remove return None with a message).
- Rejects empty keys with a friendly message.

## 3. The approach, step by step

1. Define `HashTable.__init__(capacity=8)`: validate capacity, create
   `capacity` empty buckets, initialize `_size = 0`.
2. `_index(key)`: return `hash(key) % self._capacity`.
3. `_rehash()`: double capacity, create new buckets, re-insert all entries.
4. `put(key, value)`: find bucket; if key exists, update its value; otherwise
   append `(key, value)` and increment size. If load factor > 0.7, rehash.
5. `get(key)`: find bucket; scan for key; return value or None.
6. `remove(key)`: find bucket; scan for key; delete the entry, decrement
   size, return value; or None if not found.
7. `contains(key)`: return whether `get(key)` is not None.
8. `size()` / `is_empty()` / `capacity()` / `load_factor()`: O(1) attribute
   accessors.
9. `__repr__()`: format all key-value pairs as `{key: value, ...}`.
10. In `main()`, present a menu loop with validation and EOF handling.
11. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Hash table with separate chaining.

Implements a hash table using Python's built-in hash() and separate chaining
(buckets as Python lists) to resolve collisions. Supports put, get, remove,
contains, size, and load factor reporting with automatic resizing.
"""


class HashTable:
    """Hash table with separate chaining."""

    def __init__(self, capacity=8):
        if capacity <= 0:
            raise ValueError("Capacity must be a positive integer")
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        """Return the bucket index for `key`."""
        return hash(key) % self._capacity

    def _rehash(self):
        """Double the capacity and redistribute all entries."""
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)

    def put(self, key, value):
        """Insert or update `key` with `value`. Resizes if load factor > 0.7."""
        idx = self._index(key)
        bucket = self._buckets[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)  # Update existing
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / self._capacity > 0.7:
            self._rehash()

    def get(self, key):
        """Return the value for `key`, or None if not present."""
        idx = self._index(key)
        for k, v in self._buckets[idx]:
            if k == key:
                return v
        return None

    def remove(self, key):
        """Remove `key` and return its value, or None if not present."""
        idx = self._index(key)
        bucket = self._buckets[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return v
        return None

    def contains(self, key):
        """Return True if `key` is in the table, False otherwise."""
        return self.get(key) is not None

    def size(self):
        """Return the number of entries in the table."""
        return self._size

    def is_empty(self):
        """Return True if the table is empty."""
        return self._size == 0

    def capacity(self):
        """Return the current number of buckets."""
        return self._capacity

    def load_factor(self):
        """Return the current load factor (size / capacity)."""
        return self._size / self._capacity

    def __repr__(self):
        pairs = []
        for bucket in self._buckets:
            for k, v in bucket:
                pairs.append(f"{k!r}: {v!r}")
        return "{" + ", ".join(pairs) + "}"


def main():
    """Run the hash table demo."""
    print("Hash Table (Separate Chaining)")
    table = HashTable()

    while True:
        print("\n1. Put\n2. Get\n3. Remove\n4. Contains\n5. Size\n"
              "6. Is Empty\n7. Capacity\n8. Load Factor\n9. Print\n10. Exit")
        try:
            choice = input("Choose an option (1-10): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            try:
                key = input("Enter key: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if key == "":
                print("Key cannot be empty.")
                continue
            try:
                value = input("Enter value: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            table.put(key, value)
            print(f"Put {key!r} -> {value!r}. Table: {table}")
        elif choice == "2":
            try:
                key = input("Enter key: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if key == "":
                print("Key cannot be empty.")
                continue
            value = table.get(key)
            if value is None:
                print(f"Key {key!r} not found.")
            else:
                print(f"{key!r} -> {value!r}")
        elif choice == "3":
            try:
                key = input("Enter key: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if key == "":
                print("Key cannot be empty.")
                continue
            value = table.remove(key)
            if value is None:
                print(f"Key {key!r} not found.")
            else:
                print(f"Removed {key!r} -> {value!r}. Table: {table}")
        elif choice == "4":
            try:
                key = input("Enter key: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if key == "":
                print("Key cannot be empty.")
                continue
            print(f"Contains {key!r}: {table.contains(key)}")
        elif choice == "5":
            print(f"Table size: {table.size()}")
        elif choice == "6":
            print(f"Table is empty: {table.is_empty()}")
        elif choice == "7":
            print(f"Table capacity: {table.capacity()}")
        elif choice == "8":
            print(f"Load factor: {table.load_factor():.2f}")
        elif choice == "9":
            print(f"Table: {table}")
        elif choice == "10":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-10.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `HashTable.__init__(capacity=8)` — validates capacity, creates `capacity`
  empty bucket lists, initializes `_size = 0`.
- `_index(key)` — returns `hash(key) % self._capacity` for bucket placement.
- `_rehash()` — doubles capacity, creates fresh buckets, re-inserts all
  existing entries using `put` (which recomputes indices).
- `put(key, value)` — scans the bucket for the key; if found, updates the
  value; otherwise appends `(key, value)` and increments size. If load factor
  exceeds 0.7, triggers `_rehash()`.
- `get(key)` — scans the bucket for the key; returns its value or None.
- `remove(key)` — scans the bucket; deletes the entry, decrements size,
  returns the value; or None if not found.
- `contains(key)` — returns `self.get(key) is not None`.
- `size()` / `is_empty()` / `capacity()` / `load_factor()` — O(1) accessors.
- `__repr__()` — iterates all buckets, collects `"key: value"` pairs, wraps
  in `{...}`.
- `main()` — menu loop: put/get/remove/contains/size/empty/capacity/load
  factor/print/exit with validation and EOF handling.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/68-hash-table-chaining/main.py
```

Sample run (user input shown in **bold**):

```
Hash Table (Separate Chaining)

1. Put
2. Get
3. Remove
4. Contains
5. Size
6. Is Empty
7. Capacity
8. Load Factor
9. Print
10. Exit
Choose an option (1-10): 1
Enter key: apple
Enter value: fruit
Put 'apple' -> 'fruit'. Table: {'apple': 'fruit'}

1. Put
2. Get
3. Remove
4. Contains
5. Size
6. Is Empty
7. Capacity
8. Load Factor
9. Print
10. Exit
Choose an option (1-10): 1
Enter key: banana
Enter value: yellow
Put 'banana' -> 'yellow'. Table: {'apple': 'fruit', 'banana': 'yellow'}

1. Put
2. Get
3. Remove
4. Contains
5. Size
6. Is Empty
7. Capacity
8. Load Factor
9. Print
10. Exit
Choose an option (1-10): 2
Enter key: apple
'apple' -> 'fruit'

1. Put
2. Get
3. Remove
4. Contains
5. Size
6. Is Empty
7. Capacity
8. Load Factor
9. Print
10. Exit
Choose an option (1-10): 4
Enter key: grape
Contains 'grape': False

1. Put
2. Get
3. Remove
4. Contains
5. Size
6. Is Empty
7. Capacity
8. Load Factor
9. Print
10. Exit
Choose an option (1-10): 3
Enter key: banana
Removed 'banana' -> 'yellow'. Table: {'apple': 'fruit'}

1. Put
2. Get
3. Remove
4. Contains
5. Size
6. Is Empty
7. Capacity
8. Load Factor
9. Print
10. Exit
Choose an option (1-10): 10
Goodbye!
```

Real output captured from the terminal:

- Put apple/fruit → `Table: {'apple': 'fruit'}`
- Put banana/yellow → `Table: {'apple': 'fruit', 'banana': 'yellow'}`
- Get apple → `'apple' -> 'fruit'`
- Get grape → `Key 'grape' not found.`
- Contains apple → `Contains 'apple': True` / Contains grape → `Contains 'grape': False`
- Remove banana → `Removed 'banana' -> 'yellow'. Table: {'apple': 'fruit'}`
- Load factor → `Load factor: 0.12` (varies with capacity/size)
- Empty key → `Key cannot be empty.`

## 7. Key concepts learned

- Hash function: `hash(key) % capacity` maps keys to bucket indices.
- Separate chaining: each bucket is a list of `(key, value)` pairs; collisions
  are handled by storing multiple entries in the same bucket.
- Load factor: `size / capacity`; when it exceeds 0.7, the table doubles in
  size and rehashes all entries.
- Resizing/rehashing: keeps the average chain length short, preserving
  O(1) average-case operations.

## 8. Complexity

- Average Time: put O(1), get O(1), remove O(1), contains O(1).
- Worst-case Time: O(n) when all keys hash to the same bucket.
- Space: O(capacity + n) for buckets plus entries.

## 9. Try it Yourself

Add support for integer keys (not just strings) and test that `hash()` works
consistently. Also add a `keys()` method that returns all keys in the table,
and a `clear()` method that empties it. Test both.