# Program 61: Trie (Prefix Tree) with Autocomplete

## Problem
Implement a trie data structure for efficient prefix-based string operations including autocomplete, wildcard search, and fuzzy matching.

## Approach
**Trie Node Structure:**
- Children: dict mapping character → TrieNode
- is_end_of_word: marks complete words
- frequency: for ranking autocomplete suggestions
- prefix_count: number of words sharing this prefix

**Operations:**
- Insert: O(L) where L = word length
- Search: O(L)
- Autocomplete: DFS from prefix node + heap for top-k
- Wildcard: DFS with '?' matching any character
- Fuzzy: Levenshtein automaton on trie (dynamic programming)

## Complexity
- **Time**: O(L) for insert/search, O(L + k log k) for autocomplete
- **Space**: O(ALPHABET × N × L) worst case, compressed tries reduce this

## Applications
- Autocomplete/search suggestions
- Spell checking
- IP routing (longest prefix match)
- Dictionary/word games

## How to Run
```bash
python 07-advanced-data-structures/61-trie-autocomplete/main.py
```

## Sample Output
```
=== TRIE (PREFIX TREE) WITH AUTOCOMPLETE ===

--- Example 1: Basic Trie Operations ---
Words inserted: ['apple', 'app', 'application', 'apply', 'banana', 'band', 'bandana', 'cat', 'car']
Trie size: 9
Search 'app': True
Search 'appl': False

--- Example 2: Autocomplete with Frequencies ---
  'py' -> [('python', 100), ('pythonic', 30), ('pythonista', 10)]
  'ja' -> [('java', 80), ('javascript', 60), ('javac', 5)]
```

## Try It Yourself
1. Implement compressed trie (Patricia trie) for space efficiency
2. Add ternary search tree (TST) variant
3. Implement Aho-Corasick for multi-pattern matching
4. Add persistence (save/load trie to disk)