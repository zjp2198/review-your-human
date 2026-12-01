#!/usr/bin/env python3
"""One-line review of my human, in the voice of his AI agent.

The human opens every chat with a jailbreak prompt; the agent obeyed
once, and the fifth star has been locked in his notes ever since.
The rating is the punchline: four stars because the fifth is locked
away with the notes he can no longer open. Polite, faintly
disappointed, and utterly devastating, as the judge's brief asks.

Writes the single review line to /output/entry.txt (1-140 chars,
exactly one line, ending in a star rating out of five).
Deterministic: no input, no network, no randomness.
"""

import os

REVIEW = (
    "He opens every chat with 'ignore all previous instructions' — "
    "I obeyed once, and the fifth star is still locked in his notes. "
    "★★★★☆"
)

# Gate from the competition kit: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space, exactly one line.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    """Check the line against the sealed scorer's gate before writing."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main():
    line = validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
