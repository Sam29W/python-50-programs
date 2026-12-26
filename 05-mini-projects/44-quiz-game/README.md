# Quiz Game

## 1. The problem

A quiz asks the user multiple-choice questions and scores their answers. A
beginner needs a program that stores a set of questions, asks each one,
checks the answer, and reports the final score.

## 2. What the program does

This program:

- Stores five multiple-choice questions (each with a question, options, and
  the correct option index).
- Asks each question in turn, showing the numbered options.
- Validates the user's answer (must be a valid option number).
- Tells the user whether each answer is correct and shows the correct answer
  when wrong.
- Prints the final score (e.g. `3 / 5`) with a short message.

## 3. The approach, step by step

1. Define `QUESTIONS`, a list of dictionaries, each with `"question"`,
   `"options"` (a list), and `"answer"` (the index of the correct option).
2. Write `read_answer(prompt, option_count)` which loops until the user
   enters a valid option number (1-based).
3. Write `run_quiz(questions)` which loops over the questions, prints each
   one with its options, reads the answer, checks it against `q["answer"]`,
   and returns the score.
4. In `main()`, print a header, run the quiz, and print the final score with
   a message (perfect, good, or keep practicing).
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `QUESTIONS` — a list of question dictionaries. `"answer"` is the zero-based
  index of the correct option in `"options"`.
- `read_answer(prompt, option_count)` — loops until `int(line)` succeeds and
  the value is between 1 and `option_count`; prints an error otherwise.
  Returns `None` if input ends.
- `run_quiz(questions)` — loops with `enumerate(questions, start=1)`,
  prints each question and its numbered options, reads the answer, checks
  `answer - 1 == q["answer"]`, and counts correct answers.
- `main()` — prints the header, calls `run_quiz()`, prints the final score
  as `X / Y`, and prints a message depending on the score.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 05-mini-projects/44-quiz-game/main.py
```

Sample run (user input shown in **bold**):

```
Quiz Game
Answer 5 multiple-choice questions.

Question 1: What is the capital of France?
  1. London
  2. Berlin
  3. Paris
  4. Madrid
Your answer (number): 3
Correct!

Question 2: Which language is used to write these programs?
  1. Java
  2. Python
  3. C++
  4. Ruby
Your answer (number): 2
Correct!

Quiz complete! Your score: 2 / 5
Keep practicing!
```

Real output captured from the terminal:

- Answer `3` for question 1 → `Correct!` (Paris is at index 2)
- Answer `2` for question 2 → `Correct!` (Python is at index 1)
- Wrong answer → `Wrong. The correct answer was: Paris`
- Invalid input → `Invalid input. Please enter the number of the option.`

## 7. Key concepts learned

- Lists of dictionaries to store structured quiz data.
- `enumerate(questions, start=1)` for numbered questions.
- Validating input against a range (`1 <= answer <= option_count`).
- Comparing the user's 1-based answer to a 0-based correct index.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add more questions to the `QUESTIONS` list, including some with only two
options (true/false). The program already uses `len(q["options"])` so any
number of options works. Test with at least 8 questions.
