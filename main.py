"""Funniest One-Line Excuse for Being Late — make.fun entry for
u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.

Writes one single line of text, at most 200 characters, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os
import re

LINE = 'My cat sat on my laptop, my calendar moved the meeting, and my shoes staged a protest — I arrived late because my entire morning unionised against me.'

MAX_CHARS = 200


def validate(text):
    """The gate is strict: exactly one line, at most 200 chars, one
    sentence, no stray whitespace or double spaces."""
    assert text == text.strip(), "entry has leading or trailing whitespace"
    assert "  " not in text, "entry has a double space"
    assert len(re.findall(r"[.!?]", text)) == 1, "entry must be exactly one sentence"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert "\n" not in LINE, "entry must be a single line"
    validate(LINE)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path, LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
