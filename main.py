"""Write the make.fun bounty entry to /output/entry.txt.

The entry text is a single-line software bug-report subject where the
reporter is unmistakably at fault. It is stored here as one string literal
and written verbatim (no trailing newline).
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 200

ENTRY = "Photo app says storage full, but I only saved 40,000 screenshots of 'storage full'"


def validate(text):
    """Check the entry against the bounty rules: non-empty, single line, <=200 chars."""
    if not text:
        raise ValueError("entry text is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry text exceeds %d characters" % MAX_CHARS)


def write_entry(text):
    """Write the exact text to the absolute output path, creating the dir if needed."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
