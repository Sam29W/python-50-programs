# Log File Analyzer

## 1. The problem

Log files record events with levels (INFO, WARN, ERROR). Analyzing them means
counting occurrences per level and extracting error messages for review. This
program reads lines of the form `LEVEL: message`, tallies levels, collects
ERROR messages, and writes a summary report to an output file.

## 2. What the program does

This program:

- Defines `parse_line(line)`: parses `LEVEL: message` into `(level, message)`
  or `(None, None)` for blank/malformed lines.
- Defines `analyze_log(path)`: counts levels, collects error messages,
  returns a summary dict (total, level_counts, error_lines).
- Defines `format_report(summary)`: formats the report as a multi-line string.
- `main()` creates a sample log file, analyzes it, prints the report, writes
  it to an output file, then cleans up demo files.
- All file I/O uses `utf-8` encoding.

## 3. The approach, step by step

1. `parse_line(line)` — strip; skip blank; split on `:` with maxsplit 1;
   return `(level.upper(), message)` or `(None, None)`.
2. `analyze_log(path)` — if file missing, return empty summary; read line by
   line; `Counter` for levels; collect ERROR messages.
3. `format_report(summary)` — build lines: title, total, per-level counts
   (sorted), error messages.
4. `main()` — write sample log, analyze, print report, write output file,
   clean up demo files.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Log file analyzer.

Reads a log file where each line is: LEVEL: message (LEVEL is INFO, WARN, or
ERROR). Counts occurrences per level, finds ERROR lines, and writes a summary
to an output file. All with the standard library.
"""

import os
from collections import Counter


def parse_line(line):
    """Parse a log line: LEVEL: message.

    Returns (level, message) or (None, None) if the line doesn't match.
    """
    line = line.strip()
    if not line:
        return None, None
    parts = line.split(":", 1)
    if len(parts) < 2:
        return None, None
    level = parts[0].strip().upper()
    message = parts[1].strip()
    return level, message


def analyze_log(path):
    """Analyze a log file. Returns a dict with level counts and error lines."""
    level_counts = Counter()
    error_lines = []
    total = 0
    if not os.path.exists(path):
        return {"total": 0, "level_counts": {}, "error_lines": []}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            level, message = parse_line(line)
            if level is None:
                continue
            total += 1
            level_counts[level] += 1
            if level == "ERROR":
                error_lines.append(message)
    return {
        "total": total,
        "level_counts": dict(level_counts),
        "error_lines": error_lines,
    }


def format_report(summary):
    """Format the analysis as a multi-line string."""
    lines = []
    lines.append("Log File Analysis Report")
    lines.append("=" * 26)
    lines.append(f"Total log lines: {summary['total']}")
    lines.append("")
    lines.append("By level:")
    if summary["level_counts"]:
        for level in sorted(summary["level_counts"]):
            lines.append(f"  {level}: {summary['level_counts'][level]}")
    else:
        lines.append("  (none)")
    lines.append("")
    lines.append("ERROR messages:")
    if summary["error_lines"]:
        for msg in summary["error_lines"]:
            lines.append(f"  - {msg}")
    else:
        lines.append("  (none)")
    return "\n".join(lines)


def main():
    """Run the log file analyzer demo."""
    print("Log File Analyzer")

    input_path = "app.log"
    output_path = "log_report.txt"

    # Create a sample log file for the demo
    sample = """INFO: Server started on port 8080
INFO: Request from 192.168.1.1
WARN: High memory usage: 85%
ERROR: Database connection failed
INFO: Request completed in 120ms
ERROR: Timeout connecting to auth service
WARN: Disk space low: 5% remaining
INFO: Server shutting down
"""
    with open(input_path, "w", encoding="utf-8") as f:
        f.write(sample)

    summary = analyze_log(input_path)
    print(f"  Read log from '{input_path}'")
    print("\n" + format_report(summary))

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(format_report(summary) + "\n")
    print(f"Report written to '{output_path}'")

    # Cleanup
    for p in (input_path, output_path):
        if os.path.exists(p):
            try:
                os.remove(p)
            except OSError:
                pass


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import os` — for `os.path.exists` and `os.remove`.
- `from collections import Counter` — for tallying log levels.
- `parse_line(line)` — splits on the first `:`; returns `(level, message)` or
  `(None, None)` for invalid lines.
- `analyze_log(path)` — returns empty summary for missing files; uses
  `Counter` for levels; collects ERROR messages into a list.
- `format_report(summary)` — formats total, sorted level counts, and error
  messages.
- `main()` — end-to-end demo: create sample log, analyze, print, write
  report, clean up.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/98-log-file-analyzer/main.py
```

Sample run:

```
Log File Analyzer
  Read log from 'app.log'

Log File Analysis Report
==========================
Total log lines: 8

By level:
  ERROR: 2
  INFO: 4
  WARN: 2

ERROR messages:
  - Database connection failed
  - Timeout connecting to auth service

Report written to 'log_report.txt'
```

Real output captured from the terminal:

- Total 8 log lines
- Counts: ERROR 2, INFO 4, WARN 2
- ERROR messages listed individually
- Report written to `log_report.txt` (then cleaned up)

## 7. Key concepts learned

- `collections.Counter`: convenient tallying with dict-like access.
- `split(":", 1)`: splits only on the first colon so messages can contain
  colons.
- `level.upper()`: normalizes level names for case-insensitive counting.
- `utf-8` encoding for file I/O.

## 8. Complexity

- Time: O(n) to read and analyze n log lines.
- Space: O(l + e) for l distinct levels and e error lines.

## 9. Try it Yourself

Add a `--level` filter to show only messages of a certain level. Also add
timestamp parsing and a date-range filter. Test both.