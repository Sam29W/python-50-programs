"""Linked-list stack.

Implements a stack (LIFO) using a singly linked list. Supports push, pop,
peek, is_empty, and size operations. All operations run in O(1) time.
"""


class Node:
    """A node in the singly linked list."""

    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    """Stack implemented with a singly linked list."""

    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, value):
        """Push `value` onto the top of the stack. O(1)."""
        node = Node(value)
        node.next = self._top
        self._top = node
        self._size += 1

    def pop(self):
        """Remove and return the top value. Returns None if empty."""
        if self._top is None:
            return None
        value = self._top.value
        self._top = self._top.next
        self._size -= 1
        return value

    def peek(self):
        """Return the top value without removing it. Returns None if empty."""
        if self._top is None:
            return None
        return self._top.value

    def is_empty(self):
        """Return True if the stack is empty."""
        return self._top is None

    def size(self):
        """Return the number of items in the stack."""
        return self._size

    def __repr__(self):
        values = []
        current = self._top
        while current is not None:
            values.append(str(current.value))
            current = current.next
        return "Stack([" + " <- ".join(values) + "])"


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
    """Run the linked-list stack demo."""
    print("Linked-List Stack")
    stack = Stack()

    while True:
        print("\n1. Push\n2. Pop\n3. Peek\n4. Size\n5. Is Empty\n6. Print\n7. Exit")
        try:
            choice = input("Choose an option (1-7): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            value = _read_int("Enter value to push: ")
            if value is None:
                print("Goodbye!")
                return
            stack.push(value)
            print(f"Pushed {value}. Stack: {stack}")
        elif choice == "2":
            value = stack.pop()
            if value is None:
                print("Stack is empty. Nothing to pop.")
            else:
                print(f"Popped {value}. Stack: {stack}")
        elif choice == "3":
            value = stack.peek()
            if value is None:
                print("Stack is empty. Nothing to peek.")
            else:
                print(f"Top value: {value}")
        elif choice == "4":
            print(f"Stack size: {stack.size()}")
        elif choice == "5":
            print(f"Stack is empty: {stack.is_empty()}")
        elif choice == "6":
            print(f"Stack: {stack}")
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()