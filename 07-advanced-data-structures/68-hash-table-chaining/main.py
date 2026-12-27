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