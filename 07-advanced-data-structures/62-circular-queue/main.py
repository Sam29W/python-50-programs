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