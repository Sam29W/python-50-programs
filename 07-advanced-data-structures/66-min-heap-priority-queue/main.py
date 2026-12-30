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