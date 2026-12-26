"""Word frequency counter.

Counts how many times each word appears in a text entered by the user.

The program reads a line of text, splits it into words, normalizes each word
to lower case and strips surrounding punctuation, counts occurrences with a
dictionary, and prints the results sorted alphabetically.
"""

import string


def read_text(prompt):
    """Prompt for text until a non-empty string is entered."""
    while True:
        try:
            text = input(prompt)
        except EOFError:
            return None
        if text.strip() == "":
            print("Please enter some text.")
            continue
        return text


def count_words(text):
    """Return a dictionary mapping each normalized word to its count."""
    counts = {}
    for raw_word in text.split():
        word = raw_word.strip(string.punctuation).lower()
        if word == "":
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def main():
    """Run the word frequency counter program."""
    print("Word Frequency Counter")

    text = read_text("Enter some text: ")
    if text is None:
        print("Input ended. Goodbye!")
        return

    counts = count_words(text)

    if not counts:
        print("No words found.")
        return

    print("Word counts:")
    for word in sorted(counts):
        print(f"  {word}: {counts[word]}")


if __name__ == "__main__":
    main()
