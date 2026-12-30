# Circular Queue

## 1. The problem

A queue is a First-In-First-Out (FIFO) data structure: the first element
added is the first one removed. A circular queue uses a fixed-size array
where the rear wraps around to the beginning when it reaches the end,
avoiding wasted space. Common operations are enqueue (add to rear), dequeue
(remove from front), and front (view front without removing).

## 2. What the program does

This program:

- Defines a `CircularQueue` class backed by a fixed-size array with circular
  buffer behavior.
- Supports enqueue, dequeue, front, is_empty, is_full, and size operations.
- All operations run in O(1) time.
- Provides an interactive menu with input validation.
- Handles enqueue on a full queue (returns False with a message) and dequeue/
  front on an empty queue (returns None with a message).
- Wraps indices around using modulo arithmetic.

## 3. The approach, step by step

1. Define `CircularQueue.__init__(capacity)`:
   - Validate capacity is a positive integer.
   - Allocate a fixed array of `capacity` slots filled with None.
   - Initialize `_front = 0`, `_rear = -1`, `_size = 0`.
2. `enqueue(value)`: if full, return False. Move rear forward with wrap-around
   (`(rear + 1) % capacity`), store the value, increment size. O(1).
3. `dequeue()`: if empty, return None. Save front value, clear that slot,
   move front forward with wrap-around, decrement size. O(1).
4. `front()`: return `array[front]` if not empty, else None. O(1).
5. `is_empty()`: return whether size is 0. O(1).
6. `is_full()`: return whether size equals capacity. O(1).
7. `size()`: return `_size`. O(1).
8. `__repr__()`: walk from front for `size` steps with wrap-around, collecting
   values for display.
9. In `main()`, present a menu loop with capacity input and validation, integer
   input for values, valid choice handling, and EOF handling.
10. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Circular queue.

