#!/usr/bin/env python3
"""Write one short funny line: the text an alarm clock sends at 5am."""

import os
import re

LINE = (
    "It is 5am and I have already told your coffee you are awake, "
    "so one of you is lying."
)


def check(line):
    """Check the line against the contest gate and brief.

    The sentence-end pattern only counts punctuation followed by
    whitespace or the end of the line, so abbreviations would not be
    mistaken for extra sentences.
    """
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1 to 140 characters")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    if "\n" in line:
        raise ValueError("line must be a single line")
    sentence_ends = re.findall(r"[.!?](?:\s|$)", line)
    if len(sentence_ends) != 1:
        raise ValueError("line must be one sentence")


def main():
    check(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    check(written)
    if written != LINE:
        raise ValueError("written line does not match the intended line")


if __name__ == "__main__":
    main()
