"""Count lines, words, and characters.

Reads a text file and reports how many lines, words, and characters it
contains.

The program asks the user for a filename, reads the file, and prints:
- the number of lines,
- the number of words (split on whitespace),
- the number of characters (total length of the file contents).

Missing files and read errors are handled gracefully.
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


def count_stats(contents):
    """Return (line_count, word_count, char_count) for the given text."""
    line_count = contents.count("\n")
    if contents and not contents.endswith("\n"):
        line_count += 1
    word_count = len(contents.split())
    char_count = len(contents)
    return line_count, word_count, char_count


def main():
    """Run the count lines, words, characters program."""
    print("Count Lines, Words, and Characters")

    filename = read_filename("Enter the filename to analyze: ")
    if filename is None:
        print("Input ended. Goodbye!")
        return

    try:
        with open(filename, "r", encoding="utf-8") as file:
            contents = file.read()
    except FileNotFoundError:
        print(f"Error: the file '{filename}' was not found.")
        return
    except OSError as error:
        print(f"Error reading file: {error}")
        return

    lines, words, chars = count_stats(contents)
    print(f"File: {filename}")
    print(f"Lines: {lines}")
    print(f"Words: {words}")
    print(f"Characters: {chars}")


if __name__ == "__main__":
    main()
