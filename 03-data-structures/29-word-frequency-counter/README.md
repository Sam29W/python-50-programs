# Word Frequency Counter

## 1. The problem

Given a piece of text, we want to know how many times each word appears.
For example, in "Hello world! Hello again, world.", the word "hello" appears
twice and "world" appears twice. A beginner needs a program that reads text
and prints each word with its count.

## 2. What the program does

This program asks the user for some text, validates that it is non-empty,
splits it into words, normalizes each word (lower case, strip surrounding
punctuation), counts occurrences using a dictionary, and prints the results
sorted alphabetically.

## 3. The approach, step by step

1. Import `string` to access `string.punctuation`.
2. Write `read_text(prompt)` which loops until the user enters non-empty
   text (after stripping whitespace).
3. Write `count_words(text)`:
   - Start with an empty counts dictionary.
   - Split the text into words with `.split()`.
   - For each word, strip surrounding punctuation with `.strip(string.punctuation)`
     and convert to lower case with `.lower()`.
   - Skip words that become empty after stripping.
   - Use `counts.get(word, 0) + 1` to increment the count.
   - Return the dictionary.
4. In `main()`, print a header, read the text, call `count_words()`, and
   print the results sorted alphabetically with `sorted(counts)`.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import string` — brings in the string module so we can use
  `string.punctuation` (all punctuation characters).
- `read_text(prompt)` — loops until the user enters text that is not blank
  after `strip()`; prints a message and asks again otherwise. Returns `None`
  if input ends.
- `count_words(text)` — splits the text into words, normalizes each one
  (strip punctuation, lower case), skips empty results, and increments each
  word's count with `counts.get(word, 0) + 1`.
- `main()` — prints the header, reads the text (checking for `None`),
  counts the words, and prints them sorted alphabetically with `sorted(counts)`.
- `sorted(counts)` — returns the dictionary's keys in alphabetical order.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 03-data-structures/29-word-frequency-counter/main.py
```

Sample run (user input shown in **bold**):

```
Word Frequency Counter
Enter some text: Hello world! Hello again, world.
Word counts:
  again: 1
  hello: 2
  world: 2
```

Real output captured from the terminal:

- `Hello world! Hello again, world.` → `again: 1`, `hello: 2`, `world: 2`
- `apple banana apple` → `apple: 2`, `banana: 1`
- Empty input → `Please enter some text.` then asks again

## 7. Key concepts learned

- Dictionaries for counting with `counts.get(word, 0) + 1`.
- `.split()` to break text into words.
- `.strip(string.punctuation)` to remove surrounding punctuation.
- `.lower()` for case-insensitive counting.
- `sorted(counts)` to iterate keys in alphabetical order.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Print the words in order of frequency (most common first) instead of
alphabetically. Use `sorted(counts, key=counts.get, reverse=True)` and test
with a sentence where some words appear more often than others.
