# Count Vowels and Consonants

## 1. The problem

Given a piece of text, we want to count how many vowels (a, e, i, o, u) and
how many consonants (all other letters) it contains. Spaces, digits, and
punctuation are ignored. A beginner needs a program that reads text and
prints both counts.

## 2. What the program does

This program asks the user for some text, validates that it is non-empty,
then loops through each character: letters that are vowels (a, e, i, o, u,
upper or lower case) increment the vowel count, other letters increment the
consonant count, and non-letters are ignored. It prints both totals.

## 3. The approach, step by step

1. Define a set `VOWELS = set("aeiouAEIOU")` for fast membership testing.
2. Write `read_text(prompt)` which loops until the user enters non-empty
   text (after stripping whitespace).
3. Write `count_vowels_and_consonants(text)` which loops over each
   character, skips non-alphabetic characters with `isalpha()`, and counts
   vowels versus consonants.
4. In `main()`, print a header, read the text, call the counting function,
   and print both counts.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Count vowels and consonants.

Counts the vowels and consonants in a text string entered by the user.

The program treats the letters a, e, i, o, u (upper or lower case) as vowels,
all other alphabetic characters as consonants, and ignores spaces, digits,
and punctuation.
"""


VOWELS = set("aeiouAEIOU")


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


def count_vowels_and_consonants(text):
    """Return (vowel_count, consonant_count) for the given text."""
    vowels = 0
    consonants = 0
    for char in text:
        if not char.isalpha():
            continue
        if char in VOWELS:
            vowels += 1
        else:
            consonants += 1
    return vowels, consonants


def main():
    """Run the count vowels and consonants program."""
    print("Count Vowels and Consonants")

    text = read_text("Enter some text: ")
    if text is None:
        print("Input ended. Goodbye!")
        return

    vowels, consonants = count_vowels_and_consonants(text)
    print(f"Vowels: {vowels}")
    print(f"Consonants: {consonants}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `VOWELS = set("aeiouAEIOU")` — a set of all vowel characters (upper and
  lower case) for fast `in` testing.
- `read_text(prompt)` — loops until the user enters text that is not blank
  after `strip()`; prints a message and asks again otherwise. Returns `None`
  if input ends.
- `count_vowels_and_consonants(text)` — loops over each character, skips
  non-letters with `continue`, increments `vowels` if the character is in
  `VOWELS`, otherwise increments `consonants`.
- `main()` — prints the header, reads the text (checking for `None`),
  unpacks the two counts, and prints them.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/17-count-vowels-consonants/main.py
```

Sample run (user input shown in **bold**):

```
Count Vowels and Consonants
Enter some text: Hello World!
Vowels: 3
Consonants: 7
```

Real output captured from the terminal:

- `Hello World!` → `Vowels: 3`, `Consonants: 7` (e, o, o are vowels; H, l, l,
  W, r, l, d are consonants; space and ! are ignored)
- `AEIOU` → `Vowels: 5`, `Consonants: 0`
- `12345` → `Vowels: 0`, `Consonants: 0` (digits ignored)
- Empty input → `Please enter some text.` then asks again

## 7. Key concepts learned

- Sets for fast membership testing (`char in VOWELS`).
- String method `.isalpha()` to test whether a character is a letter.
- Iterating over a string character by character.
- `try`/`except EOFError` for safe input handling.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Also count the number of words in the text (split on whitespace) and print
it. For example, `Hello World!` has 2 words. Add a `count_words()` function
using `len(text.split())` and test with several sentences.
