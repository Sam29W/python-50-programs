# Rock, Paper, Scissors Game

## 1. The problem

Rock-paper-scissors is a classic two-player hand game. A beginner needs a
program where the user plays against the computer: both pick rock, paper, or
scissors, and the program decides the winner using the standard rules.

## 2. What the program does

This program:

- Lets the user choose rock, paper, or scissors (or quit).
- Picks a random choice for the computer.
- Decides the winner: rock beats scissors, scissors beat paper, paper beats
  rock.
- Keeps score across rounds (player wins, computer wins, ties).
- Prints the score after each round and the final score when the user quits.

## 3. The approach, step by step

1. Import `random` and define `CHOICES = ("rock", "paper", "scissors")`.
2. Define `WINNER_MESSAGE`, a dictionary mapping winning `(player, computer)`
   pairs to a message.
3. Write `read_choice(prompt)` which loops until the user enters a valid
   choice or "quit".
4. Write `decide_winner(player, computer)` which returns `"player"`,
   `"computer"`, or `"tie"`.
5. In `main()`, loop: read the player's choice, pick the computer's choice,
   decide the winner, update the score, and print it. Break when the user
   quits.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Rock, Paper, Scissors game.

The user plays rock-paper-scissors against the computer.

The program lets the user choose rock, paper, or scissors, the computer
chooses randomly, and the program decides the winner using the standard
rules (rock beats scissors, scissors beats paper, paper beats rock). It
keeps score across rounds and lets the user play until they choose to quit.
"""

import random

CHOICES = ("rock", "paper", "scissors")
WINNER_MESSAGE = {
    ("rock", "scissors"): "Rock smashes scissors!",
    ("scissors", "paper"): "Scissors cut paper!",
    ("paper", "rock"): "Paper covers rock!",
}


def read_choice(prompt):
    """Prompt for a choice until rock, paper, scissors, or quit is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        choice = line.strip().lower()
        if choice in CHOICES or choice == "quit":
            return choice
        print("Invalid choice. Please choose rock, paper, scissors, or quit.")


def decide_winner(player, computer):
    """Return 'player', 'computer', or 'tie' based on the two choices."""
    if player == computer:
        return "tie"
    if (player, computer) in WINNER_MESSAGE:
        return "player"
    return "computer"


def main():
    """Run the rock-paper-scissors game."""
    print("Rock, Paper, Scissors")
    print("Choices: rock, paper, scissors. Type 'quit' to end the game.")

    player_score = 0
    computer_score = 0

    while True:
        player = read_choice("Your choice (rock/paper/scissors/quit): ")
        if player is None:
            print("Input ended. Goodbye!")
            return
        if player == "quit":
            break

        computer = random.choice(CHOICES)
        print(f"Computer chose: {computer}")

        result = decide_winner(player, computer)
        if result == "tie":
            print("It's a tie!")
        elif result == "player":
            print(f"{WINNER_MESSAGE[(player, computer)]} You win!")
            player_score += 1
        else:
            print(f"{WINNER_MESSAGE[(computer, player)]} Computer wins!")
            computer_score += 1

        print(f"Score — You: {player_score}, Computer: {computer_score}\n")

    print(f"Final score — You: {player_score}, Computer: {computer_score}")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import random` — for `random.choice()` to pick the computer's move.
- `CHOICES` — a tuple of the three valid moves.
- `WINNER_MESSAGE` — maps each winning `(player, computer)` pair to a
  descriptive message.
- `read_choice(prompt)` — loops until the user enters a valid choice or
  `"quit"`; prints an error otherwise. Returns `None` if input ends.
- `decide_winner(player, computer)` — returns `"tie"` if equal, `"player"`
  if the pair is in `WINNER_MESSAGE`, otherwise `"computer"`.
- `main()` — keeps `player_score` and `computer_score`, loops through rounds,
  updates scores, and prints the final score when the user quits.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/42-rock-paper-scissors-game/main.py
```

Sample run (user input shown in **bold**):

```
Rock, Paper, Scissors
Choices: rock, paper, scissors. Type 'quit' to end the game.
Your choice (rock/paper/scissors/quit): rock
Computer chose: scissors
Rock smashes scissors! You win!
Score — You: 1, Computer: 0

Your choice (rock/paper/scissors/quit): quit
Final score — You: 1, Computer: 0
Thanks for playing!
```

Real output captured from the terminal:

- `rock` vs computer `scissors` → `Rock smashes scissors! You win!`
- Same choice → `It's a tie!`
- Invalid choice → `Invalid choice. Please choose rock, paper, scissors, or quit.`
- `quit` → `Final score — You: X, Computer: Y` and `Thanks for playing!`

## 7. Key concepts learned

- `random.choice()` to pick a random element from a tuple.
- Dictionaries mapping tuples to messages.
- Keeping score across loop iterations.
- Case-insensitive input with `.lower()`.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a "best of N" mode: ask the user how many rounds to play, play that many
rounds (regardless of ties), and declare an overall winner at the end. Test
with 3 and 5 rounds.
