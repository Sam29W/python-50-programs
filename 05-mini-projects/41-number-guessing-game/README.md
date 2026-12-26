# Number Guessing Game

## 1. The problem

A classic beginner game: the computer picks a secret number, and the player
tries to guess it. After each guess the computer says whether the guess was
too high, too low, or correct. The player keeps guessing until they find the
number, and the program counts how many attempts it took.

## 2. What the program does

This program:

- Picks a random number between 1 and 100.
- Repeatedly asks the user for a guess.
- After each guess, prints "Too low", "Too high", or "Correct!".
- Counts the number of attempts and prints it when the user guesses right.
- Handles invalid input (non-numeric guesses) gracefully.

## 3. The approach, step by step

1. Import `random` and define constants `LOW = 1`, `HIGH = 100`.
2. Write `read_guess(prompt)` which loops until the user enters a valid
   integer, catching `ValueError` for non-numeric input.
3. In `main()`:
   - Print a header and the range.
   - Generate the secret number with `random.randint(LOW, HIGH)`.
   - Start `attempts` at 0.
   - Loop: read a guess, increment attempts, compare to the secret, print the
     hint, and break when correct.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Number guessing game.

The computer picks a random number and the user tries to guess it.

The program generates a random number between 1 and 100, then repeatedly
asks the user for a guess. After each guess it says whether the guess was too
high, too low, or correct, and counts the number of attempts. Invalid input
is handled gracefully.
"""

import random

LOW = 1
HIGH = 100


def read_guess(prompt):
    """Prompt for a guess until a valid integer is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            return int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main():
    """Run the number guessing game."""
    print("Number Guessing Game")
    print(f"I'm thinking of a number between {LOW} and {HIGH}.")

    secret = random.randint(LOW, HIGH)
    attempts = 0

    while True:
        guess = read_guess("Enter your guess: ")
        if guess is None:
            print("Input ended. Goodbye!")
            return

        attempts += 1

        if guess < secret:
            print("Too low. Try again!")
        elif guess > secret:
            print("Too high. Try again!")
        else:
            print(f"Correct! You guessed it in {attempts} attempt(s).")
            break


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import random` — brings in the random module for `random.randint()`.
- `LOW = 1`, `HIGH = 100` — the range of the secret number.
- `read_guess(prompt)` — loops until `int(line)` succeeds; on `ValueError`
  prints a message and asks again. Returns `None` if input ends.
- `main()` — prints the header, generates `secret = random.randint(LOW,
  HIGH)`, then loops reading guesses:
  - `guess < secret` → `Too low. Try again!`
  - `guess > secret` → `Too high. Try again!`
  - equal → `Correct! You guessed it in X attempt(s).` and break.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/41-number-guessing-game/main.py
```

Sample run (user input shown in **bold**):

```
Number Guessing Game
I'm thinking of a number between 1 and 100.
Enter your guess: 50
Too high. Try again!
Enter your guess: 25
Too low. Try again!
Enter your guess: 38
Correct! You guessed it in 3 attempt(s).
```

Real output captured from the terminal:

- `50` (when secret is lower) → `Too high. Try again!`
- `25` (when secret is higher) → `Too low. Try again!`
- correct guess → `Correct! You guessed it in 3 attempt(s).`
- Invalid text → `Invalid input. Please enter a whole number.`

The secret number changes every time you run the program, so the number of
attempts will vary.

## 7. Key concepts learned

- `random.randint()` to generate a random integer.
- `while` loop that runs until a condition is met (correct guess).
- Counting attempts in a variable.
- `try`/`except ValueError` for input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Let the user choose the range: ask for a low and high bound, then generate
the secret number in that range. Also, after the game ends, ask whether the
user wants to play again and wrap the whole game in a loop.
