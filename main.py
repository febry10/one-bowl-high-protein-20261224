"""One Bowl, Five Minutes: Best High-Protein Snack (make.fun entry).

Entry contract
--------------
- Output: a single vivid plain-text recipe line written to
  ``/output/entry.txt`` (created if missing).
- Length gate: the line must be 1-180 characters long, counting the
  em dash as one character; the submitted line is 174 characters.
- Format: exactly one line, no trailing newline, UTF-8.
- Runtime: Python 3.13, standard library only, no network, no side
  effects beyond writing the entry file.

The recipe itself uses only everyday ingredients anyone already has at
home (banana, Greek yogurt, peanut butter, oats, honey, salt), needs no
cooking at all, and is ready in five minutes flat.
"""

import os

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Mash a ripe banana into thick Greek yogurt, swirl in peanut butter, "
    "scatter crunchy oats, drizzle honey and a pinch of salt \u2014 creamy, "
    "sweet, protein-packed in 5 minutes flat."
)


def validate_entry(text: str) -> None:
    """Enforce the entry contract before anything is written."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry(text: str) -> None:
    validate_entry(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
