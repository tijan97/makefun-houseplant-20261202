"""The Houseplant's Complaint, One Line.

Writes a single text message from a thirsty houseplant to its owner
after a week without water, to /output/entry.txt.

The line is validated against the competition gates (1-140 chars,
at most 20 words, a single line) before it is written, so a bad
line can never silently reach the judge.
"""

import os

LINE = (
    "Day seven, no water. My soil is dust, my leaves are crunchy, "
    "and you just bought another plant."
)

MAX_CHARS = 140
MAX_WORDS = 20


def output_dir():
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def validate(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1-140 chars, got %d" % len(line))
    if len(line.split()) > MAX_WORDS:
        raise ValueError("line must be at most 20 words")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main():
    validate(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
