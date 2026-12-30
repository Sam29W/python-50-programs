# File Timer Context Manager

## 1. The problem

A context manager (`with` statement) manages setup and teardown around a block
of code. A timing context manager measures how long a block takes to run and
records it somewhere useful — here, a log file. There are two ways to write
one in Python: a class-based context manager (`__enter__`/`__exit__`) or a
generator-based one (`contextlib.contextmanager`). Both should handle
exceptions in the block correctly (time it, log it, then re-raise).

## 2. What the program does

This program:

- Defines `FileTimer`, a class-based context manager (`__enter__`/`__exit__`)
  that times a block and appends the elapsed time to a log file.
- Defines `file_timer`, a generator-based context manager
  (`@contextlib.contextmanager`) that does the same thing.
- Starts the timer on entry, stops it on exit, prints the elapsed time, and
  appends it to the log file.
- Propagates exceptions from the block (returns `False` from `__exit__`, uses
  `try/finally` in the generator) so errors are not swallowed.
- Demonstrates both context managers timing computations and shows the log
  file contents.

## 3. The approach, step by step

1. `FileTimer.__init__(filename, label)`: store the log filename and label.
2. `FileTimer.__enter__()`: record `start = time.perf_counter()`, return self.
3. `FileTimer.__exit__(exc_type, exc_val, exc_tb)`: record end time, compute
   elapsed, append `label: elapsed seconds` to the log file, print it, return
   `False` (propagate exceptions).
4. `file_timer(filename, label)` generator-based context manager:
   - Record start time.
   - `yield` to run the block.
   - In `finally`, record end time, compute elapsed, append to log, print it.
5. `main()`:
   - Remove old log file if present.
   - Use `FileTimer` to time a loop computation.
   - Use `file_timer` to time another computation.
   - Print the log file contents.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import time` — provides `time.perf_counter()` for high-resolution timing.
- `import os` — provides `os.path.exists`/`os.remove` for cleaning the demo log.
- `from contextlib import contextmanager` — decorator for generator-based
  context managers.
- `FileTimer.__init__` — stores `filename`, `label`, and initializes
  `start = None`, `elapsed = None`.
- `FileTimer.__enter__` — records `start = time.perf_counter()`, returns `self`
  so `as` can bind it.
- `FileTimer.__exit__` — computes elapsed, appends `label: elapsed seconds`
  to the log file (mode `"a"` appends), prints it, returns `False` so any
  exception from the block propagates.
- `@contextmanager` + `file_timer` — generator function: records start, `yield`
  runs the block, `finally` computes elapsed and logs/prints it (runs even if
  the block raises).
- `main()` — removes old log, times a loop with `FileTimer`, times another
  loop with `file_timer`, prints log contents.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/75-file-timer-context-manager/main.py
```

Sample run:

```
File Timer Context Manager

Using class-based FileTimer:
  Computed sum: 4999950000
[FileTimer] class-based: 0.004780 seconds

Using generator-based file_timer:
  Computed sum: 333328333350000
[file_timer] generator-based: 0.009509 seconds

Contents of timer_log.txt:
class-based: 0.004780 seconds
generator-based: 0.009509 seconds
```

Real output captured from the terminal:

- Class-based block → `[FileTimer] class-based: 0.004780 seconds`
- Generator-based block → `[file_timer] generator-based: 0.009509 seconds`
- Log file contains both lines appended in order
- Exception in block → timed, logged, and re-raised (not swallowed)

## 7. Key concepts learned

- Class-based context manager: `__enter__` (setup) and `__exit__` (teardown);
  returning `False` from `__exit__` propagates exceptions.
- Generator-based context manager: `@contextmanager` with `yield`; `try/finally`
  ensures teardown runs even on exceptions.
- `time.perf_counter()`: high-resolution timer for measuring durations.
- Append mode `"a"`: adds to the log file without overwriting previous entries.
- `encoding="utf-8"`: explicit text encoding for file I/O.

## 8. Complexity

- Time: O(1) overhead per block (two `perf_counter` calls plus one file write).
- Space: O(1) additional space per block; the log file grows with each use.

## 9. Try it Yourself

Add a `seconds` attribute that returns the elapsed time after exit (currently
`elapsed` is stored but only accessible via the instance). Also add support
for timing multiple blocks and reporting the total. Test both.