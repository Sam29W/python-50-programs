"""Write and read a text file.

Writes a few lines of text to a file, then reads them back and prints them.

The program asks the user for a filename, writes three lines of sample text
to that file, then opens the file for reading and prints its contents. File
errors (such as not being able to write) are handled gracefully.
"""


FILENAME_PROMPT = "Enter the filename to use: "


def read_filename(prompt):
    """Prompt for a filename until a non-empty one is entered."""
    while True:
        try:
            filename = input(prompt)
        except EOFError:
            return None
        if filename.strip() == "":
            print("Filename cannot be empty. Please try again.")
            continue
        return filename.strip()


def write_file(filename):
    """Write sample text to the given file."""
    lines = [
        "Hello from python-50-programs!\n",
        "This line was written by the write-and-read-text-file program.\n",
        "File handling with Python is straightforward.\n",
    ]
    with open(filename, "w", encoding="utf-8") as file:
        file.writelines(lines)


def read_file(filename):
    """Read and return the contents of the given file."""
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def main():
    """Run the write and read text file program."""
    print("Write and Read a Text File")

    filename = read_filename(FILENAME_PROMPT)
    if filename is None:
        print("Input ended. Goodbye!")
        return

    try:
        write_file(filename)
        print(f"Written to '{filename}'.")
    except OSError as error:
        print(f"Error writing to file: {error}")
        return

    try:
        contents = read_file(filename)
    except OSError as error:
        print(f"Error reading from file: {error}")
        return

    print(f"\nContents of '{filename}':")
    print(contents, end="")


if __name__ == "__main__":
    main()
