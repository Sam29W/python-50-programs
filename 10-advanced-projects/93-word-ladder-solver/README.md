# Word Ladder Solver

## 1. The problem

A word ladder transforms one word into another by changing one letter at a
time, where every intermediate word must be a valid dictionary word. The goal
is to find the *shortest* such sequence. This is a classic shortest-path
problem solvable with BFS (breadth-first search).

## 2. What the program does

This program:

- Defines `load_words(path)`: loads a set of lowercase words from a file.
- Defines `neighbors(word, word_set)`: yields all dictionary words that differ
  from `word` by exactly one letter.
- Defines `word_ladder(start, end, word_set)`: returns the shortest ladder
  using BFS, or `None` if impossible.
- `main()` uses a built-in demo dictionary and solves "cold" → "warm".
- All words are lowercased for case-insensitive matching.

## 3. The approach, step by step

1. `load_words(path)` — read lines, strip, lowercase, add to a set.
2. `neighbors(word, word_set)` — for each position, try replacing the letter
   with every other letter a-z; yield candidates found in `word_set`.
3. `word_ladder(start, end, word_set)`:
   - If start == end, return `[start]`.
   - If end not in word_set, return None.
   - BFS with a `deque` of paths; `visited` set prevents revisiting words.
   - Expand the current word's neighbors; if a neighbor is the end word,
     return the path; otherwise enqueue it.
   - If the queue empties, return None.
4. `main()` — define a small word set, solve cold→warm, print the ladder.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Word ladder solver.

Finds the shortest transformation sequence from a start word to an end word,
changing one letter at a time, where every intermediate word must be in a
given dictionary. Uses BFS (breadth-first search) for the shortest path.
"""

import os
from collections import deque


def load_words(path):
    """Load a set of lowercase words from a file (one per line)."""
    words = set()
    if not os.path.exists(path):
        return words
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            w = line.strip().lower()
            if w:
                words.add(w)
    return words


def neighbors(word, word_set):
    """Yield all words in word_set that differ from `word` by one letter."""
    word_list = list(word)
    for i in range(len(word)):
        original = word_list[i]
        for c in "abcdefghijklmnopqrstuvwxyz":
            if c == original:
                continue
            word_list[i] = c
            candidate = "".join(word_list)
            if candidate in word_set:
                yield candidate
        word_list[i] = original


def word_ladder(start, end, word_set):
    """Return the shortest word ladder from start to end, or None if impossible.

    Uses BFS so the first path found is the shortest. Each step changes
    exactly one letter and must be in word_set.
    """
    start = start.lower()
    end = end.lower()
    if start == end:
        return [start]
    if end not in word_set:
        return None

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]
        for nxt in neighbors(current, word_set):
            if nxt in visited:
                continue
            new_path = path + [nxt]
            if nxt == end:
                return new_path
            visited.add(nxt)
            queue.append(new_path)

    return None


def main():
    """Run the word ladder solver demo."""
    print("Word Ladder Solver")

    # Small built-in dictionary for the demo
    word_set = {
        "cold", "cord", "card", "ward", "warm",
        "form", "foam", "fool", "cool",
        "pool", "pole", "pale", "vale",
        "darn", "bare", "barn", "burn", "turn",
        "tuna", "tune", "none", "tone", "bone",
    }

    start, end = "cold", "warm"
    ladder = word_ladder(start, end, word_set)

    print(f"Start: {start}")
    print(f"End:   {end}")
    if ladder:
        print(f"Ladder ({len(ladder)} steps): {' -> '.join(ladder)}")
    else:
        print("No word ladder found.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import os` — for `os.path.exists` in `load_words`.
- `from collections import deque` — efficient popleft for BFS.
- `load_words(path)` — reads a word file into a `set` for O(1) lookups.
- `neighbors(word, word_set)` — mutates a list copy of the word, replacing
  one letter at a time with every other letter a-z, yielding candidates that
  exist in the dictionary.
- `word_ladder(start, end, word_set)` — BFS over paths; `visited` prevents
  cycles; returns the first complete path found (guaranteed shortest due to
  BFS layer-by-layer expansion).
- `main()` — built-in demo dictionary; solves cold→warm; prints the result.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/93-word-ladder-solver/main.py
```

Sample run:

```
Word Ladder Solver
Start: cold
End:   warm
Ladder (5 steps): cold -> cord -> card -> ward -> warm
```

Real output captured from the terminal:

- `cold → cord → card → ward → warm` (5 steps, one letter changes at each step)

## 7. Key concepts learned

- BFS guarantees the shortest path in an unweighted graph.
- `deque.popleft()` is O(1); using a plain list with `pop(0)` would be O(n).
- `visited` set prevents revisiting words and infinite loops.
- Generating neighbors by trying all 26 letters at each position.

## 8. Complexity

- Time: O(W × L × 26) where W is dictionary size and L is word length (each
  word expanded once; each expansion checks L×26 candidates).
- Space: O(W) for the word set and visited set.

## 9. Try it Yourself

Add `load_words` to read from a real dictionary file (e.g. `/usr/share/dict/words`).
Also add a `--start` and `--end` CLI argument. Test both.