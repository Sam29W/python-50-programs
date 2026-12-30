"""
Trie (Prefix Tree) with Autocomplete

A trie is a tree-like data structure for storing strings with efficient
prefix-based operations: insert, search, prefix search, autocomplete.
"""

from typing import List, Dict, Optional, Set
from dataclasses import dataclass, field
from collections import defaultdict
import heapq


@dataclass
class TrieNode:
    """Node in a trie."""
    children: Dict[str, 'TrieNode'] = field(default_factory=dict)
    is_end_of_word: bool = False
    word_count: int = 0      # Number of words ending here
    prefix_count: int = 0    # Number of words with this prefix
    frequency: int = 0       # Frequency for autocomplete ranking


class Trie:
    """Trie (Prefix Tree) implementation."""

    def __init__(self):
        self.root = TrieNode()
        self.size = 0  # Number of distinct words

    def insert(self, word: str, frequency: int = 1) -> None:
        """Insert word into trie with optional frequency."""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.prefix_count += 1

        if not node.is_end_of_word:
            self.size += 1
        node.is_end_of_word = True
        node.word_count += 1
        node.frequency += frequency

    def search(self, word: str) -> bool:
        """Check if word exists in trie."""
        node = self._find_node(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        """Check if any word starts with prefix."""
        return self._find_node(prefix) is not None

    def _find_node(self, prefix: str) -> Optional[TrieNode]:
        """Find node corresponding to prefix."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def count_prefix(self, prefix: str) -> int:
        """Count words with given prefix."""
        node = self._find_node(prefix)
        return node.prefix_count if node else 0

    def get_all_words(self) -> List[str]:
        """Get all words in trie."""
        words = []

        def dfs(node: TrieNode, prefix: str) -> None:
            if node.is_end_of_word:
                words.append(prefix)
            for char, child in sorted(node.children.items()):
                dfs(child, prefix + char)

        dfs(self.root, "")
        return words

    def autocomplete(self, prefix: str, limit: int = 10) -> List[Tuple[str, int]]:
        """
        Get autocomplete suggestions for prefix, ranked by frequency.

        Returns list of (word, frequency) tuples.
        """
        node = self._find_node(prefix)
        if not node:
            return []

        # Use max-heap for top-k by frequency
        heap = []

        def dfs(n: TrieNode, current: str) -> None:
            if n.is_end_of_word:
                heapq.heappush(heap, (-n.frequency, current))
                if len(heap) > limit:
                    heapq.heappop(heap)
            for char, child in n.children.items():
                dfs(child, current + char)

        dfs(node, prefix)

        # Sort by frequency descending
        result = [(-freq, word) for freq, word in heap]
        result.sort(reverse=True)
        return [(word, freq) for freq, word in result]

    def delete(self, word: str) -> bool:
        """Delete word from trie. Returns True if deleted."""
        def _delete(node: TrieNode, word: str, index: int) -> bool:
            if index == len(word):
                if not node.is_end_of_word:
                    return False
                node.is_end_of_word = False
                node.word_count = 0
                node.frequency = 0
                return len(node.children) == 0

            char = word[index]
            if char not in node.children:
                return False

            should_delete_child = _delete(node.children[char], word, index + 1)

            if should_delete_child:
                del node.children[char]
                node.prefix_count -= 1
                return len(node.children) == 0 and not node.is_end_of_word
            else:
                node.prefix_count -= 1
                return False

        if self.search(word):
            _delete(self.root, word, 0)
            self.size -= 1
            return True
        return False

    def longest_common_prefix(self) -> str:
        """Find longest common prefix of all words in trie."""
        node = self.root
        prefix = ""

        while len(node.children) == 1 and not node.is_end_of_word:
            char, child = next(iter(node.children.items()))
            prefix += char
            node = child

        return prefix

    def wildcard_search(self, pattern: str) -> List[str]:
        """Search with wildcard '?' matching any single character."""
        results = []

        def dfs(node: TrieNode, prefix: str, pattern_idx: int) -> None:
            if pattern_idx == len(pattern):
                if node.is_end_of_word:
                    results.append(prefix)
                return

            char = pattern[pattern_idx]
            if char == '?':
                for c, child in node.children.items():
                    dfs(child, prefix + c, pattern_idx + 1)
            elif char in node.children:
                dfs(node.children[char], prefix + char, pattern_idx + 1)

        dfs(self.root, "", 0)
        return results

    def fuzzy_search(self, word: str, max_distance: int) -> List[Tuple[str, int]]:
        """
        Find words within edit distance (Levenshtein).
        Returns list of (word, distance).
        """
        results = []

        def dfs(node: TrieNode, prefix: str, row: List[int]) -> None:
            # row[j] = edit distance between prefix and word[:j]
            if node.is_end_of_word and row[-1] <= max_distance:
                results.append((prefix, row[-1]))

            for char, child in node.children.items():
                # Compute next row
                next_row = [row[0] + 1]  # Insertion
                for j in range(1, len(word) + 1):
                    insert_cost = next_row[j - 1] + 1
                    delete_cost = row[j] + 1
                    substitute_cost = row[j - 1] + (0 if char == word[j - 1] else 1)
                    next_row.append(min(insert_cost, delete_cost, substitute_cost))

                # Prune if all values > max_distance
                if min(next_row) <= max_distance:
                    dfs(child, prefix + char, next_row)

        # Initial row: distance from empty string to word[:j]
        initial_row = list(range(len(word) + 1))
        dfs(self.root, "", initial_row)

        results.sort(key=lambda x: x[1])
        return results

    def print_trie(self, limit: int = 50) -> None:
        """Print trie structure."""
        def dfs(node: TrieNode, prefix: str, depth: int) -> None:
            if depth > limit:
                return
            marker = "*" if node.is_end_of_word else ""
            freq = f" (freq: {node.frequency})" if node.is_end_of_word else ""
            print(f"{'  ' * depth}{prefix}{marker}{freq}")
            for char, child in sorted(node.children.items()):
                dfs(child, prefix + char, depth + 1)

        dfs(self.root, "ROOT", 0)


class CompressedTrie:
    """Compressed Trie (Patricia Trie) - merges single-child chains."""

    @dataclass
    class Node:
        label: str = ""
        children: Dict[str, 'CompressedTrie.Node'] = field(default_factory=dict)
        is_end: bool = False

    def __init__(self):
        self.root = self.Node()

    def insert(self, word: str) -> None:
        node = self.root
        i = 0
        while i < len(word):
            matched = False
            for edge_label, child in list(node.children.items()):
                # Find common prefix
                common = 0
                while (common < len(edge_label) and
                       i + common < len(word) and
                       edge_label[common] == word[i + common]):
                    common += 1

                if common == 0:
                    continue

                if common == len(edge_label):
                    # Edge fully matched, continue down
                    node = child
                    i += common
                    matched = True
                    break
                else:
                    # Split edge
                    new_node = self.Node()
                    # Remaining part of old edge
                    remaining = edge_label[common:]
                    new_node.children[remaining] = child
                    new_node.is_end = False

                    # New edge for new word
                    new_word_remaining = word[i + common:]
                    if new_word_remaining:
                        leaf = self.Node()
                        leaf.is_end = True
                        new_node.children[new_word_remaining] = leaf
                    else:
                        new_node.is_end = True

                    # Replace old edge
                    del node.children[edge_label]
                    node.children[edge_label[:common]] = new_node
                    return

            if not matched:
                # Add new edge
                leaf = self.Node()
                leaf.is_end = True
                node.children[word[i:]] = leaf
                return

        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.root
        i = 0
        while i < len(word):
            matched = False
            for edge_label, child in node.children.items():
                if word[i:i+len(edge_label)] == edge_label:
                    node = child
                    i += len(edge_label)
                    matched = True
                    break
            if not matched:
                return False
        return node.is_end

    def print_compressed(self) -> None:
        def dfs(node: CompressedTrie.Node, prefix: str, depth: int) -> None:
            marker = "*" if node.is_end else ""
            print(f"{'  ' * depth}{prefix}{marker}")
            for label, child in sorted(node.children.items()):
                dfs(child, prefix + label, depth + 1)
        dfs(self.root, "ROOT", 0)


def main() -> None:
    print("=" * 60)
    print("TRIE (PREFIX TREE) WITH AUTOCOMPLETE")
    print("=" * 60)

    # Example 1: Basic operations
    print("\n--- Example 1: Basic Trie Operations ---")
    trie = Trie()

    words = ["apple", "app", "application", "apply", "banana", "band", "bandana", "cat", "car"]
    for word in words:
        trie.insert(word)

    print(f"Words inserted: {words}")
    print(f"Trie size: {trie.size}")
    print(f"Search 'app': {trie.search('app')}")
    print(f"Search 'apple': {trie.search('apple')}")
    print(f"Search 'appl': {trie.search('appl')}")
    print(f"Starts with 'app': {trie.starts_with('app')}")
    print(f"Starts with 'bat': {trie.starts_with('bat')}")
    print(f"Count prefix 'app': {trie.count_prefix('app')}")
    print(f"Count prefix 'ban': {trie.count_prefix('ban')}")

    print("\nAll words:")
    for word in trie.get_all_words():
        print(f"  {word}")

    print("\nTrie structure:")
    trie.print_trie()

    # Example 2: Autocomplete with frequencies
    print("\n--- Example 2: Autocomplete with Frequencies ---")
    trie2 = Trie()

    # Insert with frequencies (simulating usage counts)
    freq_data = [
        ("python", 100), ("pythonic", 30), ("pythonista", 10),
        ("java", 80), ("javascript", 60), ("javac", 5),
        ("c++", 70), ("c#", 40), ("clojure", 15),
        ("go", 50), ("golang", 20), ("godot", 10),
        ("rust", 45), ("ruby", 35), ("racket", 5),
    ]

    for word, freq in freq_data:
        trie2.insert(word, freq)

    prefixes = ["py", "ja", "c", "go", "ru", "j"]
    for prefix in prefixes:
        suggestions = trie2.autocomplete(prefix, limit=5)
        print(f"  '{prefix}' -> {suggestions}")

    # Example 3: Wildcard search
    print("\n--- Example 3: Wildcard Search ---")
    trie3 = Trie()
    for word in ["cat", "car", "card", "care", "cart", "cats", "bat", "bar", "baz"]:
        trie3.insert(word)

    patterns = ["ca?", "c?t", "?at", "c??", "???"]
    for pattern in patterns:
        results = trie3.wildcard_search(pattern)
        print(f"  Pattern '{pattern}': {results}")

    # Example 4: Fuzzy search (edit distance)
    print("\n--- Example 4: Fuzzy Search ---")
    trie4 = Trie()
    dictionary = ["hello", "world", "help", "held", "hero", "hell", "helicopter", "heroic"]
    for word in dictionary:
        trie4.insert(word)

    queries = ["helo", "herlo", "help", "wold"]
    for query in queries:
        results = trie4.fuzzy_search(query, max_distance=2)
        print(f"  '{query}' -> {results}")

    # Example 5: Longest common prefix
    print("\n--- Example 5: Longest Common Prefix ---")
    trie5 = Trie()
    prefixes_list = ["flower", "flow", "flight", "flourish", "flute"]
    for word in prefixes_list:
        trie5.insert(word)
    print(f"Words: {prefixes_list}")
    print(f"LCP: '{trie5.longest_common_prefix()}'")

    trie5b = Trie()
    for word in ["dog", "racecar", "car"]:
        trie5b.insert(word)
    print(f"Words: ['dog', 'racecar', 'car']")
    print(f"LCP: '{trie5b.longest_common_prefix()}'")

    # Example 6: Delete operation
    print("\n--- Example 6: Delete Operation ---")
    trie6 = Trie()
    for word in ["apple", "app", "application"]:
        trie6.insert(word)
    print(f"Before delete: {trie6.get_all_words()}")
    trie6.delete("app")
    print(f"After delete 'app': {trie6.get_all_words()}")
    trie6.delete("apple")
    print(f"After delete 'apple': {trie6.get_all_words()}")

    # Example 7: Compressed Trie
    print("\n--- Example 7: Compressed Trie (Patricia) ---")
    ctrie = CompressedTrie()
    for word in ["apple", "app", "application", "apply", "banana", "band"]:
        ctrie.insert(word)

    print("Compressed Trie structure:")
    ctrie.print_compressed()

    print("\nSearch tests:")
    for word in ["app", "apple", "application", "appl", "banana", "bandana"]:
        print(f"  '{word}': {ctrie.search(word)}")

    # Example 8: Interactive
    print("\n--- Interactive Mode ---")
    print("Build your own trie (or press Enter to skip):")
    try:
        trie = Trie()

        print("Enter words to insert (empty line to finish):")
        while True:
            word = input("Word: ").strip()
            if not word:
                break
            freq = input(f"Frequency for '{word}' (default 1): ").strip()
            freq = int(freq) if freq else 1
            trie.insert(word, freq)

        if trie.size > 0:
            print(f"\nTrie built with {trie.size} words")

            while True:
                print("\nOperations:")
                print("  1. Search word")
                print("  2. Prefix search")
                print("  3. Autocomplete")
                print("  4. Wildcard search")
                print("  4. Fuzzy search")
                print("  5. Show all words")
                print("  6. Exit")
                choice = input("Choice (1-6): ").strip()

                if choice == "1":
                    w = input("Word: ").strip()
                    print(f"Found: {trie.search(w)}")
                elif choice == "2":
                    p = input("Prefix: ").strip()
                    print(f"Has prefix: {trie.starts_with(p)}")
                    print(f"Count: {trie.count_prefix(p)}")
                elif choice == "3":
                    p = input("Prefix: ").strip()
                    lim = int(input("Limit (default 10): ").strip() or "10")
                    results = trie.autocomplete(p, lim)
                    print(f"Suggestions: {results}")
                elif choice == "4":
                    p = input("Pattern (use ? for wildcard): ").strip()
                    results = trie.wildcard_search(p)
                    print(f"Matches: {results}")
                elif choice == "5":
                    w = input("Word: ").strip()
                    dist = int(input("Max distance (default 2): ").strip() or "2")
                    results = trie.fuzzy_search(w, dist)
                    print(f"Matches: {results}")
                elif choice == "6":
                    for word in trie.get_all_words():
                        print(f"  {word}")
                elif choice == "7":
                    break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()