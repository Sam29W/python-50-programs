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
