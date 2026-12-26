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
