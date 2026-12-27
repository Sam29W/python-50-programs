# Doubly Linked List

## 1. The problem

A doubly linked list is like a singly linked list, but each node has
references to both the next and previous nodes. This allows traversal in
both directions (forward and backward) and makes deletion easier because you
can reach a node's predecessor without walking from the head.

## 2. What the program does

This program:

- Defines a `Node` class with `value`, `prev`, and `next` pointers.
- Defines a `DoublyLinkedList` class with head and tail pointers plus a size
  counter.
- Supports append, prepend, insert, delete, search, size, is_empty, forward
  display, and backward display operations.
- Provides an interactive menu with input validation.
- Handles edge cases: empty list, inserting at head/tail, deleting the only
  node, deleting a non-existent value, out-of-range insert index.
- Backward traversal uses `prev` pointers from the tail.

## 3. The approach, step by step

1. Define `Node` with `value`, `prev = None`, `next = None`.
2. Define `DoublyLinkedList` with `head`, `tail`, and `_size`.
3. `append(value)`: create a node; if empty, set both head and tail; otherwise
   link `node.prev = tail`, `tail.next = node`, update tail. O(1).
4. `prepend(value)`: create a node; if empty, set both head and tail;
   otherwise link `node.next = head`, `head.prev = node`, update head. O(1).
5. `insert(index, value)`: validate index; delegate to prepend/append for
   edge cases; otherwise walk from the closer end (head or tail) to the
   insertion point, splice the node in by adjusting four pointers. O(n).
6. `delete(value)`: walk from head to find the value; adjust `prev.next` and
   `next.prev` to bypass the node; update head/tail if needed. O(n).
7. `search(value)`: walk from head comparing values. O(n).
8. `size()` / `is_empty()`: O(1).
9. `display_forward()` / `display_backward()`: walk from head/tail collecting
   values joined with ` <-> `.
10. In `main()`, present a menu loop with validation and EOF handling.
11. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Doubly linked list.

