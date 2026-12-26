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
