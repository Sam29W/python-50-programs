# Trie (Prefix Tree)

## 1. The problem

A trie (prefix tree) is a tree-like data structure that stores strings in a
way that makes prefix-based lookups fast. Each node represents a character,
and paths from the root to end-of-word nodes spell out stored words. Common
operations are insert, search, starts_with (prefix search), and delete.

## 2. What the program does

This program:

- Defines a `TrieNode` class with a `children` dict and `is_end_of_word` flag.
- Defines a `Trie` class with a root node and size counter.
- Supports insert, search, starts_with, delete, size, is_empty, and list-all
  words operations.
- Insert is O(word length); search and starts_with are O(prefix length).
- Handles deleting words that are prefixes of other words, deleting words
  with children, deleting non-existent words, and duplicate inserts.
- Empty input is rejected with a friendly message.

## 3. The approach, step by step

1. Define `TrieNode` with `children = {}` (char -> node) and
   `is_end_of_word = False`.
2. Define `Trie` with `root = TrieNode()` and `_size = 0`.
3. `insert(word)`: walk from root, creating child nodes for each character as
   needed; mark the final node as end-of-word and increment size; reject
   duplicates. O(word length).
4. `search(word)`: traverse following each character; return True only if the
   final node exists and `is_end_of_word` is True. O(word length).
5. `starts_with(prefix)`: traverse following each character; return True if
   the final node exists (regardless of end-of-word flag). O(prefix length).
6. `delete(word)`: first verify the word exists via `search`. Then use
   recursive `_delete` to unmark the end-of-word flag and prune nodes that
   are no longer needed (no children and not end of any word). O(word
   length).
7. `_delete(node, word, depth)`: at depth == len(word), unmark end-of-word
   and decrement size; return whether this node is prunable. On unwinding,
   prune child references that are no longer needed.
8. `words()`: collect all words by depth-first traversal from root, sorted.
9. `size()` / `is_empty()`: O(1).
10. In `main()`, present a menu loop with validation and EOF handling.
11. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Trie (prefix tree).

Implements a trie data structure with insert, search, starts_with (prefix
search), delete, and size operations. Each node stores children in a dict
mapping characters to child nodes.
"""


class TrieNode:
    """A node in the trie."""

    def __init__(self):
        self.children = {}   # char -> TrieNode
        self.is_end_of_word = False


class Trie:
    """Trie (prefix tree) for efficient string storage and lookup."""

    def __init__(self):
        self.root = TrieNode()
        self._size = 0

    def insert(self, word):
        """Insert `word` into the trie. Returns True if newly inserted."""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        if not node.is_end_of_word:
            node.is_end_of_word = True
            self._size += 1
            return True
        return False  # Already present

    def search(self, word):
        """Return True if `word` is in the trie, False otherwise."""
        node = self._traverse(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix):
        """Return True if any word in the trie starts with `prefix`."""
        return self._traverse(prefix) is not None

    def delete(self, word):
        """Delete `word` from the trie. Returns True if deleted."""
        if not self.search(word):
            return False
        self._delete(self.root, word, 0)
        return True

    def _delete(self, node, word, depth):
        """Recursively delete `word` starting at `node` and `depth`.

        Returns True if this node is safe to prune (no children left and not
        marking the end of any remaining word).
        """
        if depth == len(word):
            node.is_end_of_word = False
            self._size -= 1
            return len(node.children) == 0

        char = word[depth]
        child = node.children[char]
        if self._delete(child, word, depth + 1):
            # Child was pruned; remove the reference to it.
            del node.children[char]
            # This node is prunable if it has no children and isn't the end
            # of any remaining word.
            return len(node.children) == 0 and not node.is_end_of_word
        return False

    def size(self):
        """Return the number of words in the trie."""
        return self._size

    def is_empty(self):
        """Return True if the trie is empty."""
        return self._size == 0

    def words(self):
        """Return a list of all words in the trie (sorted)."""
        result = []
        self._collect(self.root, "", result)
        return sorted(result)

    def _collect(self, node, prefix, result):
        if node.is_end_of_word:
            result.append(prefix)
        for char in sorted(node.children):
            self._collect(node.children[char], prefix + char, result)

    def _traverse(self, prefix):
        """Return the node at the end of `prefix`, or None if not found."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def __repr__(self):
        return "Trie(" + str(self.words()) + ")"