Implements a doubly linked list where each node has references to both the
next and previous nodes. Supports append, prepend, insert, delete, search,
forward display, backward display, and size operations.
"""


class Node:
    """A node in the doubly linked list."""

    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """Doubly linked list with head and tail pointers."""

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
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self._size += 1

    def prepend(self, value):
        """Add `value` to the beginning of the list. O(1)."""
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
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
        # Walk from the closer end
        if index <= self._size // 2:
            current = self.head
            for _ in range(index):
                current = current.next
        else:
            current = self.tail
            for _ in range(self._size - 1 - index):
                current = current.prev
        node = Node(value)
        node.prev = current.prev
        node.next = current
        current.prev.next = node
        current.prev = node
        self._size += 1
        return True

    def delete(self, value):
        """Delete the first node with `value`. Returns True if deleted."""
        current = self.head
        while current is not None:
            if current.value == value:
                if current.prev is not None:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                if current.next is not None:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev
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

    def display_forward(self):
        """Return a string of values from head to tail."""
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.value))
            current = current.next
        return " <-> ".join(values) if values else "Empty"

    def display_backward(self):
        """Return a string of values from tail to head."""
        values = []
        current = self.tail
        while current is not None:
            values.append(str(current.value))
            current = current.prev
        return " <-> ".join(values) if values else "Empty"

    def __repr__(self):
        return self.display_forward()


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
    """Run the doubly linked list demo."""
    print("Doubly Linked List")
    lst = DoublyLinkedList()

    while True:
        print("\n1. Append\n2. Prepend\n3. Insert\n4. Delete\n5. Search\n"
              "6. Size\n7. Is Empty\n8. Display Forward\n9. Display Backward\n"
              "10. Exit")
        try:
            choice = input("Choose an option (1-10): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            value = _read_int("Enter value to append: ")
            if value is None:
                print("Goodbye!")
                return
            lst.append(value)
            print(f"Appended {value}. Forward: {lst.display_forward()}")
        elif choice == "2":
            value = _read_int("Enter value to prepend: ")
            if value is None:
                print("Goodbye!")
                return
            lst.prepend(value)
            print(f"Prepended {value}. Forward: {lst.display_forward()}")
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
                print(f"Inserted {value} at index {index}. Forward: {lst.display_forward()}")
            else:
                print(f"Index {index} out of range (size {lst.size()}).")
        elif choice == "4":
            value = _read_int("Enter value to delete: ")
            if value is None:
                print("Goodbye!")
                return
            if lst.delete(value):
                print(f"Deleted {value}. Forward: {lst.display_forward()}")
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
            print(f"Forward: {lst.display_forward()}")
        elif choice == "9":
            print(f"Backward: {lst.display_backward()}")
        elif choice == "10":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-10.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `Node.__init__(value)` — creates a node with `value`, `prev = None`,
  `next = None`.
- `DoublyLinkedList.__init__` — initializes `head = None`, `tail = None`,
  `_size = 0`.
- `append(value)` — if empty, sets both head and tail; otherwise links
  `node.prev = tail`, `tail.next = node`, updates tail. O(1).
- `prepend(value)` — if empty, sets both head and tail; otherwise links
  `node.next = head`, `head.prev = node`, updates head. O(1).
- `insert(index, value)` — validates index; delegates to prepend/append for
  edge cases; walks from head or tail (whichever is closer) to the insertion
  point and adjusts four pointers to splice in the node. O(n).
- `delete(value)` — walks from head to find the value; adjusts `prev.next` and
  `next.prev` to bypass; updates head if deleting the first node, tail if
  deleting the last. O(n).
- `search(value)` — walks from head comparing each value. O(n).
- `size()` / `is_empty()` — O(1).
- `display_forward()` — walks from head, joins values with ` <-> `.
- `display_backward()` — walks from tail using `prev` pointers, joins with
  ` <-> `.
- `_read_int(prompt)` — reads an integer, retrying on empty/invalid input.
  Returns `None` on EOF.
- `main()` — menu loop: append/prepend/insert/delete/search/size/empty/display
  forward/display backward/exit.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/64-doubly-linked-list/main.py
```

Sample run (user input shown in **bold**):

```
Doubly Linked List

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display Forward
9. Display Backward
10. Exit
Choose an option (1-10): 1
Enter value to append: 10
Appended 10. Forward: 10

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display Forward
9. Display Backward
10. Exit
Choose an option (1-10): 1
Enter value to append: 20
Appended 20. Forward: 10 <-> 20

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display Forward
9. Display Backward
10. Exit
Choose an option (1-10): 2
Enter value to prepend: 5
Prepended 5. Forward: 5 <-> 10 <-> 20

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display Forward
9. Display Backward
10. Exit
Choose an option (1-10): 9
Backward: 20 <-> 10 <-> 5

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display Forward
9. Display Backward
10. Exit
Choose an option (1-10): 4
Enter value to delete: 10
Deleted 10. Forward: 5 <-> 20

1. Append
2. Prepend
3. Insert
4. Delete
5. Search
6. Size
7. Is Empty
8. Display Forward
9. Display Backward
10. Exit
Choose an option (1-10): 10
Goodbye!
```

Real output captured from the terminal:

- Append 10, 20 → `Forward: 10 <-> 20`
- Backward → `Backward: 20 <-> 10`
- Prepend 5 → `Forward: 5 <-> 10 <-> 20`
- Delete 10 → `Deleted 10. Forward: 5 <-> 20`
- Delete non-existent → `Value 999 not found in list.`
- Insert at out-of-range → `Index 5 out of range (size 2).`

## 7. Key concepts learned

- Bidirectional traversal: each node has both `prev` and `next` pointers,
  allowing forward and backward walking.
- Four-pointer updates: inserting/deleting a node in the middle requires
  adjusting `prev.next` and `next.prev` (plus the new node's own pointers).
- Head/tail maintenance: updating head when prepending/deleting first node,
  tail when appending/deleting last node.
- Walking from the closer end: for insert, walk from head if index is in the
  first half, from tail if in the second half.

## 8. Complexity

- Time: append O(1), prepend O(1), insert O(n), delete O(n), search O(n),
  size O(1), is_empty O(1), display O(n).
- Space: O(n) for n nodes (each node stores two pointers).

## 9. Try it Yourself

Add a `reverse()` method that swaps `prev` and `next` for every node and
swaps head/tail. Also add `get(index)` to retrieve the value at a given index
by walking from the closer end. Test both.