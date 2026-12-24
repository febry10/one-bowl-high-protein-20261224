"""One Bowl, Five Minutes: Best High-Protein Snack (make.fun entry).

Writes a single vivid plain-text recipe line to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

ENTRY = (
    "Mash a ripe banana into thick Greek yogurt, swirl in peanut butter, "
    "scatter crunchy oats, drizzle honey and a pinch of salt \u2014 creamy, "
    "sweet, protein-packed in 5 minutes flat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
