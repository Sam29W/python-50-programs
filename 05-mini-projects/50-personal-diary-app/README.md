# Personal Diary App

## 1. The problem

A diary lets a user write dated entries and read them back later. A beginner
needs a program that stores entries in a file so they persist between runs,
lets the user write a new entry for today, and lets them view an entry for a
specific date.

## 2. What the program does

This program:

- Stores entries in `diary.txt` as date-labeled blocks.
- Lets the user write a new entry for today (the date is added automatically
  using `date.today()`).
- Lets the user view an entry for a specific date (YYYY-MM-DD).
- Persists entries between runs by reading and writing `diary.txt`.

## 3. The approach, step by step

1. Import `os` and `date` from `datetime`.
2. Define `DIARY_FILENAME = "diary.txt"`.
3. Write `load_entries(filename)` which reads the file and returns a
   dictionary mapping date strings to entry text. Entries are stored as
   `DATE:<date>` lines followed by the entry text lines.
4. Write `save_entries(filename, entries)` which writes all entries back to
   the file.
5. Write `read_non_empty(prompt)` for validated input.
6. In `main()`, print a header, load entries, then present a menu:
   - Option 1: write a new entry for today (type lines, finish with a line
     containing only `.`).
   - Option 2: view an entry by date.
   - Option 3: exit.
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Personal diary app.

Lets the user write diary entries and read them back by date.

Entries are stored in a file (`diary.txt`) as date|entry blocks. The user can
add an entry for today (the date is added automatically) or view an entry for
a specific date. Entries persist between runs.
"""

import os
from datetime import date

DIARY_FILENAME = "diary.txt"


def load_entries(filename):
    """Load all diary entries from the file.

    Each entry is stored as two lines: a date line and the entry text (which
    may span multiple lines until the next date line). Returns a dictionary
    mapping date strings to entry text. Returns an empty dict if the file
    does not exist.
    """
    entries = {}
    if not os.path.exists(filename):
        return entries
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.read().splitlines()
    except OSError:
        print(f"Warning: could not read '{filename}'. Starting with an empty diary.")
        return entries

    current_date = None
    current_lines = []
    for line in lines:
        if line.startswith("DATE:"):
            if current_date is not None:
                entries[current_date] = "\n".join(current_lines)
            current_date = line[len("DATE:"):]
            current_lines = []
        else:
            current_lines.append(line)
    if current_date is not None:
        entries[current_date] = "\n".join(current_lines)
    return entries


def save_entries(filename, entries):
    """Save all diary entries to the file as date|entry blocks."""
    with open(filename, "w", encoding="utf-8") as file:
        for entry_date, text in entries.items():
            file.write(f"DATE:{entry_date}\n")
            file.write(text + "\n")


def read_non_empty(prompt):
    """Prompt for input until a non-empty string is entered."""
    while True:
        try:
            value = input(prompt).strip()
        except EOFError:
            return None
        if value == "":
            print("Input cannot be empty. Please try again.")
            continue
        return value


def main():
    """Run the personal diary app."""
    print("Personal Diary App")

    entries = load_entries(DIARY_FILENAME)

    while True:
        print("\n1. Write a new entry for today\n2. View an entry by date\n3. Exit")
        try:
            choice = input("Choose an option (1-3): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            today = date.today().isoformat()
            print(f"Writing entry for {today}. Type your entry below.")
            print("Enter a single line containing only '.' on its own to finish.")
            lines = []
            while True:
                try:
                    line = input()
                except EOFError:
                    print("Input ended. Goodbye!")
                    return
                if line == ".":
                    break
                lines.append(line)
            entry_text = "\n".join(lines)
            if entry_text.strip() == "":
                print("Entry is empty. Not saved.")
                continue
            entries[today] = entry_text
            save_entries(DIARY_FILENAME, entries)
            print(f"Entry for {today} saved.")
        elif choice == "2":
            entry_date = read_non_empty("Enter the date (YYYY-MM-DD): ")
            if entry_date is None:
                print("Input ended. Goodbye!")
                return
            if entry_date in entries:
                print(f"\n--- Entry for {entry_date} ---")
                print(entries[entry_date])
                print("--- End of entry ---")
            else:
                print(f"No entry found for {entry_date}.")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-3.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import os` — for `os.path.exists()` to check whether the diary file exists.
- `from datetime import date` — for `date.today().isoformat()` to get today's
  date as `YYYY-MM-DD`.
- `DIARY_FILENAME = "diary.txt"` — the file where entries are stored.
- `load_entries(filename)` — returns `{}` if the file does not exist,
  otherwise reads all lines, groups them into entries separated by
  `DATE:<date>` lines, and returns a dictionary mapping dates to entry text.
- `save_entries(filename, entries)` — writes each entry as a `DATE:<date>`
  line followed by the entry text lines.
- `read_non_empty(prompt)` — loops until the user enters a non-empty string;
  prints a message and asks again otherwise. Returns `None` if input ends.
- `main()` — loads entries, then loops through the menu:
  - add: reads lines until `.`, saves the entry, and writes the file.
  - view: reads a date, prints the entry or a not-found message.
  - exit: breaks.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/50-personal-diary-app/main.py
```

Sample run (user input shown in **bold**):

```
Personal Diary App

1. Write a new entry for today
2. View an entry by date
3. Exit
Choose an option (1-3): 1
Writing entry for 2026-12-27. Type your entry below.
Enter a single line containing only '.' on its own to finish.
Learned about file persistence today.
.
Entry for 2026-12-27 saved.

1. Write a new entry for today
2. View an entry by date
3. Exit
Choose an option (1-3): 2
Enter the date (YYYY-MM-DD): 2026-12-27

--- Entry for 2026-12-27 ---
Learned about file persistence today.
--- End of entry ---

1. Write a new entry for today
2. View an entry by date
3. Exit
Choose an option (1-3): 3
Goodbye!
```

Real output captured from the terminal:

- Write an entry → `Entry for 2026-12-27 saved.` (date is today's date)
- View an existing date → `--- Entry for 2026-12-27 ---` followed by the text
- View a missing date → `No entry found for 2026-01-01.`
- Empty date → `Input cannot be empty. Please try again.`

The file `diary.txt` is created in the folder where you run the command;
entries persist between runs.

## 7. Key concepts learned

- Persistent storage with `open()` in read and write modes.
- `os.path.exists()` to check whether the file exists before reading.
- `date.today().isoformat()` for the current date as `YYYY-MM-DD`.
- Reading multi-line input until a sentinel line (`.`).
- Structuring a file format with date markers (`DATE:`).
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it Yourself

Add an option to list all dates that have entries, so the user can see what
dates are available before choosing one to view. Also add an option to delete
an entry for a given date. Test both.
