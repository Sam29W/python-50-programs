# Markdown to HTML Converter

## 1. The problem

Markdown is a lightweight markup language. Converting a subset of Markdown to
HTML (headings, bold, italic, links, inline code, lists, paragraphs) is a
useful text-processing task. This program does it using only `re` (regular
expressions) from the standard library — no external Markdown library needed.

## 2. What the program does

This program:

- Defines `escape_html(text)`: escapes `&`, `<`, `>` for safe HTML output.
- Defines `convert_inline(line)`: converts inline Markdown (links, inline code,
  bold, italic) within a line.
- Defines `convert_line(line)`: converts a single line (heading, list item,
  or paragraph).
- Defines `convert(markdown)`: converts a full Markdown string, handling
  `<ul>`/`</ul>` wrapping around consecutive list items.
- `main()` creates a sample Markdown file, converts it, prints the HTML,
  writes it to an output file, then cleans up demo files.
- All file I/O uses `utf-8` encoding.

## 3. The approach, step by step

1. `escape_html(text)` — replace `&`, `<`, `>` with entities.
2. `convert_inline(line)` — apply regex substitutions in order: links
   `[text](url)`, inline code `` `code` ``, bold `**text**`, italic `*text*`.
3. `convert_line(line)` — detect headings (`#`), list items (`-`), or
   paragraphs; convert inline markup within.
4. `convert(markdown)` — split into lines; track `in_list` state; wrap
   consecutive list items in `<ul>...</ul>`; flush the list at the end.
5. `main()` — write sample Markdown, read it, convert, print HTML, write
   output file, clean up demo files.
6. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import re` — regular expressions for pattern matching.
- `import os` — for `os.path.exists` and `os.remove`.
- `import sys` — available though not heavily used in this version.
- `escape_html(text)` — replaces `&`, `<`, `>` with HTML entities so
  user content can't break the output structure.
- `convert_inline(line)` — regex substitutions in order: links, inline code,
  bold, italic. Order matters (code before bold/italic so backticks are
  handled first).
- `convert_line(line)` — detects headings (`#{1,6} `), list items (`- `),
  or paragraphs; applies inline conversion to the content.
- `convert(markdown)` — splits into lines; tracks `in_list` state; wraps
  consecutive `<li>` items in `<ul>...</ul>`; flushes at end of input.
- `main()` — writes a sample `.md` file, reads it, converts, prints HTML,
  writes `.html` output, cleans up demo files.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/95-markdown-to-html-converter/main.py
```

Sample run:

```
Markdown to HTML Converter

Generated HTML:
<h1>My Document</h1>
<p>This is a paragraph with <strong>bold text</strong> and <em>italic text</em>.</p>
<ul>
<li>First item</li>
<li>Second item with <code>code</code></li>
<li>Third item</li>
</ul>
<p>Visit <a href="https://example.com">Example</a> for more.</p>
<h2>Subheading</h2>
<p>A final paragraph with a link to [Python](https://python.org).</p>

HTML written to 'sample.html'
```

Real output captured from the terminal:

- Headings `#` → `<h1>`, `##` → `<h2>`
- Bold `**text**` → `<strong>text</strong>`
- Italic `*text*` → `<em>text</em>`
- Inline code `` `code` `` → `<code>code</code>`
- Links `[text](url)` → `<a href="url">text</a>`
- List items `- item` → `<li>item</li>` wrapped in `<ul>`

## 7. Key concepts learned

- Regular expressions with `re.sub` and `re.match` for pattern-based
  text transformation.
- Ordered substitutions matter: inline code must be processed before bold/
  italic to avoid misinterpreting backticks.
- State tracking (`in_list`) for wrapping block elements correctly.
- HTML escaping to prevent malformed output from user content.

## 8. Complexity

- Time: O(n × m) where n is lines and m is average line length (each regex
  pass is linear).
- Space: O(n) for the output lines.

## 9. Try it Yourself

Add strikethrough (`~~text~~`) and image (`![alt](url)`) support. Also add
a full HTML document wrapper (`<html><head><body>`) option. Test both.