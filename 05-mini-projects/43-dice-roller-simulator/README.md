# Dice Roller Simulator

## 1. The problem

Rolling dice is a common part of many games. A beginner needs a program that
simulates rolling one or more six-sided dice, shows each result and the total,
and lets the user roll again.

## 2. What the program does

This program:

- Asks the user how many dice to roll.
- Rolls that many dice (random numbers from 1 to 6).
- Shows each individual result and the total.
- Asks whether to roll again, repeating until the user says no.

## 3. The approach, step by step

1. Import `random` and `time` (not needed here, but `random` is enough).
2. Define `MIN_DICE = 1`.
3. Write `read_dice_count(prompt)` which loops until the user enters a valid
   positive integer.
4. Write `roll_dice(count)` which returns a list of `count` random integers
   from 1 to 6 using a list comprehension and `random.randint()`.
5. In `main()`, loop: read the count, roll, print results and total, ask
   whether to roll again, and break if the answer is not "y".
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import random` — for `random.randint(1, 6)` to simulate a die roll.
- `MIN_DICE = 1` — the minimum number of dice allowed.
- `read_dice_count(prompt)` — loops until `int(line)` succeeds and the value
  is at least 1; on `ValueError` or a too-small value it prints a message and
  asks again. Returns `None` if input ends.
- `roll_dice(count)` — uses a list comprehension `[random.randint(1, 6) for
  _ in range(count)]` to create a list of `count` die rolls.
- `main()` — loops: reads the count, rolls the dice, prints `You rolled:`
  followed by comma-separated results, prints the `Total:`, asks whether to
  roll again, and breaks when the answer is not `"y"`.
- `", ".join(str(r) for r in rolls)` — converts each roll to a string and
  joins them with commas.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/43-dice-roller-simulator/main.py
```

Sample run (user input shown in **bold**):

```
Dice Roller Simulator
How many dice do you want to roll? 2
You rolled: 4, 2
Total: 6
Roll again? (y/n): n
Thanks for rolling!
```

Real output captured from the terminal:

- `2` → `You rolled: 1, 1` and `Total: 2` (results vary randomly)
- `1` → `You rolled: 6` and `Total: 6`
- Invalid text → `Invalid input. Please enter a whole number.`
- `0` → `Please roll at least one die.`
- `n` at the roll-again prompt → `Thanks for rolling!`

## 7. Key concepts learned

- `random.randint(1, 6)` for simulating a die roll.
- List comprehensions to build a list of random values.
- `sum()` to add up the dice results.
- `str.join()` to create a comma-separated display string.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Let the user choose the number of sides on each die (4, 6, 8, 10, 12, or 20)
and pass that to `roll_dice()` as a parameter. Test with a 20-sided die.
