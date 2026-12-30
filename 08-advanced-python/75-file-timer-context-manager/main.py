"""File timer context manager.

A context manager that times a block of code and writes the elapsed time to
a file. Can be used as a class-based context manager (__enter__/__exit__) or
via contextlib.contextmanager. Prints the elapsed time and appends it to a
log file.
"""

import time
import os
from contextlib import contextmanager


class FileTimer:
    """Class-based context manager that times a block and logs to a file.

    Args:
        filename: path to the log file where elapsed times are appended.
        label: descriptive label for this timed block (printed and logged).
    """

    def __init__(self, filename, label="block"):
        self.filename = filename
        self.label = label
        self.start = None
        self.elapsed = None

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        end = time.perf_counter()
        self.elapsed = end - self.start
        # Append the timing result to the log file
        with open(self.filename, "a", encoding="utf-8") as f:
            f.write(f"{self.label}: {self.elapsed:.6f} seconds\n")
        print(f"[FileTimer] {self.label}: {self.elapsed:.6f} seconds")
        # Return False to propagate any exception that occurred in the block
        return False


@contextmanager
def file_timer(filename, label="block"):
    """Generator-based context manager that times a block and logs to a file.

    Args:
        filename: path to the log file where elapsed times are appended.
        label: descriptive label for this timed block.
    """
    start = time.perf_counter()
    try:
        yield
    finally:
        end = time.perf_counter()
        elapsed = end - start
        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"{label}: {elapsed:.6f} seconds\n")
        print(f"[file_timer] {label}: {elapsed:.6f} seconds")


def main():
    """Run the file timer context manager demo."""
    print("File Timer Context Manager")
    log_file = "timer_log.txt"

    # Remove old log if present for a clean demo
    if os.path.exists(log_file):
        os.remove(log_file)

    # Class-based context manager
    print("\nUsing class-based FileTimer:")
    with FileTimer(log_file, "class-based"):
        total = 0
        for i in range(100000):
            total += i
        print(f"  Computed sum: {total}")

    # Generator-based context manager
    print("\nUsing generator-based file_timer:")
    with file_timer(log_file, "generator-based"):
        total = 0
        for i in range(100000):
            total += i * i
        print(f"  Computed sum: {total}")

    # Show the log file contents
    print(f"\nContents of {log_file}:")
    with open(log_file, "r", encoding="utf-8") as f:
        print(f.read(), end="")


if __name__ == "__main__":
    main()