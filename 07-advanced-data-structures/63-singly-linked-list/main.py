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