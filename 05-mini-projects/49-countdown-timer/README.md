# Countdown Timer

## 1. The problem

A countdown timer counts down from a number of seconds to zero, printing the
remaining time each second, and announces when time is up. A beginner needs a
program that does this using Python's `time.sleep()` to pause between ticks.

## 2. What the program does

This program:

- Asks the user for a countdown time in seconds (at least 1).
- Counts down one second at a time, printing the remaining seconds.
- Waits one second between each tick using `time.sleep(1)`.
- Prints `Time's up!` when the countdown reaches zero.

## 3. The approach, step by step

1. Import `time`.
2. Define `MIN_SECONDS = 1`.
3. Write `read_seconds(prompt)` which loops until the user enters a valid
   integer of at least 1.
4. In `main()`, print a header, read the seconds, then loop from `seconds`
   down to 1 with `range(seconds, 0, -1)`, printing the remaining time and
   sleeping one second each iteration. Finally print `Time's up!`.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import time` — brings in the `time` module for `time.sleep()`.
- `MIN_SECONDS = 1` — the minimum countdown length allowed.
- `read_seconds(prompt)` — loops until `int(line)` succeeds and the value is
  ≥ 1; on `ValueError` or a too-small value it prints a message and asks
  again. Returns `None` if input ends.
- `main()` — prints the header, reads the seconds (checking for `None`),
  prints `Countdown starting...`, then loops `range(seconds, 0, -1)` to count
  down, printing each remaining value and sleeping one second with
  `time.sleep(1)`. After the loop, prints `Time's up!`.
- `range(seconds, 0, -1)` — produces the numbers `seconds, seconds-1, ..., 1`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/49-countdown-timer/main.py
```

Sample run (user input shown in **bold**):

```
Countdown Timer
Enter the countdown time in seconds: 3
Countdown starting...
3 second(s) remaining...
2 second(s) remaining...
1 second(s) remaining...
Time's up!
```

Real output captured from the terminal:

- `3` → counts down `3`, `2`, `1` second(s) remaining, then `Time's up!`
  (each line appears one second apart)
- `5` → counts down `5`, `4`, `3`, `2`, `1`, then `Time's up!`
- Invalid text → `Invalid input. Please enter a whole number.`
- `0` or negative → `Please enter a number of seconds of at least 1.`

Note: when testing with piped input, the program still sleeps between ticks,
so a longer countdown takes proportionally longer to finish.

## 7. Key concepts learned

- `time.sleep(1)` to pause execution for one second.
- `range(start, stop, step)` with a negative step to count down.
- `try`/`except ValueError` for integer input validation.
- Rejecting invalid domain values (less than 1 second).
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Display the countdown in minutes and seconds (for example, `1:30` for 90
seconds) instead of just seconds. Use integer division and modulo:
`minutes = remaining // 60`, `secs = remaining % 60`. Test with 65 seconds.
