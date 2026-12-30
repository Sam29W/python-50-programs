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