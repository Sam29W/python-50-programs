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