# python-100-programs

100 unique Python programs, from easy to advanced — a beginner-friendly
collection for learning and practicing Python 3 using only the standard
library.

Each program lives in its own folder with `main.py` and a teaching-focused
`README.md` that explains the problem, the approach step by step, the full
code, a line-by-line explanation, how to run it with real sample output, key
concepts learned, and a "try it yourself" exercise.

## Repository structure

```
python-100-programs/
  README.md
  PROGRESS.md
  .gitignore
  01-basics/            (programs 01-10)   — Easy
  02-logic-and-loops/   (programs 11-20)   — Easy / Medium
  03-data-structures/   (programs 21-30)   — Medium
  04-files-and-oop/     (programs 31-40)   — Medium
  05-mini-projects/     (programs 41-50)   — Medium
  06-algorithms/        (programs 51-60)   — Intermediate / Hard
  07-advanced-data-structures/  (programs 61-70)   — Hard
  08-advanced-python/   (programs 71-80)   — Hard
  09-databases-and-networking/  (programs 81-90)   — Intermediate / Hard
  10-advanced-projects/ (programs 91-100)  — Hard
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
python 10-advanced-projects/100-personal-finance-dashboard/main.py
```

Programs that read input work interactively. You can also pipe input in:

```
echo "100" | python 01-basics/08-kilometer-to-miles/main.py
```

All programs use Python 3 and the standard library only — no `pip install`
needed. Every program validates invalid input and uses
`if __name__ == "__main__":`.

## Table of all 100 programs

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
| 51 | Merge Sort | `06-algorithms/51-merge-sort/` | Intermediate |
| 52 | Quick Sort | `06-algorithms/52-quick-sort/` | Intermediate |
| 53 | Insertion Sort | `06-algorithms/53-insertion-sort/` | Intermediate |
| 54 | Selection Sort | `06-algorithms/54-selection-sort/` | Intermediate |
| 55 | Kadane's Algorithm | `06-algorithms/55-kadanes-algorithm/` | Intermediate |
| 56 | Longest Common Subsequence | `06-algorithms/56-longest-common-subsequence/` | Intermediate |
| 57 | Coin Change | `06-algorithms/57-coin-change/` | Intermediate |
| 58 | Depth-First Search | `06-algorithms/58-depth-first-search/` | Intermediate |
| 59 | Breadth-First Search | `06-algorithms/59-breadth-first-search/` | Intermediate |
| 60 | Dijkstra's Shortest Path | `06-algorithms/60-dijkstras-shortest-path/` | Intermediate |
| 61 | Linked-List Stack | `07-advanced-data-structures/61-linked-list-stack/` | Hard |
| 62 | Circular Queue | `07-advanced-data-structures/62-circular-queue/` | Hard |
| 63 | Singly Linked List | `07-advanced-data-structures/63-singly-linked-list/` | Hard |
| 64 | Doubly Linked List | `07-advanced-data-structures/64-doubly-linked-list/` | Hard |
| 65 | Binary Search Tree | `07-advanced-data-structures/65-binary-search-tree/` | Hard |
| 66 | Min-Heap Priority Queue | `07-advanced-data-structures/66-min-heap-priority-queue/` | Hard |
| 67 | Trie (Prefix Tree) | `07-advanced-data-structures/67-trie-prefix-tree/` | Hard |
| 68 | Hash Table (Chaining) | `07-advanced-data-structures/68-hash-table-chaining/` | Hard |
| 69 | Graph (Adjacency List) | `07-advanced-data-structures/69-graph-adjacency-list/` | Hard |
| 70 | Disjoint-Set Union | `07-advanced-data-structures/70-disjoint-set-union/` | Hard |
| 71 | Timing Decorator | `08-advanced-python/71-timing-decorator/` | Hard |
| 72 | Retry Decorator | `08-advanced-python/72-retry-decorator/` | Hard |
| 73 | Fibonacci Generator | `08-advanced-python/73-fibonacci-generator/` | Hard |
| 74 | Prime Generator | `08-advanced-python/74-prime-generator/` | Hard |
| 75 | File Timer Context Manager | `08-advanced-python/75-file-timer-context-manager/` | Hard |
| 76 | Temp Directory Context Manager | `08-advanced-python/76-temp-directory-context-manager/` | Hard |
| 77 | Asyncio Concurrent Tasks | `08-advanced-python/77-asyncio-concurrent-tasks/` | Hard |
| 78 | Asyncio Task Pool | `08-advanced-python/78-asyncio-task-pool/` | Hard |
| 79 | Threading Producer-Consumer | `08-advanced-python/79-threading-producer-consumer/` | Hard |
| 80 | Threading Parallel Map | `08-advanced-python/80-threading-parallel-map/` | Hard |
| 81 | SQLite Contacts Database | `09-databases-and-networking/81-sqlite-contacts-db/` | Intermediate |
| 82 | SQLite Products CRUD | `09-databases-and-networking/82-sqlite-products-crud/` | Intermediate |
| 83 | TCP Echo Server/Client | `09-databases-and-networking/83-tcp-echo-server-client/` | Intermediate |
| 84 | UDP Local Chat | `09-databases-and-networking/84-udp-local-chat/` | Intermediate |
| 85 | HTTP Server from Scratch | `09-databases-and-networking/85-http-server-from-scratch/` | Intermediate |
| 86 | urllib HTTP Client | `09-databases-and-networking/86-urllib-http-client/` | Intermediate |
| 87 | SQLite Student Database | `09-databases-and-networking/87-sqlite-student-db/` | Intermediate |
| 88 | Socket File Transfer | `09-databases-and-networking/88-socket-file-transfer/` | Intermediate |
| 89 | SQLite Expense Database | `09-databases-and-networking/89-sqlite-expense-db/` | Intermediate |
| 90 | Localhost Port Scanner | `09-databases-and-networking/90-localhost-port-scanner/` | Intermediate |
| 91 | Text Adventure Game | `10-advanced-projects/91-text-adventure-game/` | Hard |
| 92 | Text Expense Analyzer | `10-advanced-projects/92-text-expense-analyzer/` | Hard |
| 93 | Word Ladder Solver | `10-advanced-projects/93-word-ladder-solver/` | Hard |
| 94 | Simple Grep Tool | `10-advanced-projects/94-simple-grep-tool/` | Hard |
| 95 | Markdown to HTML Converter | `10-advanced-projects/95-markdown-to-html-converter/` | Hard |
| 96 | URL Shortener | `10-advanced-projects/96-url-shortener/` | Hard |
| 97 | Todo CLI (SQLite) | `10-advanced-projects/97-todo-cli-sqlite/` | Hard |
| 98 | Log File Analyzer | `10-advanced-projects/98-log-file-analyzer/` | Hard |
| 99 | Password Strength Checker | `10-advanced-projects/99-password-strength-checker/` | Hard |
| 100 | Personal Finance Dashboard | `10-advanced-projects/100-personal-finance-dashboard/` | Hard |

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
