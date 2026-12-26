# Count Lines, Words, and Characters

## 1. The problem

A text file can be measured in several ways: how many lines it has, how many
words, and how many characters. A beginner needs a program that reads a file
and reports all three counts.

## 2. What the program does

This program asks the user for a filename, reads the file, and prints:

- the number of lines,
- the number of words (split on whitespace),
- the number of characters (the total length of the file contents).

Missing files and read errors are handled gracefully with friendly messages.

## 3. The approach, step by step

1. Write `read_filename(prompt)` which loops until the user enters a
   non-empty filename.
2. Write `count_stats(contents)` which returns a tuple of
   `(line_count, word_count, char_count)`:
   - Count newlines for lines; if the file is non-empty and does not end with
     a newline, add one more line.
   - Split the contents on whitespace with `.split()` and count the words.
   - Use `len(contents)` for the character count.
3. In `main()`, print a header, read the filename, open and read the file
   inside a `try`/`except` that catches `FileNotFoundError` and `OSError`,
   compute the stats, and print them.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `read_filename(prompt)` — loops until the user enters a non-empty filename;
  prints a message and asks again otherwise. Returns `None` if input ends.
- `count_stats(contents)` — counts newlines for lines (adding one if the file
  is non-empty and doesn't end with `\n`), counts words with
  `len(contents.split())`, and counts characters with `len(contents)`.
- `main()` — prints the header, reads the filename (checking for `None`),
  opens and reads the file inside a `try`/`except` that catches
  `FileNotFoundError` and `OSError`, unpacks the stats tuple, and prints
  the results.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/33-count-lines-words-characters/main.py
```

Sample run (user input shown in **bold**):

```
Count Lines, Words, and Characters
Enter the filename to analyze: sample.txt
File: sample.txt
Lines: 1
Words: 4
Characters: 24
```

Real output captured from the terminal:

- `src32.txt` containing `Hello from source file.` → `File: src32.txt`,
  `Lines: 1`, `Words: 4`, `Characters: 24`
- A nonexistent file → `Error: the file 'missing.txt' was not found.`
- Empty filename → `Filename cannot be empty. Please try again.`

## 7. Key concepts learned

- `open()` in read mode and `file.read()`.
- `.count("\n")` to count newlines.
- `.split()` with no arguments to split on any whitespace.
- `len()` for character and word counts.
- `try`/`except FileNotFoundError` and `try`/`except OSError`.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a count of unique words. Build a `set` of the lower-cased words and print
its size alongside the total word count. Test with a file that has repeated
words.
