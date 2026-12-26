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
