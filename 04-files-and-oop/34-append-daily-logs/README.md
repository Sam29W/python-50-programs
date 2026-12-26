# Append Daily Logs

## 1. The problem

Keeping a dated log of short messages is a common task — for example, a
personal diary or a system log. A beginner needs a program that appends a
new, timestamped entry to a log file and then shows the whole log.

## 2. What the program does

This program asks the user for a log message, appends it to `daily_log.txt`
with the current date and time, then reads the full log back and prints it.
It uses the `datetime` module from the standard library and handles file
errors gracefully.

## 3. The approach, step by step

1. Import `datetime` from the `datetime` module.
2. Define `LOG_FILENAME = "daily_log.txt"`.
3. Write `read_message(prompt)` which loops until the user enters a
   non-empty message.
4. Write `append_log(filename, message)` which gets the current timestamp
   with `datetime.now().strftime("%Y-%m-%d %H:%M:%S")` and appends
   `[timestamp] message` to the file using append mode (`"a"`).
5. Write `read_log(filename)` which reads and returns the full log contents.
6. In `main()`, print a header, read the message, append it, then read and
   print the full log. Wrap file operations in `try`/`except OSError`.
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Append daily logs.

Appends timestamped log entries to a file, one per run.

The program asks the user for a log message, appends it to a log file with
the current date and time, then reads the full log back and prints it. It
uses the datetime module from the standard library and handles file errors
gracefully.
"""

from datetime import datetime

LOG_FILENAME = "daily_log.txt"


def read_message(prompt):
    """Prompt for a log message until a non-empty one is entered."""
    while True:
        try:
            message = input(prompt)
        except EOFError:
            return None
        if message.strip() == "":
            print("Message cannot be empty. Please try again.")
            continue
        return message.strip()


def append_log(filename, message):
    """Append a timestamped message to the log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {message}\n")


def read_log(filename):
    """Read and return the full contents of the log file."""
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def main():
    """Run the append daily logs program."""
    print("Append Daily Logs")

    message = read_message("Enter your log message: ")
    if message is None:
        print("Input ended. Goodbye!")
        return

    try:
        append_log(LOG_FILENAME, message)
        print(f"Logged to '{LOG_FILENAME}'.")
    except OSError as error:
        print(f"Error writing to log file: {error}")
        return

    try:
        contents = read_log(LOG_FILENAME)
    except OSError as error:
        print(f"Error reading log file: {error}")
        return

    print(f"\nFull log contents ({LOG_FILENAME}):")
    print(contents, end="")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `from datetime import datetime` — imports the `datetime` class for working
  with dates and times.
- `LOG_FILENAME = "daily_log.txt"` — the name of the log file.
- `read_message(prompt)` — loops until the user enters a non-empty message;
  prints a message and asks again otherwise. Returns `None` if input ends.
- `append_log(filename, message)` — creates a timestamp like
  `2026-12-27 00:13:21` with `strftime`, then opens the log file in append
  mode (`"a"`) and writes `[timestamp] message` on its own line. Append mode
  adds to the end of the file without erasing previous entries.
- `read_log(filename)` — opens the file in read mode and returns its full
  contents.
- `main()` — prints the header, reads the message, appends it inside a
  `try`/`except OSError`, then reads and prints the full log inside another
  `try`/`except OSError`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/34-append-daily-logs/main.py
```

Sample run (user input shown in **bold**):

```
Append Daily Logs
Enter your log message: Test log entry
Logged to 'daily_log.txt'.

Full log contents (daily_log.txt):
[2026-12-27 00:13:21] Test log entry
```

Real output captured from the terminal:

- `Test log entry` → `Logged to 'daily_log.txt'.` then prints the full log
  including the timestamped entry
- Running again adds a new line without erasing previous ones
- Empty message → `Message cannot be empty. Please try again.`

Each run appends to `daily_log.txt`, so the file grows with every entry.
Open it in any text editor to see the full history.

## 7. Key concepts learned

- `datetime.now()` and `strftime()` for formatted timestamps.
- Append mode (`"a"`) to add to a file without erasing it.
- `with` statement for automatic file closing.
- `try`/`except OSError` for file-error handling.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it Yourself

Add a menu that lets the user (1) add a log entry or (2) view the full log,
repeatedly until they choose to exit. Reuse `append_log()` and `read_log()`
in the loop and test by adding several entries.