def main():
    """Run the trie demo."""
    print("Trie (Prefix Tree)")
    trie = Trie()

    while True:
        print("\n1. Insert\n2. Search\n3. Starts With\n4. Delete\n5. Size\n"
              "6. Is Empty\n7. List All Words\n8. Exit")
        try:
            choice = input("Choose an option (1-8): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            try:
                word = input("Enter word to insert: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if word == "":
                print("Word cannot be empty.")
                continue
            if trie.insert(word):
                print(f"Inserted '{word}'. Trie: {trie}")
            else:
                print(f"Word '{word}' already exists in trie.")
        elif choice == "2":
            try:
                word = input("Enter word to search: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if word == "":
                print("Word cannot be empty.")
                continue
            if trie.search(word):
                print(f"Word '{word}' found in trie.")
            else:
                print(f"Word '{word}' not found in trie.")
        elif choice == "3":
            try:
                prefix = input("Enter prefix to check: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if prefix == "":
                print("Prefix cannot be empty.")
                continue
            if trie.starts_with(prefix):
                print(f"Prefix '{prefix}' found in trie.")
            else:
                print(f"Prefix '{prefix}' not found in trie.")
        elif choice == "4":
            try:
                word = input("Enter word to delete: ").strip()
            except EOFError:
                print("Input ended. Goodbye!")
                return
            if word == "":
                print("Word cannot be empty.")
                continue
            if trie.delete(word):
                print(f"Deleted '{word}'. Trie: {trie}")
            else:
                print(f"Word '{word}' not found in trie.")
        elif choice == "5":
            print(f"Trie size: {trie.size()}")
        elif choice == "6":
            print(f"Trie is empty: {trie.is_empty()}")
        elif choice == "7":
            print(f"Words: {trie.words()}")
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-8.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `TrieNode.__init__` — creates a node with `children = {}` and
  `is_end_of_word = False`.
- `Trie.__init__` — initializes `root = TrieNode()` and `_size = 0`.
- `insert(word)` — walks from root creating child nodes for each character as
  needed; marks the final node as end-of-word and increments size; returns
  False for duplicates. O(word length).
- `search(word)` — calls `_traverse(word)`; returns True only if the final
  node exists AND `is_end_of_word` is True. O(word length).
- `starts_with(prefix)` — calls `_traverse(prefix)`; returns True if any
  node at the prefix end exists. O(prefix length).
- `delete(word)` — verifies existence via `search`, then calls `_delete` to
  unmark the end-of-word flag and prune unneeded nodes. Returns True if
  deleted.
- `_delete(node, word, depth)` — at depth == len(word), unmarks end-of-word
  and decrements size; returns whether this node is prunable (no children,
  not end of word). On unwinding, deletes child references that became
  prunable.
- `size()` / `is_empty()` — O(1) using `_size`.
- `words()` — depth-first `_collect` from root building all complete words,
  returns sorted list.
- `_traverse(prefix)` — walks from root following each character; returns
  the final node or None if any character is missing.
- `__repr__()` — prints `"Trie(" + sorted words + ")"`.
- `main()` — menu loop: insert/search/starts-with/delete/size/empty/list/all/
  exit with validation and EOF handling.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 07-advanced-data-structures/67-trie-prefix-tree/main.py
```

Sample run (user input shown in **bold**):

```
Trie (Prefix Tree)

1. Insert
2. Search
3. Starts With
4. Delete
5. Size
6. Is Empty
7. List All Words
8. Exit
Choose an option (1-8): 1
Enter word to insert: apple
Inserted 'apple'. Trie: Trie(['apple'])

1. Insert
2. Search
3. Starts With
4. Delete
5. Size
6. Is Empty
7. List All Words
8. Exit
Choose an option (1-8): 1
Enter word to insert: app
Inserted 'app'. Trie: Trie(['app', 'apple'])

1. Insert
2. Search
3. Starts With
4. Delete
5. Size
6. Is Empty
7. List All Words
8. Exit
Choose an option (1-8): 1
Enter word to insert: apply
Inserted 'apply'. Trie: Trie(['app', 'apple', 'apply'])

1. Insert
2. Search
3. Starts With
4. Delete
5. Size
6. Is Empty
7. List All Words
8. Exit
Choose an option (1-8): 2
Enter word to search: app
Word 'app' found in trie.

1. Insert
2. Search
3. Starts With
4. Delete
5. Size
6. Is Empty
7. List All Words
8. Exit
Choose an option (1-8): 3
Enter prefix to check: app
Prefix 'app' found in trie.

1. Insert
2. Search
3. Starts With
4. Delete
5. Size
6. Is Empty
7. List All Words
8. Exit
Choose an option (1-8): 4
Enter word to delete: app
Deleted 'app'. Trie: Trie(['apple', 'apply'])

1. Insert
2. Search
3. Starts With
4. Delete
5. Size
6. Is Empty
7. List All Words
8. Exit
Choose an option (1-8): 8
Goodbye!
```

Real output captured from the terminal:

- Insert apple, app, apply → `Trie(['app', 'apple', 'apply'])`
- Search app → `Word 'app' found in trie.` / Search apricot → `Word 'apricot' not found in trie.`
- Starts-with app → `Prefix 'app' found in trie.` / Starts-with xyz → `Prefix 'xyz' not found in trie.`
- Delete app (a prefix of apple) → `Deleted 'app'. Trie: Trie(['apple', 'apply'])` — apple and apply remain
- Delete non-existent → `Word 'xyz' not found in trie.`
- Insert duplicate → `Word 'apple' already exists in trie.`
- Empty word → `Word cannot be empty.`

## 7. Key concepts learned

- Prefix tree: each character is a node; paths from root spell words.
- Children dict: `children[char]` gives O(1) child lookup.
- `is_end_of_word` flag: distinguishes a complete word from a prefix (e.g.
  "app" is both a word and a prefix of "apple").
- Pruning: after deleting, nodes with no children and not end-of-word are
  removed to keep the trie compact.
- Prefix search: `starts_with` traverses only to the prefix end, not the full
  word.

## 8. Complexity

- Time: insert O(L), search O(L), starts_with O(L), delete O(L), where L is
  the word/prefix length.
- Space: O(total characters across all words) in the worst case.

## 9. Try it Yourself

Add an `autocomplete(prefix)` method that returns all words starting with a
given prefix. Also add a `longest_common_prefix()` method that finds the
longest prefix shared by all words. Test both.