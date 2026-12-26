# Library System Class

## 1. The problem

A small library needs to keep track of its books: which titles it owns, who
wrote them, and whether each copy is currently borrowed or available. A
beginner needs a program that models this with a class and lets a user add,
borrow, return, and list books.

## 2. What the program does

This program defines a `Library` class with:

- a name and a list of books (each book is a dictionary with `title`,
  `author`, and `borrowed`),
- `add_book(title, author)` — adds a new book as not borrowed,
- `borrow_book(title)` — marks the first available copy of `title` as
  borrowed,
- `return_book(title)` — marks the first borrowed copy of `title` as
  available again,
- `list_books()` — returns readable descriptions of all books with their
  status.

The main program presents a menu to add, borrow, return, list, or exit.

## 3. The approach, step by step

1. Write a `Library` class:
   - `__init__(self, name)` — stores the name and an empty books list.
   - `add_book(self, title, author)` — appends a book dictionary with
     `borrowed = False`.
   - `borrow_book(self, title)` — loops over books; if a book's title matches
     and it is not borrowed, set `borrowed = True` and return `True`; otherwise
     return `False`.
   - `return_book(self, title)` — loops over books; if a book's title matches
     and it is borrowed, set `borrowed = False` and return `True`; otherwise
     return `False`.
   - `list_books(self)` — builds a list of strings like `"'Title' by Author — Available"`.
2. Write `read_non_empty(prompt)` which loops until the user enters a
   non-empty string.
3. In `main()`, read the library name, create a `Library`, and present a menu
   loop.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Library system class.

Models a small library that stores books and tracks which are borrowed.

The Library class stores a collection of books. Each book is a dictionary
with title, author, and a borrowed flag. The class provides methods to add a
book, borrow a book, return a book, and list all books. The main program
demonstrates the class through a menu.
"""


class Library:
    """A small library that manages a collection of books."""

    def __init__(self, name):
        """Initialize the library with a name and an empty book list."""
        self.name = name
        self.books = []

    def add_book(self, title, author):
        """Add a book to the library as not borrowed."""
        self.books.append({"title": title, "author": author, "borrowed": False})

    def borrow_book(self, title):
        """Mark the first available copy of `title` as borrowed.

        Returns True if a copy was borrowed, False if none is available or
        the book does not exist.
        """
        for book in self.books:
            if book["title"] == title and not book["borrowed"]:
                book["borrowed"] = True
                return True
        return False

    def return_book(self, title):
        """Mark the first borrowed copy of `title` as available again.

        Returns True if a copy was returned, False if the book is not
        borrowed or does not exist.
        """
        for book in self.books:
            if book["title"] == title and book["borrowed"]:
                book["borrowed"] = False
                return True
        return False

    def list_books(self):
        """Return a list of readable strings describing each book."""
        lines = []
        for book in self.books:
            status = "Borrowed" if book["borrowed"] else "Available"
            lines.append(f"  '{book['title']}' by {book['author']} — {status}")
        return lines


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
    """Run the library system demonstration."""
    print("Library System Class")

    library_name = read_non_empty("Enter the library name: ")
    if library_name is None:
        print("Input ended. Goodbye!")
        return

    library = Library(library_name)
    print(f"Created library: {library_name}")

    while True:
        print("\n1. Add a book\n2. Borrow a book\n3. Return a book\n4. List books\n5. Exit")
        try:
            choice = input("Choose an option (1-5): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            title = read_non_empty("Enter the book title: ")
            if title is None:
                print("Input ended. Goodbye!")
                return
            author = read_non_empty("Enter the author: ")
            if author is None:
                print("Input ended. Goodbye!")
                return
            library.add_book(title, author)
            print(f"Added '{title}' by {author}.")
        elif choice == "2":
            title = read_non_empty("Enter the book title to borrow: ")
            if title is None:
                print("Input ended. Goodbye!")
                return
            if library.borrow_book(title):
                print(f"You borrowed '{title}'.")
            else:
                print(f"'{title}' is not available or does not exist.")
        elif choice == "3":
            title = read_non_empty("Enter the book title to return: ")
            if title is None:
                print("Input ended. Goodbye!")
                return
            if library.return_book(title):
                print(f"You returned '{title}'.")
            else:
                print(f"'{title}' was not borrowed or does not exist.")
        elif choice == "4":
            lines = library.list_books()
            if not lines:
                print("The library has no books.")
            else:
                print("Books in the library:")
                for line in lines:
                    print(line)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `class Library:` — defines a blueprint for library objects.
- `self.books` — a list of dictionaries, each representing one book.
- `add_book(self, title, author)` — appends `{"title": title, "author":
  author, "borrowed": False}` to `self.books`.
- `borrow_book(self, title)` — loops over `self.books`; when it finds a
  matching title that is not borrowed, sets `borrowed = True` and returns
  `True`; returns `False` if nothing matched.
- `return_book(self, title)` — loops over `self.books`; when it finds a
  matching borrowed title, sets `borrowed = False` and returns `True`;
  returns `False` if nothing matched.
- `list_books(self)` — builds strings with the title, author, and status
  ("Borrowed" or "Available") using a conditional expression.
- `read_non_empty(prompt)` — loops until the user enters a non-empty string;
  prints a message and asks again otherwise. Returns `None` if input ends.
- `main()` — reads the library name, creates the library, and loops through
  the menu calling the library methods.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/37-library-system-class/main.py
```

Sample run (user input shown in **bold**):

```
Library System Class
Enter the library name: City Library
Created library: City Library

1. Add a book
2. Borrow a book
3. Return a book
4. List books
5. Exit
Choose an option (1-5): 1
Enter the book title: The Hobbit
Enter the author: Tolkien
Added 'The Hobbit' by Tolkien.

1. Add a book
2. Borrow a book
3. Return a book
4. List books
5. Exit
Choose an option (1-5): 4
Books in the library:
  'The Hobbit' by Tolkien — Available

1. Add a book
2. Borrow a book
3. Return a book
4. List books
5. Exit
Choose an option (1-5): 5
Goodbye!
```

Real output captured from the terminal:

- Add 'The Hobbit' by Tolkien → `Added 'The Hobbit' by Tolkien.`
- List → `  'The Hobbit' by Tolkien — Available`
- Borrow an unavailable/missing book → `'{title}' is not available or does not exist.`
- Empty title/author → `Input cannot be empty. Please try again.`

## 7. Key concepts learned

- Lists of dictionaries to represent structured records.
- Mutating a dictionary inside a list (`book["borrowed"] = True`).
- Searching a list with a `for` loop and returning early.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add support for multiple copies of the same book: when listing, show how many
copies are available vs. borrowed, and allow borrowing only if a copy is
available. Test by adding two copies of the same title.
