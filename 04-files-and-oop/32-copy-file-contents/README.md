# Copy File Contents

## 1. The problem

Copying the contents of one file into another is a common task — for example,
making a backup of a file before editing it. A beginner needs a program that
reads a source file and writes its exact contents to a destination file.

## 2. What the program does

This program asks the user for a source filename and a destination filename,
reads the entire source file, and writes its contents to the destination
file. It handles missing source files and other file errors gracefully with
friendly messages.

## 3. The approach, step by step

1. Write `read_filename(prompt)` which loops until the user enters a
   non-empty filename.
2. Write `copy_file(source, destination)` which opens the source file in read
   mode, reads its contents, then opens the destination file in write mode
   and writes the contents.
3. In `main()`, print a header, read both filenames, call `copy_file()` inside
   a `try`/`except` that catches `FileNotFoundError` (missing source) and
   `OSError` (other file errors), and print a success message.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Copy file contents.

Copies the contents of one text file to another.

The program asks the user for a source filename and a destination filename,
reads the source file, and writes its contents to the destination file. It
handles missing source files and other file errors gracefully.
"""


def read_filename(prompt):
    """Prompt for a filename until a non-empty one is entered."""
    while True:
        try:
            filename = input(prompt)
        except EOFError:
            return None
        if filename.strip() == "":
            print("Filename cannot be empty. Please try again.")
            continue
        return filename.strip()


def copy_file(source, destination):
    """Copy the contents of `source` to `destination`."""
    with open(source, "r", encoding="utf-8") as src:
        contents = src.read()
    with open(destination, "w", encoding="utf-8") as dst:
        dst.write(contents)


def main():
    """Run the copy file contents program."""
    print("Copy File Contents")

    source = read_filename("Enter the source filename: ")
    if source is None:
        print("Input ended. Goodbye!")
        return

    destination = read_filename("Enter the destination filename: ")
    if destination is None:
        print("Input ended. Goodbye!")
        return

    try:
        copy_file(source, destination)
    except FileNotFoundError:
        print(f"Error: the source file '{source}' was not found.")
        return
    except OSError as error:
        print(f"Error copying file: {error}")
        return

    print(f"Copied contents from '{source}' to '{destination}'.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_filename(prompt)` — loops until the user enters a non-empty filename;
  prints a message and asks again otherwise. Returns `None` if input ends.
- `copy_file(source, destination)` — opens `source` in read mode (`"r"`),
  reads all its contents with `.read()`, then opens `destination` in write
  mode (`"w"`) and writes the contents. Both files use `with` statements so
  they close automatically.
- `main()` — prints the header, reads source and destination filenames (each
  checked for `None`), calls `copy_file()` inside a `try`/`except`:
  - `FileNotFoundError`: the source file does not exist.
  - `OSError`: other file errors (permissions, etc.).
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/32-copy-file-contents/main.py
```

Sample run (user input shown in **bold**):

```
Copy File Contents
Enter the source filename: notes.txt
Enter the destination filename: notes_backup.txt
Copied contents from 'notes.txt' to 'notes_backup.txt'.
```

Real output captured from the terminal:

- `notes.txt` (existing) and `backup.txt` → `Copied contents from 'notes.txt' to 'backup.txt'.`
- A nonexistent source → `Error: the source file 'missing.txt' was not found.`
- Empty filename → `Filename cannot be empty. Please try again.`

After running, open `notes_backup.txt` in any text editor to confirm it
matches `notes.txt`.

## 7. Key concepts learned

- Reading an entire file with `file.read()`.
- Writing to a file with `file.write()` in `"w"` mode.
- `try`/`except FileNotFoundError` and `try`/`except OSError`.
- The `with` statement for automatic file closing.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a confirmation prompt before overwriting the destination if it already
exists (use `os.path.exists()` to check). Test with an existing destination
file to make sure the prompt works.
