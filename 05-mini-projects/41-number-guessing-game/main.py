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
