# Todo List (Persistent)

## 1. The problem

A todo list lets a user keep track of tasks. A beginner needs a program that
remembers tasks between runs by saving them to a file and loading them back
on startup.

## 2. What the program does

This program keeps a list of tasks in memory. On startup it loads existing
tasks from `todo.txt` (if the file exists). The user can:

1. Add a task — appends to the list and saves to the file.
2. List tasks — prints all tasks with numbers.
3. Remove a task — removes by number and saves to the file.
4. Exit — ends the program.

Tasks persist in `todo.txt`, so they are still there the next time the
program runs.

## 3. The approach, step by step

1. Import `os` to check whether the file exists.
2. Define `TODO_FILENAME = "todo.txt"`.
3. Write `load_tasks(filename)` which returns an empty list if the file does
   exist, otherwise reads the file line by line and returns a list of tasks.
4. Write `save_tasks(filename, tasks)` which writes all tasks to the file,
   one per line.
5. Write `read_non_empty(prompt)` and `read_task_number(prompt, count)` for
   validated input.
6. In `main()`, load tasks, then present a menu loop for add, list, remove,
   and exit. Save after every change.
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Todo list with persistent storage.

A todo list that saves tasks to a file and loads them back on startup.

The program keeps a list of tasks in memory. On startup it loads existing
tasks from a file (if the file exists). The user can add a task, list all
tasks, remove a task by number, or exit. On exit (and after each change) the
tasks are saved back to the file so they persist between runs.
"""

import os

TODO_FILENAME = "todo.txt"


def load_tasks(filename):
    """Load tasks from the file, returning a list of strings.

    Returns an empty list if the file does not exist or cannot be read.
    """
    tasks = []
    if not os.path.exists(filename):
        return tasks
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                task = line.rstrip("\n")
                if task != "":
                    tasks.append(task)
    except OSError:
        print(f"Warning: could not read '{filename}'. Starting with an empty list.")
    return tasks


def save_tasks(filename, tasks):
    """Save all tasks to the file, one per line."""
    with open(filename, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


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


def read_task_number(prompt, count):
    """Prompt for a task number (1-based) within the valid range."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            number = int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if 1 <= number <= count:
            return number
        print(f"Please enter a number between 1 and {count}.")


def main():
    """Run the persistent todo list program."""
    print("Todo List (Persistent)")

    tasks = load_tasks(TODO_FILENAME)
    print(f"Loaded {len(tasks)} task(s) from '{TODO_FILENAME}'.")

    while True:
        print("\n1. Add a task\n2. List tasks\n3. Remove a task\n4. Exit")
        try:
            choice = input("Choose an option (1-4): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            task = read_non_empty("Enter the task: ")
            if task is None:
                print("Input ended. Goodbye!")
                return
            tasks.append(task)
            save_tasks(TODO_FILENAME, tasks)
            print(f"Added: '{task}'")
        elif choice == "2":
            if not tasks:
                print("No tasks.")
            else:
                print("Your tasks:")
                for i, task in enumerate(tasks, start=1):
                    print(f"  {i}. {task}")
        elif choice == "3":
            if not tasks:
                print("No tasks to remove.")
                continue
            number = read_task_number("Enter the task number to remove: ", len(tasks))
            if number is None:
                print("Input ended. Goodbye!")
                return
            removed = tasks.pop(number - 1)
            save_tasks(TODO_FILENAME, tasks)
            print(f"Removed: '{removed}'")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import os` — brings in the `os` module so we can use `os.path.exists()`.
- `TODO_FILENAME = "todo.txt"` — the file where tasks are stored.
- `load_tasks(filename)` — returns `[]` if the file does not exist, otherwise
  reads each line, strips the newline, and collects non-empty tasks into a
  list. Catches `OSError` and prints a warning.
- `save_tasks(filename, tasks)` — opens the file in write mode and writes
  each task followed by a newline.
- `read_non_empty(prompt)` — loops until the user enters a non-empty string;
  prints a message and asks again otherwise. Returns `None` if input ends.
- `read_task_number(prompt, count)` — loops until the user enters an integer
  between 1 and `count` (inclusive); prints an error otherwise. Returns
  `None` if input ends.
- `main()` — loads tasks, prints how many were loaded, and loops through the
  menu:
  - add: appends and saves.
  - list: enumerates and prints.
  - remove: pops by index (adjusted for 1-based) and saves.
  - exit: breaks.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/39-todo-list-persistent/main.py
```

Sample run (user input shown in **bold**):

```
Todo List (Persistent)
Loaded 0 task(s) from 'todo.txt'.

1. Add a task
2. List tasks
3. Remove a task
4. Exit
Choose an option (1-4): 1
Enter the task: Buy groceries
Added: 'Buy groceries'

1. Add a task
2. List tasks
3. Remove a task
4. Exit
Choose an option (1-4): 1
Enter the task: Do homework
Added: 'Do homework'

1. Add a task
2. List tasks
3. Remove a task
4. Exit
Choose an option (1-4): 2
Your tasks:
  1. Buy groceries
  2. Do homework

1. Add a task
2. List tasks
3. Remove a task
4. Exit
Choose an option (1-4): 3
Enter the task number to remove: 1
Removed: 'Buy groceries'

1. Add a task
2. List tasks
3. Remove a task
4. Exit
Choose an option (1-4): 4
Goodbye!
```

Real output captured from the terminal:

- `Buy groceries`, `Do homework` → added and listed
- Remove task `1` → `Removed: 'Buy groceries'`
- `todo.txt` is created in the folder where you run the command; run the
  program again and the remaining task is still loaded.

## 7. Key concepts learned

- Persistent storage with `open()` in read and write modes.
- `os.path.exists()` to check whether the file exists before reading.
- `enumerate(tasks, start=1)` for numbered lists.
- `list.pop(index)` to remove an item by position.
- Saving after every change so data persists between runs.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it Yourself

Add an option to mark a task as completed (for example, by prefixing it with
`[x] `) without removing it, and list completed and pending tasks separately.
Test by marking a task complete and listing again.
