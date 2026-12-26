# Write and Read a Text File

## 1. The problem

Storing information in a file so it can be read back later is a fundamental
skill. A beginner needs a program that writes some text to a file and then
reads it back to confirm it was saved correctly.

## 2. What the program does

This program asks the user for a filename, writes three lines of sample text
to that file, then opens the file for reading and prints its contents. File
errors (such as not being able to write or read) are handled gracefully with
friendly messages.

## 3. The approach, step by step

1. Write `read_filename(prompt)` which loops until the user enters a
   non-empty filename.
2. Write `write_file(filename)` which opens the file in write mode (`"w"`)
   using a `with` statement and writes three lines of sample text.
3. Write `read_file(filename)` which opens the file in read mode (`"r"`)
   using a `with` statement and returns its contents.
4. In `main()`, print a header, read the filename, write the file, then read
   and print the contents. Wrap both file operations in `try`/`except OSError`
   to handle errors.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Write and read a text file.

Writes a few lines of text to a file, then reads them back and prints them.

The program asks the user for a filename, writes three lines of sample text
to that file, then opens the file for reading and prints its contents. File
errors (such as not being able to write) are handled gracefully.
"""


FILENAME_PROMPT = "Enter the filename to use: "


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


def write_file(filename):
    """Write sample text to the given file."""
    lines = [
        "Hello from python-50-programs!\n",
        "This line was written by the write-and-read-text-file program.\n",
        "File handling with Python is straightforward.\n",
    ]
    with open(filename, "w", encoding="utf-8") as file:
        file.writelines(lines)


def read_file(filename):
    """Read and return the contents of the given file."""
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def main():
    """Run the write and read text file program."""
    print("Write and Read a Text File")

    filename = read_filename(FILENAME_PROMPT)
    if filename is None:
        print("Input ended. Goodbye!")
        return

    try:
        write_file(filename)
        print(f"Written to '{filename}'.")
    except OSError as error:
        print(f"Error writing to file: {error}")
        return

    try:
        contents = read_file(filename)
    except OSError as error:
        print(f"Error reading from file: {error}")
        return

    print(f"\nContents of '{filename}':")
    print(contents, end="")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `FILENAME_PROMPT` — the prompt string used when asking for a filename.
- `read_filename(prompt)` — loops until the user enters a non-empty filename
  (after stripping whitespace); prints a message and asks again otherwise.
  Returns `None` if input ends.
- `write_file(filename)` — opens the file in write mode (`"w"`) with UTF-8
  encoding inside a `with` statement (which closes the file automatically)
  and writes three lines with `writelines()`.
- `read_file(filename)` — opens the file in read mode (`"r"`) with UTF-8
  encoding inside a `with` statement and returns the full contents.
- `main()` — prints the header, reads the filename, writes the file inside a
  `try`/`except OSError`, then reads and prints the contents inside another
  `try`/`except OSError`. Uses `print(contents, end="")` to avoid adding an
  extra blank line at the end.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/31-write-and-read-text-file/main.py
```

Sample run (user input shown in **bold**):

```
Write and Read a Text File
Enter the filename to use: my_notes.txt
Written to 'my_notes.txt'.

Contents of 'my_notes.txt':
Hello from python-50-programs!
This line was written by the write-and-read-text-file program.
File handling with Python is straightforward.
```

Real output captured from the terminal:

- `my_notes.txt` → `Written to 'my_notes.txt'.` then prints the three lines
- A path that cannot be written → `Error writing to file: ...`
- Empty filename → `Filename cannot be empty. Please try again.`

The file `my_notes.txt` is created in the folder where you run the command
and can be opened in any text editor afterward.

## 7. Key concepts learned

- `open()` with `"w"` (write) and `"r"` (read) modes.
- The `with` statement for automatic file closing.
- `encoding="utf-8"` for consistent text handling.
- `file.writelines()` and `file.read()`.
- `try`/`except OSError` for file-error handling.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Let the user choose how many lines to write, then ask for each line's text
and write them all to the file. Read the file back and print it. Test with
different filenames and confirm the file appears in your folder.
