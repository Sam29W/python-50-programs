"""Dictionary contact book.

A menu-driven contact book that stores names and phone numbers in a dictionary.

The program lets the user add a contact, look up a phone number by name,
delete a contact, view all contacts, or exit. Names are stored exactly as
entered, and looking up a missing name prints a friendly message.
"""


def print_menu():
    """Print the contact book menu."""
    print("\nContact Book")
    print("1. Add a contact")
    print("2. Look up a contact")
    print("3. Delete a contact")
    print("4. View all contacts")
    print("5. Exit")


def main():
    """Run the contact book program."""
    contacts = {}

    while True:
        print_menu()
        try:
            choice = input("Choose an option (1-5): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            name = input("Enter the name: ").strip()
            if name == "":
                print("Name cannot be empty.")
                continue
            phone = input("Enter the phone number: ").strip()
            if phone == "":
                print("Phone number cannot be empty.")
                continue
            contacts[name] = phone
            print(f"Contact '{name}' added.")
        elif choice == "2":
            name = input("Enter the name to look up: ").strip()
            if name in contacts:
                print(f"{name}: {contacts[name]}")
            else:
                print(f"No contact found for '{name}'.")
        elif choice == "3":
            name = input("Enter the name to delete: ").strip()
            if name in contacts:
                del contacts[name]
                print(f"Contact '{name}' deleted.")
            else:
                print(f"No contact found for '{name}'.")
        elif choice == "4":
            if not contacts:
                print("The contact book is empty.")
            else:
                print("All contacts:")
                for name, phone in contacts.items():
                    print(f"  {name}: {phone}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
