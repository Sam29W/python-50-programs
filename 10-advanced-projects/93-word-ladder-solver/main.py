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
    word_set = {
        "cold", "cord", "card", "ward", "warm",
        "form", "foam", "foam", "fool", "cool",
        "pool", "pole", "pale", "vale", "vale",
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