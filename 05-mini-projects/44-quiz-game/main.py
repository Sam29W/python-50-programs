"""Quiz game.

Asks the user a set of multiple-choice questions and reports their score.

The program stores questions as dictionaries with a question text, a list of
options, and the index of the correct option. It asks each question in turn,
validates the user's answer, tells them whether they were right, and prints
the final score at the end.
"""


QUESTIONS = [
    {
        "question": "What is the capital of France?",
        "options": ["London", "Berlin", "Paris", "Madrid"],
        "answer": 2,
    },
    {
        "question": "Which language is used to write these programs?",
        "options": ["Java", "Python", "C++", "Ruby"],
        "answer": 1,
    },
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": 1,
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Venus", "Mars", "Jupiter"],
        "answer": 2,
    },
    {
        "question": "What does CPU stand for?",
        "options": ["Central Process Unit", "Central Processing Unit",
                    "Computer Personal Unit", "Central Processor Unit"],
        "answer": 1,
    },
]


def read_answer(prompt, option_count):
    """Prompt for an answer until a valid option number (1-based) is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            answer = int(line)
        except ValueError:
            print("Invalid input. Please enter the number of the option.")
            continue
        if 1 <= answer <= option_count:
            return answer
        print(f"Please enter a number between 1 and {option_count}.")


def run_quiz(questions):
    """Run the quiz and return the number of correct answers."""
    score = 0
    for index, q in enumerate(questions, start=1):
        print(f"\nQuestion {index}: {q['question']}")
        for i, option in enumerate(q["options"], start=1):
            print(f"  {i}. {option}")

        answer = read_answer("Your answer (number): ", len(q["options"]))
        if answer is None:
            print("Input ended. Goodbye!")
            return None

        if answer - 1 == q["answer"]:
            print("Correct!")
            score += 1
        else:
            correct = q["options"][q["answer"]]
            print(f"Wrong. The correct answer was: {correct}")

    return score


def main():
    """Run the quiz game."""
    print("Quiz Game")
    print(f"Answer {len(QUESTIONS)} multiple-choice questions.")

    score = run_quiz(QUESTIONS)
    if score is None:
        return

    print(f"\nQuiz complete! Your score: {score} / {len(QUESTIONS)}")
    if score == len(QUESTIONS):
        print("Perfect score! Well done!")
    elif score >= len(QUESTIONS) // 2:
        print("Good job!")
    else:
        print("Keep practicing!")


if __name__ == "__main__":
    main()
