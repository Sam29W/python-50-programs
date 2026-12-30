# Min-Heap Priority Queue

## 1. The problem

A priority queue is a data structure where each element has a priority, and
the element with the highest priority is removed first. In a min-heap, the
smallest value has the highest priority. Common operations are push (add an
element), pop (remove the minimum), and peek (view the minimum without
removing). All heap operations run in O(log n) time.

## 2. What the program does

This program:

- Defines a `MinHeapPriorityQueue` class backed by Python's `heapq` module
  (standard library).
- Supports push, pop, peek, is_empty, and size operations.
- The lowest value always has the highest priority (popped first).
- Provides an interactive menu with input validation.
- Handles popping or peeking an empty queue gracefully.

## 3. The approach, step by step

1. Import `heapq` from the standard library.
2. Define `MinHeapPriorityQueue` with an internal list `_heap`.
3. `push(value)`: use `heapq.heappush(self._heap, value)` to add and
   re-heapify. O(log n).
4. `pop()`: if empty, return None. Otherwise use `heapq.heappop` to remove
   and return the smallest value. O(log n).
5. `peek()`: return `self._heap[0]` (the root/minimum) if not empty, else
   None. O(1).
6. `is_empty()`: return whether the heap list is empty. O(1).
7. `size()`: return `len(self._heap)`. O(1).
8. `__repr__()`: show the internal heap list.
9. In `main()`, present a menu loop with validation and EOF handling.
10. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Min-heap priority queue.

Implements a min-heap priority queue using Python's heapq module (standard
library). Supports push, pop, peek, is_empty, and size operations. The lowest
value always has the highest priority.
"""

import heapq


class MinHeapPriorityQueue:
    """Min-heap backed priority queue."""

    def __init__(self):
        self._heap = []

    def push(self, value):
        """Push `value` onto the heap. O(log n)."""
        heapq.heappush(self._heap, value)

    def pop(self):
        """Remove and return the smallest value. Returns None if empty."""
        if self.is_empty():
            return None
        return heapq.heappop(self._heap)

    def peek(self):
        """Return the smallest value without removing it. Returns None if empty."""
        if self.is_empty():
            return None
        return self._heap[0]

    def is_empty(self):
        """Return True if the queue is empty."""
        return len(self._heap) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._heap)

    def __repr__(self):
        return "MinHeapPriorityQueue(" + str(self._heap) + ")"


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
    """Run the min-heap priority queue demo."""
    print("Min-Heap Priority Queue")
    pq = MinHeapPriorityQueue()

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
            pq.push(value)
            print(f"Pushed {value}. Queue: {pq}")
        elif choice == "2":
            value = pq.pop()
            if value is None:
                print("Queue is empty. Nothing to pop.")
            else:
                print(f"Popped {value} (highest priority). Queue: {pq}")
        elif choice == "3":
            value = pq.peek()
            if value is None:
                print("Queue is empty. Nothing to peek.")
            else:
                print(f"Highest priority value: {value}")
        elif choice == "4":
            print(f"Queue size: {pq.size()}")
        elif choice == "5":
            print(f"Queue is empty: {pq.is_empty()}")
        elif choice == "6":
            print(f"Queue: {pq}")
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import heapq` — Python's standard library module providing heap operations
  on lists.
- `MinHeapPriorityQueue.__init__` — initializes `_heap = []`.
- `push(value)` — calls `heapq.heappush(self._heap, value)`, which inserts
  the value and restores the heap invariant. O(log n).
- `pop()` — returns None if empty; otherwise calls `heapq.heappop` which
  removes and returns the smallest element while restoring the heap.
  O(log n).
- `peek()` — returns `self._heap[0]` (the minimum/root) without removing it,
  or None if empty. O(1).
- `is_empty()` — returns `len(self._heap) == 0`. O(1).
- `size()` — returns `len(self._heap)`. O(1).
- `__repr__()` — shows the internal heap list for debugging.
- `_read_int(prompt)` — reads an integer, retrying on empty/invalid input.
  Returns `None` on EOF.
- `main()` — menu loop: push/pop/peek/size/empty/print/exit with validation
  and EOF handling.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/66-min-heap-priority-queue/main.py
```

Sample run (user input shown in **bold**):

```
Min-Heap Priority Queue

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 1
Enter value to push: 5
Pushed 5. Queue: MinHeapPriorityQueue([5])

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 1
Enter value to push: 3
Pushed 3. Queue: MinHeapPriorityQueue([3, 5])

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 1
Enter value to push: 8
Pushed 8. Queue: MinHeapPriorityQueue([3, 5, 8])

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 1
Enter value to push: 1
Pushed 1. Queue: MinHeapPriorityQueue([1, 3, 8, 5])

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 2
Popped 1 (highest priority). Queue: MinHeapPriorityQueue([3, 5, 8])

1. Push
2. Pop
3. Peek
4. Size
5. Is Empty
6. Print
7. Exit
Choose an option (1-7): 2
Popped 3 (highest priority). Queue: MinHeapPriorityQueue([5, 8])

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

- Push 5, 3, 8, 1 → internal heap `[1, 3, 8, 5]` (heap property: parent <=
  children)
- Pop → `Popped 1 (highest priority)` then `Popped 3` (lowest value always
  first)
- Pop on empty → `Queue is empty. Nothing to pop.`
- Peek on empty → `Queue is empty. Nothing to peek.`

## 7. Key concepts learned

- Min-heap: complete binary tree where each parent is <= its children; the
  root is always the minimum.
- `heapq` module: `heappush` and `heappop` maintain the heap invariant in
  O(log n) time using a list as the underlying storage.
- Priority queue: highest priority = smallest value; useful for task
  scheduling, Dijkstra's algorithm, event simulation.
- Peek vs pop: peek views the minimum without removing it (O(1)).

## 8. Complexity

- Time: push O(log n), pop O(log n), peek O(1), is_empty O(1), size O(1).
- Space: O(n) for n elements in the heap list.

## 9. Try it Yourself

Add a `push_many(values)` method that pushes a list of values using
`heapq.heapify` for O(n) bulk construction. Also add a `pop_all()` method
that returns all values in sorted order by repeatedly popping. Test both.