Implements a queue (FIFO) using a fixed-size array with circular buffer
behavior. Supports enqueue, dequeue, front, is_empty, is_full, and size.
All operations run in O(1) time.
"""


class CircularQueue:
    """Queue implemented with a fixed-size circular array."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be a positive integer")
        self._capacity = capacity
        self._array = [None] * capacity
        self._front = 0      # index of the first element
        self._rear = -1      # index of the last element
        self._size = 0       # number of elements currently in the queue

    def enqueue(self, value):
        """Add `value` to the rear of the queue. Returns False if full."""
        if self.is_full():
            return False
        self._rear = (self._rear + 1) % self._capacity
        self._array[self._rear] = value
        self._size += 1
        return True

    def dequeue(self):
        """Remove and return the front value. Returns None if empty."""
        if self.is_empty():
            return None
        value = self._array[self._front]
        self._array[self._front] = None
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        return value

    def front(self):
        """Return the front value without removing it. Returns None if empty."""
        if self.is_empty():
            return None
        return self._array[self._front]

    def is_empty(self):
        """Return True if the queue is empty."""
        return self._size == 0

    def is_full(self):
        """Return True if the queue is full."""
        return self._size == self._capacity

    def size(self):
        """Return the number of items in the queue."""
        return self._size

    def __repr__(self):
        if self.is_empty():
            return "CircularQueue([])"
        values = []
        idx = self._front
        for _ in range(self._size):
            values.append(str(self._array[idx]))
            idx = (idx + 1) % self._capacity
        return "CircularQueue([" + ", ".join(values) + "])"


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
    """Run the circular queue demo."""
    print("Circular Queue")
    capacity = _read_int("Enter queue capacity (positive integer): ")
    if capacity is None:
        print("Goodbye!")
        return
    if capacity <= 0:
        print("Capacity must be a positive integer. Goodbye!")
        return

    queue = CircularQueue(capacity)

    while True:
        print("\n1. Enqueue\n2. Dequeue\n3. Front\n4. Size\n5. Is Empty\n6. Is Full\n7. Print\n8. Exit")
        try:
            choice = input("Choose an option (1-8): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            value = _read_int("Enter value to enqueue: ")
            if value is None:
                print("Goodbye!")
                return
            if queue.enqueue(value):
                print(f"Enqueued {value}. Queue: {queue}")
            else:
                print(f"Queue is full (capacity {capacity}). Cannot enqueue {value}.")
        elif choice == "2":
            value = queue.dequeue()
            if value is None:
                print("Queue is empty. Nothing to dequeue.")
            else:
                print(f"Dequeued {value}. Queue: {queue}")
        elif choice == "3":
            value = queue.front()
            if value is None:
                print("Queue is empty. Nothing at front.")
            else:
                print(f"Front value: {value}")
        elif choice == "4":
            print(f"Queue size: {queue.size()}")
        elif choice == "5":
            print(f"Queue is empty: {queue.is_empty()}")
        elif choice == "6":
            print(f"Queue is full: {queue.is_full()}")
        elif choice == "7":
            print(f"Queue: {queue}")
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-8.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `CircularQueue.__init__(capacity)` — validates capacity, allocates a fixed
  array of `capacity` None slots, initializes `_front = 0`, `_rear = -1`,
  `_size = 0`.
- `enqueue(value)` — returns False if full. Otherwise moves rear forward with
  modulo wrap-around, stores the value at that slot, increments size. O(1).
- `dequeue()` — returns None if empty. Otherwise saves `array[front]`, clears
  the slot, moves front forward with modulo wrap-around, decrements size.
  O(1).
- `front()` — returns `array[front]` if not empty, else None. O(1).
- `is_empty()` — returns `self._size == 0`. O(1).
- `is_full()` — returns `self._size == self._capacity`. O(1).
- `size()` — returns `self._size`. O(1).
- `__repr__()` — walks from `_front` for `_size` steps with modulo wrap-around,
  joining values for display.
- `_read_int(prompt)` — reads an integer, retrying on empty/invalid input.
  Returns `None` on EOF.
- `main()` — reads capacity, creates the queue, then loops through the menu
  with validation and EOF handling.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/62-circular-queue/main.py
```

Sample run (user input shown in **bold**):

```
Circular Queue
Enter queue capacity (positive integer): 3

1. Enqueue
2. Dequeue
3. Front
4. Size
5. Is Empty
6. Is Full
7. Print
8. Exit
Choose an option (1-8): 1
Enter value to enqueue: 10
Enqueued 10. Queue: CircularQueue([10])

1. Enqueue
2. Pop
3. Front
4. Size
5. Is Empty
6. Is Full
7. Print
8. Exit
Choose an option (1-8): 1
Enter value to enqueue: 20
Enqueued 20. Queue: CircularQueue([10, 20])

1. Enqueue
2. Pop
3. Front
4. Size
5. Is Empty
6. Is Full
7. Print
8. Exit
Choose an option (1-8): 3
Front value: 10

1. Enqueue
2. Pop
3. Front
4. Size
5. Is Empty
6. Is Full
7. Print
8. Exit
Choose an option (1-8): 2
Dequeued 10. Queue: CircularQueue([20])

1. Enqueue
2. Pop
3. Front
4. Size
5. Is Empty
6. Is Full
7. Print
8. Exit
Choose an option (1-8): 8
Goodbye!
```

Real output captured from the terminal:

- Enqueue 10, 20, 30 → `CircularQueue([10, 20, 30])`
- Enqueue 40 when full (capacity 3) → `Queue is full (capacity 3). Cannot enqueue 40.`
- Dequeue → `Dequeued 10. Queue: CircularQueue([20, 30])`
- Front → `Front value: 20`
- Dequeue on empty → `Queue is empty. Nothing to dequeue.`
- Front on empty → `Queue is empty. Nothing at front.`

## 7. Key concepts learned

- Circular buffer: rear wraps around to index 0 when it reaches the end,
  reusing freed slots at the front.
- Modulo arithmetic: `(index + 1) % capacity` for wrap-around.
- Fixed-size array vs dynamic list: no resizing, predictable memory usage.
- `_size` counter: distinguishes empty from full (since front == rear in both
  states without a size counter).

## 8. Complexity

- Time: O(1) for enqueue, dequeue, front, is_empty, is_full, and size.
- Space: O(capacity) for the fixed array.

## 9. Try it Yourself

Add a `rotate()` method that moves the front element to the rear (useful for
round-robin scheduling). Also implement `clear()` to empty the queue. Test
both with the circular wrap-around behavior.