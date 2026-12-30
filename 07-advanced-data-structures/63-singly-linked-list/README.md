# Singly Linked List

## 1. The problem

A singly linked list is a linear data structure where each element (node)
contains a value and a pointer to the next node. Unlike Python's built-in
list (which is an array), elements are not stored contiguously in memory.
Common operations include append (add to end), prepend (add to beginning),
insert (add at position), delete (remove by value), and search.

## 2. What the program does

This program:

- Defines a `Node` class with `value` and `next` pointer.
- Defines a `SinglyLinkedList` class with head and tail pointers plus a size
  counter.
- Supports append, prepend, insert, delete, search, size, is_empty, and
  display operations.
- Provides an interactive menu with input validation.
- Handles edge cases: empty list, inserting at head/tail, deleting the only
  node, deleting a non-existent value, out-of-range insert index.

## 3. The approach, step by step

1. Define `Node` with `value` and `next = None`.
2. Define `SinglyLinkedList` with `head`, `tail`, and `_size`.
3. `append(value)`: create a node; if empty, set both head and tail to it;
   otherwise link `tail.next` to it and update tail. O(1).
4. `prepend(value)`: create a node, point its `next` to head, update head; if
   list was empty, also set tail. O(1).
5. `insert(index, value)`: validate index; if 0, prepend; if size, append;
   otherwise walk to `index-1`, insert the node between current and
   current.next. O(n).
6. `delete(value)`: if head matches, advance head (update tail if list becomes
   empty); otherwise walk to find the node before the target, bypass it,
   update tail if deleting the last node. O(n).
7. `search(value)`: walk the list comparing values. O(n).
8. `size()` / `is_empty()`: return `_size` or check `head is None`. O(1).
9. `to_list()` / `__repr__()`: walk the list collecting values for display.
10. In `main()`, present a menu loop with validation and EOF handling.
11. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Singly linked list.

Implements a singly linked list with append, prepend, insert, delete,
search, and display operations. All operations use only the standard library.
"""


class Node:
    """A node in the singly linked list."""

    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    """Singly linked list with head and tail pointers."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self, value):
        """Add `value` to the end of the list. O(1)."""
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def prepend(self, value):
        """Add `value` to the beginning of the list. O(1)."""
        node = Node(value)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node
        self._size += 1

    def insert(self, index, value):
        """Insert `value` at `index` (0-based). Returns False if out of range."""
        if index < 0 or index > self._size:
            return False
        if index == 0:
            self.prepend(value)
            return True
        if index == self._size:
            self.append(value)
            return True
        node = Node(value)
        current = self.head
        for _ in range(index - 1):
            current = current.next
        node.next = current.next
        current.next = node
        self._size += 1
        return True

    def delete(self, value):
        """Delete the first node with `value`. Returns True if deleted."""
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self._size -= 1
            return True
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                if current.next is None:
                    self.tail = current
                self._size -= 1
                return True
            current = current.next
        return False

    def search(self, value):
        """Return True if `value` is in the list, False otherwise."""
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def size(self):
        """Return the number of nodes in the list."""
        return self._size

    def is_empty(self):
        """Return True if the list is empty."""
        return self.head is None

    def to_list(self):
        """Return a Python list of all values in order."""
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def __repr__(self):
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.value))
            current = current.next
        return " -> ".join(values) if values else "Empty"


