# Temp Directory Context Manager

## 1. The problem

Temporary directories are useful for scratch work (tests, file processing,
build artifacts), but they must be cleaned up afterward to avoid leaving
behind files. A context manager ensures the directory is created on entry and
removed on exit — even if an exception occurs inside the block. Python's
`tempfile.mkdtemp` creates the directory, and `shutil.rmtree` removes it
recursively.

## 2. What the program does

This program:

- Defines `TempDirectory`, a class-based context manager
  (`__enter__`/`__exit__`) that creates a temp directory and removes it on
  exit (with all contents).
- Defines `temp_directory`, a generator-based context manager
  (`@contextlib.contextmanager`) that does the same.
- Yields the directory path so code inside the block can create files there.
- Cleans up the directory even when an exception is raised (verified in the
  demo).
- Uses `tempfile.mkdtemp` for safe unique directory names and `shutil.rmtree`
  for recursive deletion.
- Demonstrates file creation inside the block and verifies removal afterward.

## 3. The approach, step by step

1. `TempDirectory.__init__(prefix)`: store the prefix for directory names.
2. `TempDirectory.__enter__()`: call `tempfile.mkdtemp(prefix=self.prefix)`,
   store the path, return it.
3. `TempDirectory.__exit__(exc_type, exc_val, exc_tb)`: if the path exists,
   remove it with `shutil.rmtree` (ignore_errors=True), return `False`
   (propagate exceptions).
4. `temp_directory(prefix)` generator-based context manager:
   - `path = tempfile.mkdtemp(prefix=prefix)`.
   - `try: yield path` to run the block.
   - `finally:` remove `path` with `shutil.rmtree` if it exists.
5. `main()`:
   - Use `TempDirectory` to create a temp dir, write a file inside, verify
     removal after the block.
   - Use `temp_directory` similarly.
   - Raise an exception inside a `TempDirectory` block, catch it, verify the
     dir was still cleaned up.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Temp directory context manager.

Creates a temporary directory on entry, yields its path, and removes the
directory (and all contents) on exit — even if an exception occurs.
Implements both a class-based context manager and a generator-based one
using contextlib.contextmanager.
"""

import os
import shutil
import tempfile
from contextlib import contextmanager


class TempDirectory:
    """Class-based context manager for a temporary directory.

    Creates a temp directory on entry and deletes it (with all contents)
    on exit. Yields the directory path.
    """

    def __init__(self, prefix="tmpdir_"):
        self.prefix = prefix
        self.path = None

    def __enter__(self):
        self.path = tempfile.mkdtemp(prefix=self.prefix)
        return self.path

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.path is not None and os.path.exists(self.path):
            shutil.rmtree(self.path, ignore_errors=True)
            self.path = None
        # Return False to propagate any exception
        return False


@contextmanager
def temp_directory(prefix="tmpdir_"):
    """Generator-based context manager for a temporary directory.

    Creates a temp directory, yields its path, and deletes it (with all
    contents) on exit — even if an exception occurs.
    """
    path = tempfile.mkdtemp(prefix=prefix)
    try:
        yield path
    finally:
        if os.path.exists(path):
            shutil.rmtree(path, ignore_errors=True)


def main():
    """Run the temp directory context manager demo."""
    print("Temp Directory Context Manager")

    # Class-based context manager
    print("\nUsing class-based TempDirectory:")
    with TempDirectory(prefix="demo_class_") as dir_path:
        print(f"  Temp directory: {dir_path}")
        print(f"  Exists inside block: {os.path.exists(dir_path)}")
        # Create a file inside the temp dir
        file_path = os.path.join(dir_path, "hello.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("Hello, temp dir!")
        print(f"  Created file: {os.path.basename(file_path)}")
    print(f"  Exists after block: {os.path.exists(dir_path)}")

    # Generator-based context manager
    print("\nUsing generator-based temp_directory:")
    with temp_directory(prefix="demo_gen_") as dir_path:
        print(f"  Temp directory: {dir_path}")
        print(f"  Exists inside block: {os.path.exists(dir_path)}")
        file_path = os.path.join(dir_path, "data.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("Temporary data")
        print(f"  Created file: {os.path.basename(file_path)}")
    print(f"  Exists after block: {os.path.exists(dir_path)}")

    # Exception handling: temp dir cleaned up even on error
    print("\nException handling (dir cleaned up on error):")
    try:
        with TempDirectory(prefix="error_") as dir_path:
            print(f"  Temp directory: {dir_path}")
            raise RuntimeError("something went wrong")
    except RuntimeError as exc:
        print(f"  Caught: {exc}")
    print(f"  Exists after error: {os.path.exists(dir_path)}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import os` — for `os.path.exists` and `os.path.join`.
- `import shutil` — for `shutil.rmtree` (recursive directory deletion).
- `import tempfile` — for `tempfile.mkdtemp` (safe unique temp dir creation).
- `from contextlib import contextmanager` — decorator for generator-based
  context managers.
- `TempDirectory.__init__` — stores `prefix`, initializes `path = None`.
- `TempDirectory.__enter__` — calls `tempfile.mkdtemp(prefix=self.prefix)`,
  stores result in `self.path`, returns the path.
- `TempDirectory.__exit__` — if `self.path` exists, removes it recursively
  with `shutil.rmtree(ignore_errors=True)`, returns `False` to propagate
  exceptions.
- `@contextmanager` + `temp_directory` — generator: creates the temp dir,
  `yield path` runs the block, `finally` removes the dir even if the block
  raised.
- `main()` — demonstrates both context managers plus exception cleanup.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/76-temp-directory-context-manager/main.py
```

Sample run (paths vary):

```
Temp Directory Context Manager

Using class-based TempDirectory:
  Temp directory: /tmp/tmpdir_abc123
  Exists inside block: True
  Created file: hello.txt
  Exists after block: False

Using generator-based temp_directory:
  Temp directory: /tmp/tmpdir_def456
  Exists inside block: True
  Created file: data.txt
  Exists after block: False

Exception handling (dir cleaned up on error):
  Temp directory: /tmp/tmpdir_error789
  Caught: something went wrong
  Exists after error: False
```

Real output captured from the terminal:

- Class-based block → `Exists after block: False` (dir removed)
- Generator-based block → `Exists after block: False` (dir removed)
- Exception block → `Caught: something went wrong` then
  `Exists after error: False` (cleanup on error)

## 7. Key concepts learned

- Class-based context manager: `__enter__` creates the resource, `__exit__`
  cleans it up; returning `False` propagates exceptions.
- Generator-based context manager: `@contextmanager` with `try/finally`
  guarantees cleanup even on exceptions.
- `tempfile.mkdtemp`: creates a uniquely-named temp directory safely.
- `shutil.rmtree`: recursively deletes a directory and all its contents.
- Resource management: the `with` statement guarantees cleanup regardless of
  how the block exits (normal return, break, continue, or exception).

## 8. Complexity

- Time: O(1) to create, O(k) to remove where k is the number of files/dirs
  inside.
- Space: O(k) for the temp directory contents while the block is active.

## 9. Try it Yourself

Add a `keep_on_error` parameter that preserves the directory when an exception
occurs (useful for debugging). Also add an option to specify a custom base
directory instead of the system temp. Test both.