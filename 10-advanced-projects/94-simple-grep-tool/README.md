# Simple Grep Tool

## 1. The problem

`grep` searches text files for lines matching a pattern. This program is a
minimal grep: it reads a file, finds lines containing a substring pattern
(case-sensitive or insensitive), prints them with line numbers, and can also
report just the count of matching lines.

## 2. What the program does

This program:

- Defines `grep(filename, pattern, case_sensitive=True, count_only=False)`:
  returns a list of `(line_number, line)` tuples for matching lines, or
  `[(None, count)]` if `count_only`.
- Handles missing files gracefully (prints to stderr, returns `[]`).
- `main()` creates a sample file, runs case-sensitive and case-insensitive
  searches plus a count, prints results, then cleans up.
- All file I/O uses `utf-8` encoding.

## 3. The approach, step by step

1. `grep(...)` — lowercases the pattern if not case-sensitive; opens the file;
   for each line, checks `pattern in haystack`; collects matches or counts.
2. `main()` — writes a sample file with mixed-case lines; searches for "apple"
   case-sensitive, case-insensitive, and count-only; prints each; removes the
   sample file.
3. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Simple grep tool.

Searches a text file for a pattern (plain substring match) and prints
matching lines with line numbers, similar to a minimal `grep`. Supports
case-insensitive search and counting matches.
"""

import os
import sys


def grep(filename, pattern, case_sensitive=True, count_only=False):
    """Return (line_number, line) tuples for each line containing `pattern`.

    Args:
        filename: path to the text file.
        pattern: substring to search for.
        case_sensitive: whether the match is case-sensitive.
        count_only: if True, return [(None, count)] instead of individual lines.

    Returns a list of (line_number, line) tuples, or [(None, count)] if
    count_only.
    """
    results = []
    count = 0
    if not case_sensitive:
        pattern = pattern.lower()
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for lineno, line in enumerate(f, 1):
                haystack = line if case_sensitive else line.lower()
                if pattern in haystack:
                    count += 1
                    if count_only:
                        continue
                    results.append((lineno, line.rstrip("\n")))
    except FileNotFoundError:
        print(f"Error: file not found: {filename}", file=sys.stderr)
        return []
    if count_only:
        return [(None, count)]
    return results


def main():
    """Run the simple grep tool demo."""
    print("Simple Grep Tool")

    input_path = "sample.txt"
    # Create a sample file for the demo
    sample = """apple pie
banana split
Apple tart
cherry pie
pineapple
grape juice
"""
    with open(input_path, "w", encoding="utf-8") as f:
        f.write(sample)

    pattern = "apple"
    print(f"\nSearching for '{pattern}' in '{input_path}' (case-sensitive):")
    matches = grep(input_path, pattern, case_sensitive=True)
    for lineno, line in matches:
        print(f"  {lineno}: {line}")

    print(f"\nSearching for '{pattern}' (case-insensitive):")
    matches = grep(input_path, pattern, case_sensitive=False)
    for lineno, line in matches:
        print(f"  {lineno}: {line}")

    print(f"\nCount of lines containing '{pattern}' (case-insensitive):")
    count = grep(input_path, pattern, case_sensitive=False, count_only=True)
    print(f"  {count[0][1]} line(s)")

    # Cleanup
    if os.path.exists(input_path):
        try:
            os.remove(input_path)
        except OSError:
            pass


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import os` — for `os.path.exists` and `os.remove`.
- `import sys` — for `sys.stderr` in the missing-file error message.
- `grep(...)` — tracks `count` separately (incremented for every match) so
  `count_only` returns the correct count even though matching lines aren't
  stored.
- `haystack = line if case_sensitive else line.lower()` — case-insensitive
  matching by lowering both pattern and line.
- `enumerate(f, 1)` — line numbers starting at 1.
- `line.rstrip("\n")` — strips the trailing newline for clean display.
- `main()` — end-to-end demo with sample file creation, three search modes,
  and cleanup.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/94-simple-grep-tool/main.py
```

Sample run:

```
Simple Grep Tool

Searching for 'apple' in 'sample.txt' (case-sensitive):
  1: apple pie
  5: pineapple

Searching for 'apple' (case-insensitive):
  1: apple pie
  3: Apple tart
  5: pineapple

Count of lines containing 'apple' (case-insensitive):
  3 line(s)
```

Real output captured from the terminal:

- Case-sensitive finds "apple" in lines 1 and 5 ("pineapple" contains "apple")
- Case-insensitive also finds "Apple tart" on line 3
- Count mode reports `3 line(s)`

## 7. Key concepts learned

- Substring matching with `in` (simple, no regex needed for this subset).
- Case handling by lowering both sides of the comparison.
- `enumerate(f, 1)` for 1-based line numbers.
- Graceful missing-file handling with `FileNotFoundError` and `sys.stderr`.

## 8. Complexity

- Time: O(n × L) where n is lines and L is average line length.
- Space: O(m × L) for m matching lines stored.

## 9. Try it Yourself

Add whole-word matching (use `re.search(r"\bpattern\b", ...)`) and a
`--invert` flag to show non-matching lines. Test both.