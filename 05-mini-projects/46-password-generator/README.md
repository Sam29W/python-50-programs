# Password Generator

## 1. The problem

A secure password should be hard to guess and include a mix of letters,
digits, and symbols. A beginner needs a program that generates a random
password of a user-specified length.

## 2. What the program does

This program:

- Asks the user how long they want the password to be (between 6 and 128
  characters).
- Builds the password from upper-case letters, lower-case letters, digits,
  and punctuation.
- Uses the `secrets` module (cryptographically strong randomness) instead of
  `random`, so the passwords are suitable for security-sensitive use.
- Prints the generated password.

## 3. The approach, step by step

1. Import `string` and `secrets`.
2. Define `MIN_LENGTH = 6` and `MAX_LENGTH = 128`.
3. Write `read_length(prompt)` which loops until the user enters a valid
   integer in the allowed range.
4. Write `generate_password(length)` which builds an alphabet from
   `string.ascii_letters + string.digits + string.punctuation` and picks
   `length` random characters with `secrets.choice()`.
5. In `main()`, print a header, read the length, generate the password, and
   print it.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import string` — provides `ascii_letters`, `digits`, and `punctuation`.
- `import secrets` — provides `secrets.choice()`, a cryptographically strong
  random choice suitable for passwords.
- `MIN_LENGTH = 6`, `MAX_LENGTH = 128` — the allowed password length range.
- `read_length(prompt)` — loops until `int(line)` succeeds and the value is
  within `[MIN_LENGTH, MAX_LENGTH]`; prints an error otherwise. Returns
  `None` if input ends.
- `generate_password(length)` — builds the alphabet and joins `length`
  randomly chosen characters with `"".join(secrets.choice(alphabet) for ...)`.
- `main()` — prints the header, reads the length, generates and prints the
  password.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/46-password-generator/main.py
```

Sample run (user input shown in **bold**):

```
Password Generator
Password length must be between 6 and 128 characters.
How long do you want the password? 12
Your password: kL9#mP2@vQ!z
```

Real output captured from the terminal:

- `12` → `Your password: 'wNm,IXC/<-1` (a 12-character password; exact
  characters vary randomly each run)
- `6` → a 6-character password
- `128` → a 128-character password
- `4` → `Length must be between 6 and 128 characters.`
- Invalid text → `Invalid input. Please enter a whole number.`

## 7. Key concepts learned

- `string.ascii_letters`, `string.digits`, `string.punctuation` for building
  a character set.
- `secrets.choice()` for cryptographically strong random selection.
- `"".join(...)` to build a string from individual characters.
- Input validation with a range check.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add an option to exclude ambiguous characters (like `O`, `0`, `l`, `1`) so
the password is easier to read. Let the user answer yes/no, build a
different alphabet when they choose to exclude them, and test both ways.
