# Dictionary Contact Book

## 1. The problem

A contact book stores names and phone numbers so you can look up a number by
name. A beginner needs a program that uses a dictionary to add contacts, look
them up, delete them, and view all of them through a simple menu.

## 2. What the program does

This program presents a menu that lets the user manage a contact book stored
in a dictionary (names as keys, phone numbers as values):

1. Add a contact — store a name and phone number.
2. Look up a contact — print the phone number for a name.
3. Delete a contact — remove a name and its number.
4. View all contacts — print every name and number.
5. Exit — end the program.

Looking up or deleting a missing name prints a friendly message instead of
crashing.

## 3. The approach, step by step

1. Write `print_menu()` to display the five options.
2. In `main()`, start with an empty dictionary `contacts = {}` and loop:
   - Show the menu and read the choice.
   - Option 1: read a name and phone number (both must be non-empty), then
     `contacts[name] = phone`.
   - Option 2: read a name; if it is in `contacts`, print its number,
     otherwise say no contact was found.
   - Option 3: read a name; if it is in `contacts`, `del contacts[name]`,
     otherwise say no contact was found.
   - Option 4: if the dictionary is empty, say so; otherwise loop over
     `contacts.items()` and print each name and number.
   - Option 5: print "Goodbye!" and break.
3. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `print_menu()` — prints the five menu options.
- `contacts = {}` — an empty dictionary mapping names to phone numbers.
- `choice == "1"` — reads name and phone, rejects empty values, then stores
  `contacts[name] = phone`.
- `choice == "2"` — uses `if name in contacts` to avoid a `KeyError`, then
  prints `contacts[name]` or a not-found message.
- `choice == "3"` — uses `if name in contacts`, then `del contacts[name]` or
  a not-found message.
- `choice == "4"` — checks `if not contacts` for empty, otherwise loops over
  `contacts.items()` which yields `(name, phone)` pairs.
- `choice == "5"` — prints "Goodbye!" and breaks the loop.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/28-dictionary-contact-book/main.py
```

Sample run (user input shown in **bold**):

```
Contact Book
1. Add a contact
2. Look up a contact
3. Delete a contact
4. View all contacts
5. Exit
Choose an option (1-5): 1
Enter the name: Alice
Enter the phone number: 555-1234
Contact 'Alice' added.

Contact Book
...
Choose an option (1-5): 2
Enter the name to look up: Alice
Alice: 555-1234

Contact Book
...
Choose an option (1-5): 5
Goodbye!
```

Real output captured from the terminal:

- Add Alice → `Contact 'Alice' added.`
- Look up Alice → `Alice: 555-1234`
- Look up Bob (missing) → `No contact found for 'Bob'.`
- Delete Alice → `Contact 'Alice' deleted.`
- View all (empty) → `The contact book is empty.`
- Invalid choice → `Invalid choice. Please select 1-5.`

## 7. Key concepts learned

- Dictionaries: keys, values, `contacts[key] = value`, `del contacts[key]`.
- Membership test with `in` to avoid `KeyError`.
- `.items()` to loop over key-value pairs.
- Checking empty with `if not contacts`.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add an option to update an existing contact's phone number (only if the name
already exists, otherwise say so). Add another option to search for contacts
whose names contain a given substring (case-insensitive). Test both.
