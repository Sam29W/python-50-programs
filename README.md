# python-50-programs

50 unique Python programs, from easy to intermediate — a beginner-friendly
collection for learning and practicing Python 3 using only the standard
library.

Each program lives in its own folder with `main.py` and a teaching-focused
`README.md` that explains the problem, the approach step by step, the full
code, a line-by-line explanation, how to run it with real sample output, key
concepts learned, and a "try it yourself" exercise.

## Repository structure

```
python-50-programs/
  README.md
  PROGRESS.md
  .gitignore
  01-basics/            (programs 01-10)   — Easy
  02-logic-and-loops/   (programs 11-20)   — Easy / Medium
  03-data-structures/   (programs 21-30)   — Medium
  04-files-and-oop/     (programs 31-40)   — Medium
  05-mini-projects/     (programs 41-50)   — Medium
```

Each program folder, e.g. `01-basics/01-temperature-converter/`, contains:

- `main.py` — the runnable program (Python 3, standard library only).
- `README.md` — a plain-English walkthrough as if teaching a student.

## How to run the programs

From the repository root, run any program with:

```
python <folder>/main.py
```

For example:

```
python 01-basics/01-temperature-converter/main.py
python 05-mini-projects/41-number-guessing-game/main.py
```

Programs that read input work interactively. You can also pipe input in:

```
echo "100" | python 01-basics/08-kilometer-to-miles/main.py
```

All programs use Python 3 and the standard library only — no `pip install`
needed. Every program validates invalid input and uses
`if __name__ == "__main__":`.

## Table of all 50 programs

| # | Program | Folder | Difficulty |
|---:|---|---|---|
| 1 | Temperature Converter | `01-basics/01-temperature-converter/` | Easy |
| 2 | Simple Calculator | `01-basics/02-simple-calculator/` | Easy |
| 3 | Circle Area & Circumference | `01-basics/03-circle-area-circumference/` | Easy |
| 4 | Leap Year Checker | `01-basics/04-leap-year-checker/` | Easy |
| 5 | Number Sign Classifier | `01-basics/05-number-sign-classifier/` | Easy |
| 6 | Age in Days | `01-basics/06-age-in-days/` | Easy |
| 7 | Swap Two Numbers | `01-basics/07-swap-two-numbers/` | Easy |
| 8 | Kilometer to Miles Converter | `01-basics/08-kilometer-to-miles/` | Easy |
| 9 | Average of Three Numbers | `01-basics/09-average-of-three-numbers/` | Easy |
| 10 | Odd or Even Checker | `01-basics/10-odd-or-even/` | Easy |
| 11 | Factorial Calculator | `02-logic-and-loops/11-factorial-calculator/` | Easy |
| 12 | Fibonacci Sequence | `02-logic-and-loops/12-fibonacci-sequence/` | Easy |
| 13 | Multiplication Table | `02-logic-and-loops/13-multiplication-table/` | Easy |
| 14 | Prime Number Checker | `02-logic-and-loops/14-prime-number-checker/` | Easy |
| 15 | Reverse a Number | `02-logic-and-loops/15-reverse-a-number/` | Easy |
| 16 | Sum of Digits | `02-logic-and-loops/16-sum-of-digits/` | Easy |
| 17 | Count Vowels & Consonants | `02-logic-and-loops/17-count-vowels-consonants/` | Easy |
| 18 | Palindrome Checker | `02-logic-and-loops/18-palindrome-checker/` | Easy |
| 19 | Armstrong Number Checker | `02-logic-and-loops/19-armstrong-number-checker/` | Easy |
| 20 | Greatest of Three Numbers | `02-logic-and-loops/20-greatest-of-three-numbers/` | Easy |
| 21 | List Operations | `03-data-structures/21-list-operations/` | Medium |
| 22 | Common Elements in Two Lists | `03-data-structures/22-common-elements-in-two-lists/` | Medium |
| 23 | Bubble Sort | `03-data-structures/23-bubble-sort/` | Medium |
| 24 | Binary Search on Sorted List | `03-data-structures/24-binary-search-on-sorted-list/` | Medium |
| 25 | Largest & Smallest in List | `03-data-structures/25-find-largest-and-smallest-in-list/` | Medium |
| 26 | Remove Duplicates from List | `03-data-structures/26-remove-duplicates-from-list/` | Medium |
| 27 | Merge Two Lists | `03-data-structures/27-merge-two-lists/` | Medium |
| 28 | Dictionary Contact Book | `03-data-structures/28-dictionary-contact-book/` | Medium |
| 29 | Word Frequency Counter | `03-data-structures/29-word-frequency-counter/` | Medium |
| 30 | Set Operations | `03-data-structures/30-set-operations/` | Medium |
| 31 | Write & Read Text File | `04-files-and-oop/31-write-and-read-text-file/` | Medium |
| 32 | Copy File Contents | `04-files-and-oop/32-copy-file-contents/` | Medium |
| 33 | Count Lines, Words & Characters | `04-files-and-oop/33-count-lines-words-characters/` | Medium |
| 34 | Append Daily Logs | `04-files-and-oop/34-append-daily-logs/` | Medium |
| 35 | Bank Account Class | `04-files-and-oop/35-bank-account-class/` | Medium |
| 36 | Student Record Class | `04-files-and-oop/36-student-record-class/` | Medium |
| 37 | Library System Class | `04-files-and-oop/37-library-system-class/` | Medium |
| 38 | Simple ATM Class | `04-files-and-oop/38-simple-atm-class/` | Medium |
| 39 | Persistent Todo List | `04-files-and-oop/39-todo-list-persistent/` | Medium |
| 40 | Expense Tracker | `04-files-and-oop/40-expense-tracker/` | Medium |
| 41 | Number Guessing Game | `05-mini-projects/41-number-guessing-game/` | Medium |
| 42 | Rock, Paper, Scissors Game | `05-mini-projects/42-rock-paper-scissors-game/` | Medium |
| 43 | Dice Roller Simulator | `05-mini-projects/43-dice-roller-simulator/` | Medium |
| 44 | Quiz Game | `05-mini-projects/44-quiz-game/` | Medium |
| 45 | BMI Calculator | `05-mini-projects/45-bmi-calculator/` | Medium |
| 46 | Password Generator | `05-mini-projects/46-password-generator/` | Medium |
| 47 | Binary to Decimal Converter | `05-mini-projects/47-binary-to-decimal-converter/` | Medium |
| 48 | Tip and Split Bill Calculator | `05-mini-projects/48-tip-and-split-bill-calculator/` | Medium |
| 49 | Countdown Timer | `05-mini-projects/49-countdown-timer/` | Medium |
| 50 | Personal Diary App | `05-mini-projects/50-personal-diary-app/` | Medium |

## Code rules followed

- Python 3, standard library only.
- Clear names, functions, docstrings, short helpful comments, PEP 8 style.
- Invalid input handled with friendly messages.
- Every program guarded with `if __name__ == "__main__":`.
- No two programs solve the same problem or are minor variations of each
  other.

## License

This is a learning repository. Feel free to copy, modify, and use the
programs however you like.
