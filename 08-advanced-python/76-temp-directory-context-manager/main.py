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