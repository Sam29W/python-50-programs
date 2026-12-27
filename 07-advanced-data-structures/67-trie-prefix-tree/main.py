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