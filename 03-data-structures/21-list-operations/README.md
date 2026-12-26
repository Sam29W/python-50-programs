# List Operations

## 1. The problem

A list is one of Python's most useful data structures. A beginner needs a
program that demonstrates the common things you can do with a list: add
items, insert at a position, remove items, and display the list.

## 2. What the program does

This program presents a menu that lets the user build and manage a list of
numbers:

1. Append a number — adds a number to the end.
2. Insert a number at a position — puts a number at a chosen 0-based
   position.
3. Remove a number by value — removes the first matching value.
4. Remove a number by position — removes the item at a chosen position.
5. Display the list — prints the current list.
6. Exit — ends the program.

Invalid menu choices, non-numeric input, and out-of-range positions are all
handled with friendly messages.

## 3. The approach, step by step

1. Write `print_menu()` to display the six options.
2. Write `read_integer(prompt)` which loops until the user enters a valid
   integer, catching `ValueError` for non-integer input.
3. Write `read_position(prompt, length)` which reads a position and checks it
   is within the valid range `0` to `length`.
4. In `main()`, keep an empty list `numbers = []` and loop:
   - Show the menu and read the choice.
   - Option 1: read a number and `append` it.
   - Option 2: read a number and a valid position, then `insert` it.
   - Option 3: read a value; if it is in the list, `remove` it, otherwise
     say it is not present.
   - Option 4: if the list is not empty, read a valid position and `pop`
     the item there.
   - Option 5: print the list.
   - Option 6: print "Goodbye!" and break.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""List operations.

Demonstrates common list operations: add, remove, insert, and display.

The program presents a menu that lets the user build a list of numbers:
append a number, insert at a position, remove by value, remove by position,
display the list, or exit. Invalid choices and out-of-range positions are
handled with friendly messages.
"""


def print_menu():
    """Print the list operations menu."""
    print("\nList Operations")
    print("1. Append a number")
    print("2. Insert a number at a position")
    print("3. Remove a number by value")
    print("4. Remove a number by position")
    print("5. Display the list")
    print("6. Exit")


def read_integer(prompt):
    """Prompt for an integer until a valid whole number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            return int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_position(prompt, length):
    """Prompt for a valid list position (0-based) within range."""
    while True:
        position = read_integer(prompt)
        if position is None:
            return None
        if 0 <= position <= length:
            return position
        print(f"Position must be between 0 and {length}. Please try again.")


def main():
    """Run the list operations program."""
    numbers = []

    while True:
        print_menu()
        try:
            choice = input("Choose an option (1-6): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            number = read_integer("Enter a number to append: ")
            if number is None:
                print("Input ended. Goodbye!")
                return
            numbers.append(number)
            print(f"Appended {number}.")
        elif choice == "2":
            number = read_integer("Enter a number to insert: ")
            if number is None:
                print("Input ended. Goodbye!")
                return
            position = read_position("Enter the position (0-based): ", len(numbers))
            if position is None:
                print("Input ended. Goodbye!")
                return
            numbers.insert(position, number)
            print(f"Inserted {number} at position {position}.")
        elif choice == "3":
            number = read_integer("Enter a number to remove: ")
            if number is None:
                print("Input ended. Goodbye!")
                return
            if number in numbers:
                numbers.remove(number)
                print(f"Removed {number}.")
            else:
                print(f"{number} is not in the list.")
        elif choice == "4":
            if not numbers:
                print("The list is empty.")
                continue
            position = read_position("Enter the position to remove (0-based): ", len(numbers) - 1)
            if position is None:
                print("Input ended. Goodbye!")
                return
            removed = numbers.pop(position)
            print(f"Removed {removed} from position {position}.")
        elif choice == "5":
            print(f"Current list: {numbers}")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `print_menu()` — prints the six menu options.
- `read_integer(prompt)` — loops until `int(line)` succeeds; on `ValueError`
  prints a message and asks again. Returns `None` if input ends.
- `read_position(prompt, length)` — reads a position and checks `0 <=
  position <= length`; prints a message and asks again if out of range.
- `main()` — keeps `numbers = []` and loops through the menu:
  - `choice == "1"`: appends the number to the end.
  - `choice == "2"`: inserts the number at the given 0-based position.
  - `choice == "3"`: removes the first matching value if present.
  - `choice == "4"`: pops the item at the given position (list must be
    non-empty).
  - `choice == "5"`: prints the current list.
  - `choice == "6"`: prints "Goodbye!" and breaks.
  - anything else: prints an invalid-choice message.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/21-list-operations/main.py
```

Sample run (user input shown in **bold**):

```
List Operations
1. Append a number
2. Insert a number at a position
3. Remove a number by value
4. Remove a number by position
5. Display the list
6. Exit
Choose an option (1-6): 1
Enter a number to append: 5
Appended 5.

List Operations
1. Append a number
2. Insert a number at a position
3. Remove a number by value
4. Remove a number by position
5. Display the list
6. Exit
Choose an option (1-6): 2
Enter a number to insert: 10
Enter the position (0-based): 0
Inserted 10 at position 0.

List Operations
...
Choose an option (1-6): 5
Current list: [10, 5]

List Operations
...
Choose an option (1-6): 6
Goodbye!
```

Real output captured from the terminal:

- Append `5` → `Appended 5.`
- Insert `10` at position `0` → `Inserted 10 at position 0.`
- Display → `Current list: [10, 5]`
- Out-of-range position → `Position must be between 0 and ... Please try again.`
- Exit `6` → `Goodbye!`

## 7. Key concepts learned

- Lists and their methods: `.append()`, `.insert()`, `.remove()`, `.pop()`.
- `in` operator to check membership.
- `while` loop with a menu and `break` to exit.
- Input validation with `try`/`except ValueError` and range checks.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add an option to sort the list in place with `numbers.sort()` and another to
reverse it with `numbers.reverse()`. Test both after adding several numbers.
