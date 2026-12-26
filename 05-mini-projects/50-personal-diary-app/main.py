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
