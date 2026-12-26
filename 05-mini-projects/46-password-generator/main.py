"""Password generator.

Generates a secure random password of a user-specified length.

The program asks the user how long they want the password to be, then builds
it from letters (upper and lower case), digits, and punctuation using the
secrets module (cryptographically strong randomness). It prints the password
so the user can copy it.
"""

import string
import secrets

MIN_LENGTH = 6
MAX_LENGTH = 128


def read_length(prompt):
    """Prompt for a password length until a valid integer in range is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            length = int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if length < MIN_LENGTH or length > MAX_LENGTH:
            print(f"Length must be between {MIN_LENGTH} and {MAX_LENGTH}.")
            continue
        return length


def generate_password(length):
    """Return a random password of the given length."""
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return "".join(secrets.choice(alphabet) for _ in range(length))


def main():
    """Run the password generator program."""
    print("Password Generator")
    print(f"Password length must be between {MIN_LENGTH} and {MAX_LENGTH} characters.")

    length = read_length("How long do you want the password? ")
    if length is None:
        print("Input ended. Goodbye!")
        return

    password = generate_password(length)
    print(f"Your password: {password}")


if __name__ == "__main__":
    main()
