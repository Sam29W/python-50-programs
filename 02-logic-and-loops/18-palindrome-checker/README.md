# Palindrome Checker

## 1. The problem

A palindrome is a word, phrase, or sentence that reads the same forwards and
backwards when you ignore case, spaces, and punctuation. For example, "Race
car" and "A man, a plan, a canal: Panama" are palindromes. A beginner needs a
program that reads text and reports whether it is a palindrome.

## 2. What the program does

This program asks the user for some text, validates that it is non-empty,
normalizes it by removing everything that is not a letter or digit and
converting to lower case, then checks whether the cleaned text reads the same
forwards and backwards. It prints whether the original text is a palindrome.

## 3. The approach, step by step

1. Import `re` for regular expressions.
2. Write `read_text(prompt)` which loops until the user enters non-empty
   text (after stripping whitespace).
3. Write `normalize(text)` which lowercases the text and removes every
   character that is not a letter or digit using `re.sub(r"[^a-z0-9]", "",
   text.lower())`.
4. Write `is_palindrome(text)` which normalizes the text and compares it to
   its reverse (`cleaned[::-1]`).
5. In `main()`, print a header, read the text, call `is_palindrome()`, and
   print the result.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Palindrome checker.

Determines whether a text string entered by the user is a palindrome.

A palindrome reads the same forwards and backwards, ignoring case, spaces,
and punctuation. For example, "Race car" and "A man, a plan, a canal: Panama"
are palindromes.
"""


import re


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


def normalize(text):
    """Return a lowercase string containing only alphanumeric characters."""
    return re.sub(r"[^a-z0-9]", "", text.lower())


def is_palindrome(text):
    """Return True if `text` is a palindrome, otherwise False."""
    cleaned = normalize(text)
    return cleaned == cleaned[::-1]


def main():
    """Run the palindrome checker program."""
    print("Palindrome Checker")

    text = read_text("Enter some text: ")
    if text is None:
        print("Input ended. Goodbye!")
        return

    if is_palindrome(text):
        print(f"'{text}' is a palindrome.")
    else:
        print(f"'{text}' is not a palindrome.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import re` — brings in the regular expression module for text cleaning.
- `read_text(prompt)` — loops until the user enters text that is not blank
  after `strip()`; prints a message and asks again otherwise. Returns `None`
  if input ends.
- `normalize(text)` — converts to lowercase and removes every character that
  is not `a-z` or `0-9`, leaving a clean alphanumeric string.
- `is_palindrome(text)` — normalizes the text, then compares it to its reverse
  using slice notation `cleaned[::-1]` (which reverses a string). Returns
  `True` if they match, otherwise `False`.
- `main()` — prints the header, reads the text (checking for `None`),
  calls `is_palindrome()`, and prints whether the original text is a
  palindrome.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/18-palindrome-checker/main.py
```

Sample runs (user input shown in **bold**):

```
Palindrome Checker
Enter some text: Race car
'Race car' is a palindrome.
```

```
Palindrome Checker
Enter some text: Hello
'Hello' is not a palindrome.
```

Real output captured from the terminal:

- `Race car` → `'Race car' is a palindrome.` (cleaned to "racecar")
- `Hello` → `'Hello' is not a palindrome.` (cleaned to "hello")
- `A man, a plan, a canal: Panama` → is a palindrome.
- `12321` → is a palindrome.
- Empty input → `Please enter some text.` then asks again

## 7. Key concepts learned

- Regular expressions with `re.sub()` to clean text.
- String slicing `[::-1]` to reverse a string.
- String methods `.lower()` and `.strip()`.
- Case-insensitive and punctuation-insensitive comparison.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Make the program interactive: keep asking the user for text and reporting
whether each entry is a palindrome until they type "quit". Reuse
`is_palindrome()` in a loop and test with several phrases.
