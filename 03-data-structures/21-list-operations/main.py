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
