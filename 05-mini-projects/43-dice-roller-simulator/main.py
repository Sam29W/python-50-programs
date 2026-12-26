"""Dice roller simulator.

Simulates rolling one or more six-sided dice.

The program asks the user how many dice to roll, rolls them, shows each
individual result and the total, and asks whether to roll again. Invalid
input is handled gracefully.
"""

import random

MIN_DICE = 1


def read_dice_count(prompt):
    """Prompt for the number of dice until a valid positive integer is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            count = int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if count < MIN_DICE:
            print("Please roll at least one die.")
            continue
        return count


def roll_dice(count):
    """Return a list of `count` random dice rolls (1-6 each)."""
    return [random.randint(1, 6) for _ in range(count)]


def main():
    """Run the dice roller simulator."""
    print("Dice Roller Simulator")

    while True:
        count = read_dice_count("How many dice do you want to roll? ")
        if count is None:
            print("Input ended. Goodbye!")
            return

        rolls = roll_dice(count)
        print("You rolled:", ", ".join(str(r) for r in rolls))
        print("Total:", sum(rolls))

        try:
            again = input("Roll again? (y/n): ").strip().lower()
        except EOFError:
            print("Input ended. Goodbye!")
            return
        if again != "y":
            print("Thanks for rolling!")
            break


if __name__ == "__main__":
    main()