def _read_int(prompt):
    """Read an integer from input, retrying on invalid input."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            print("Input ended.")
            return None
        line = line.strip()
        if line == "":
            print("Input cannot be empty. Please enter an integer.")
            continue
        try:
            return int(line)
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    """Run the singly linked list demo."""
    print("Singly Linked List")
    lst = SinglyLinkedList()

    while True:
        print("\n1. Append\n2. Prepend\n3. Insert\n4. Delete\n5. Search\n"
              "6. Size\n7. Is Empty\n8. Display\n9. Exit")
        try:
            choice = input("Choose an option (1-9): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            value = _read_int("Enter value to append: ")
            if value is None:
                print("Goodbye!")
                return
            lst.append(value)
            print(f"Appended {value}. List: {lst}")
        elif choice == "2":
            value = _read_int("Enter value to prepend: ")
            if value is None:
                print("Goodbye!")
                return
            lst.prepend(value)
            print(f"Prepended {value}. List: {lst}")
        elif choice == "3":
            index = _read_int("Enter index (0-based): ")
            if index is None:
                print("Goodbye!")
                return
            value = _read_int("Enter value to insert: ")
            if value is None:
                print("Goodbye!")
                return
            if lst.insert(index, value):
                print(f"Inserted {value} at index {index}. List: {lst}")
            else:
                print(f"Index {index} out of range (size {lst.size()}).")
        elif choice == "4":
            value = _read_int("Enter value to delete: ")
            if value is None:
                print("Goodbye!")
                return
            if lst.delete(value):
                print(f"Deleted {value}. List: {lst}")
            else:
                print(f"Value {value} not found in list.")
        elif choice == "5":
            value = _read_int("Enter value to search: ")
            if value is None:
                print("Goodbye!")
                return
            if lst.search(value):
                print(f"Value {value} found in list.")
            else:
                print(f"Value {value} not found in list.")
        elif choice == "6":
            print(f"List size: {lst.size()}")
        elif choice == "7":
            print(f"List is empty: {lst.is_empty()}")
        elif choice == "8":
            print(f"List: {lst}")
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-9.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `Node.__init__(value)` — creates a node with `value` and `next = None`.
- `SinglyLinkedList.__init__` — initializes `head = None`, `tail = None`,
  `_size = 0`.
- `append(value)` — if empty, sets both head and tail to the new node;
  otherwise links `tail.next` to the new node and updates tail. O(1).
- `prepend(value)` — points the new node's `next` to head, updates head; if
  the list was empty, also sets tail. O(1).
- `insert(index, value)` — validates index; delegates to prepend/append for
  edge cases; otherwise walks to index-1 and splices the new node in. O(n).
- `delete(value)` — if head matches, advances head (updates tail if list
  becomes empty); otherwise walks to find the predecessor and bypasses the
  target node, updating tail if the last node is deleted. O(n).
- `search(value)` — walks the list comparing each value. O(n).
- `size()` / `is_empty()` — O(1) using `_size` counter and `head is None`.
- `__repr__()` — walks from head collecting values, joins with ` -> `, or
  returns `"Empty"` for an empty list.
- `_read_int(prompt)` — reads an integer, retrying on empty/invalid input.
  Returns `None` on EOF.
- `main()` — menu loop: append/prepend/insert/delete/search/size/empty/display/exit.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/63-singly-linked-list/main.py
```

Sample run (user input shown in **bold**):

```
Singly Linked List

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display
9. Exit
Choose an option (1-9): 1
Enter value to append: 10
Appended 10. List: 10

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display
9. Exit
Choose an option (1-9): 1
Enter value to append: 20
Appended 20. List: 10 -> 20

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display
9. Exit
Choose an option (1-9): 2
Enter value to prepend: 5
Prepended 5. List: 5 -> 10 -> 20

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display
9. Exit
Choose an option (1-9): 4
Enter value to delete: 10
Deleted 10. List: 5 -> 20

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display
9. Exit
Choose an option (1-9): 5
Enter value to search: 20
Value 20 found in list.

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display
9. Exit
Choose an option (1-9): 9
Goodbye!
```

Real output captured from the terminal:

- Append 10, 20 → `List: 10 -> 20`
- Prepend 5 → `List: 5 -> 10 -> 20`
- Insert 99 at index 1 → `Inserted 99 at index 1. List: 5 -> 99 -> 10 -> 20`
- Delete 10 → `Deleted 10. List: 5 -> 99 -> 20`
- Delete non-existent 999 → `Value 999 not found in list.`
- Search 20 → `Value 20 found in list.` / Search 999 → `Value 999 not found in list.`
- Insert at out-of-range index → `Index 5 out of range (size 2).`

## 7. Key concepts learned

- Node-based structure: each node holds a value and a reference to the next
  node, not contiguous memory like a Python list.
- Head/tail pointers: append is O(1) with a tail pointer; without it, append
  would be O(n).
- Pointer manipulation: updating `next` references during insert/delete.
- Edge cases: empty list, single-node list, deleting head/tail, out-of-range
  indices.

## 8. Complexity

- Time: append O(1), prepend O(1), insert O(n), delete O(n), search O(n),
  size O(1), is_empty O(1).
- Space: O(n) for n nodes.

## 9. Try it Yourself

Add a `reverse()` method that reverses the list in place by iterating and
flipping `next` pointers. Also add `get(index)` to retrieve the value at a
given index. Test both.