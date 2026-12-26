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
