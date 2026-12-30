"""Markdown to HTML converter.

A small converter that translates a subset of Markdown to HTML:
headings (#), bold (**), italic (*), unordered lists (-), links ([text](url)),
inline code (`code`), and paragraphs. Uses only the standard library.
"""

import re
import os
import sys


def escape_html(text):
    """Escape HTML special characters."""
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def convert_inline(line):
    """Convert inline Markdown markup within a line of text."""
    # Links: [text](url)
    line = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        r'<a href="\2">\1</a>',
        line,
    )
    # Inline code: `code`
    line = re.sub(r"`([^`]+)`", r"<code>\1</code>", line)
    # Bold: **text**
    line = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", line)
    # Italic: *text*
    line = re.sub(r"\*(.+?)\*", r"<em>\1</em>", line)
    return line


def convert_line(line):
    """Convert a single Markdown line to HTML."""
    stripped = line.strip()

    # Headings: # ## ###
    m = re.match(r"^(#{1,6})\s+(.+)$", stripped)
    if m:
        level = len(m.group(1))
        content = convert_inline(m.group(2))
        return f"<h{level}>{content}</h{level}>"

    # Unordered list: - item
    m = re.match(r"^-\s+(.+)$", stripped)
    if m:
        content = convert_inline(m.group(1))
        return f"<li>{content}</li>"

    # Paragraph
    if stripped:
        content = convert_inline(stripped)
        return f"<p>{content}</p>"

    return ""


def convert(markdown):
    """Convert a Markdown string to an HTML string."""
    lines = markdown.split("\n")
    html_lines = []
    in_list = False

    for line in lines:
        stripped = line.strip()
        if re.match(r"^-\s+", stripped):
            if not in_list:
                html_lines.append("<ul>")
                in_list = True
            html_lines.append(convert_line(line))
        else:
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            converted = convert_line(line)
            if converted:
                html_lines.append(converted)

    if in_list:
        html_lines.append("</ul>")

    return "\n".join(html_lines)


def main():
    """Run the markdown-to-html converter demo."""
    print("Markdown to HTML Converter")

    input_path = "sample.md"
    output_path = "sample.html"

    # Create a sample input file for the demo
    sample = """# My Document

This is a paragraph with **bold text** and *italic text*.

- First item
- Second item with `code`
- Third item

Visit [Example](https://example.com) for more.

## Subheading

A final paragraph with a link to [Python](https://python.org).
"""
    with open(input_path, "w", encoding="utf-8") as f:
        f.write(sample)

    with open(input_path, "r", encoding="utf-8") as f:
        markdown = f.read()

    html = convert(markdown)
    print("\nGenerated HTML:")
    print(html)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"\nHTML written to '{output_path}'")

    # Cleanup demo files
    for p in (input_path, output_path):
        if os.path.exists(p):
            try:
                os.remove(p)
            except OSError:
                pass


if __name__ == "__main__":
    main()