"""Copy file contents.

Copies the contents of one text file to another.

The program asks the user for a source filename and a destination filename,
reads the source file, and writes its contents to the destination file. It
handles missing source files and other file errors gracefully.
"""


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


def copy_file(source, destination):
    """Copy the contents of `source` to `destination`."""
    with open(source, "r", encoding="utf-8") as src:
        contents = src.read()
    with open(destination, "w", encoding="utf-8") as dst:
        dst.write(contents)


def main():
    """Run the copy file contents program."""
    print("Copy File Contents")

    source = read_filename("Enter the source filename: ")
    if source is None:
        print("Input ended. Goodbye!")
        return

    destination = read_filename("Enter the destination filename: ")
    if destination is None:
        print("Input ended. Goodbye!")
        return

    try:
        copy_file(source, destination)
    except FileNotFoundError:
        print(f"Error: the source file '{source}' was not found.")
        return
    except OSError as error:
        print(f"Error copying file: {error}")
        return

    print(f"Copied contents from '{source}' to '{destination}'.")


if __name__ == "__main__":
    main()
