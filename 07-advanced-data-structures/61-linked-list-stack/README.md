# Linked-List Stack

## 1. The problem

A stack is a Last-In-First-Out (LIFO) data structure: the last element added
is the first one removed. Common operations are push (add to top), pop
(remove from top), and peek (view top without removing). This program
implements a stack using a singly linked list instead of Python's built-in
list, showing how the underlying pointers work.

## 2. What the program does

This program:

- Defines a `Node` class for singly linked list nodes.
- Defines a `Stack` class backed by a linked list with push, pop, peek,
  is_empty, and size operations.
- All stack operations run in O(1) time.
- Provides an interactive menu to push, pop, peek, check size/emptiness,
  print the stack, and exit.
- Handles popping or peeking an empty stack gracefully (prints a message,
  returns None).
- Handles invalid menu choices and invalid integer input with friendly
  messages.

## 3. The approach, step by step

1. Define `Node` with a `value` and a `next` pointer.
2. Define `Stack` with `_top` (head of the list) and `_size` counter.
3. `push(value)`: create a new node, point its `next` to the current top,
   then make it the new top. O(1).
4. `pop()`: if empty, return None. Otherwise save the top value, move top to
   `top.next`, decrement size, return the saved value. O(1).
5. `peek()`: return `top.value` if not empty, else None. O(1).
6. `is_empty()`: return whether `_top` is None. O(1).
7. `size()`: return `_size`. O(1).
8. `__repr__()`: walk the list from top to bottom, collecting values for a
   readable string.
9. In `main()`, present a menu loop with input validation (integers for push,
   valid choice 1-7, EOF handling).
10. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `Node.__init__(value)` — creates a node with `value` and `next = None`.
- `Stack.__init__` — initializes `_top = None` (empty list) and `_size = 0`.
- `push(value)` — creates a node, sets its `next` to the current top, then
  makes the new node the top. Increments size. O(1).
- `pop()` — returns None if empty. Otherwise saves `top.value`, advances
  `_top` to `top.next`, decrements size, returns saved value. O(1).
- `peek()` — returns `top.value` if not empty, else None. O(1).
- `is_empty()` — returns whether `_top is None`. O(1).
- `size()` — returns `_size`. O(1).
- `__repr__()` — walks from top to bottom collecting values, joins them with
  ` <- ` to show the stack visually (top on the left).
- `_read_int(prompt)` — reads an integer, retrying on empty or invalid input.
  Returns `None` on EOF.
- `main()` — menu loop: push/pop/peek/size/empty/print/exit with input
  validation and EOF handling.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/61-linked-list-stack/main.py
```

Sample run (user input shown in **bold**):

```
Linked-List Stack

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 1
Enter value to push: 10
Pushed 10. Stack: Stack([10])

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 1
Enter value to push: 20
Pushed 20. Stack: Stack([20 <- 10])

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 3
Top value: 20

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 2
Popped 20. Stack: Stack([10])

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 7
Goodbye!
```

Real output captured from the terminal:

- Push 10 → `Pushed 10. Stack: Stack([10])`
- Push 20 → `Pushed 20. Stack: Stack([20 <- 10])` (20 is on top)
- Peek → `Top value: 20`
- Pop → `Popped 20. Stack: Stack([10])`
- Pop on empty stack → `Stack is empty. Nothing to pop.`
- Peek on empty stack → `Stack is empty. Nothing to peek.`
- Invalid choice `9` → `Invalid choice. Please select 1-7.`

## 7. Key concepts learned

- Singly linked list: each node points to the next; the stack top is the
  head of the list.
- LIFO behavior: push adds to the head, pop removes from the head.
- O(1) push/pop: no shifting or resizing needed (unlike a list-based stack
  where pop from the end is O(1) but push may trigger reallocation).
- Pointer manipulation: updating `top.next` links during push/pop.
- `__repr__` for debugging: walking the list to display contents.

## 8. Complexity

- Time: O(1) for push, pop, peek, is_empty, and size.
- Space: O(n) for n nodes in the linked list.

## 9. Try it Yourself

Add a `min()` operation that returns the minimum value in the stack in O(1)
time (maintain a parallel stack of minimums). Also implement `clear()` to
remove all elements. Test both.