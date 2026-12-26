"""Countdown timer.

Counts down from a number of seconds entered by the user.

The program reads a number of seconds, then counts down one second at a
time, printing the remaining time. When it reaches zero, it prints a
"Time's up!" message. Invalid input is handled gracefully.
"""

import time

MIN_SECONDS = 1


def read_seconds(prompt):
    """Prompt for a countdown length until a valid positive integer is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            seconds = int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if seconds < MIN_SECONDS:
            print("Please enter a number of seconds of at least 1.")
            continue
        return seconds


def main():
    """Run the countdown timer program."""
    print("Countdown Timer")

    seconds = read_seconds("Enter the countdown time in seconds: ")
    if seconds is None:
        print("Input ended. Goodbye!")
        return

    print("Countdown starting...")
    for remaining in range(seconds, 0, -1):
        print(f"{remaining} second(s) remaining...")
        time.sleep(1)
    print("Time's up!")


if __name__ == "__main__":
    main()
