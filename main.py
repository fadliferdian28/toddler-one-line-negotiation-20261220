"""Toddler's One-Line Negotiation: writes the entry line to entry.txt."""

import os

ENTRY = (
    "I eat one pea if it rides the spoon like a boat "
    "and you do the splash noise at my mouth."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
