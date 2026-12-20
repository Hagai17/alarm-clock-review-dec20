#!/usr/bin/env python3
"""Write a one-line review of my alarm clock to the entry file.

The gripe is simple: this clock does not believe in a private wake-up.
Its single volume setting treats the whole building as its audience,
so the neighbors get the 6:30 show whether they paid for it or not.
"""

import os

# The entry itself, kept as plain data so the length check below runs
# before a single byte reaches the output file.
REVIEW_LINE = (
    "One volume: whole apartment building. At 6:30 my neighbors "
    "— who never bought this alarm clock — own one too."
)

MAX_CHARACTERS = 140


def entry_path() -> str:
    """Return where the entry belongs, with a local fallback.

    The grader provides an /output directory; when running by hand
    that directory usually does not exist, so fall back to a file
    beside this program.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> None:
    assert 1 <= len(REVIEW_LINE) <= MAX_CHARACTERS, (
        f"review must be 1-{MAX_CHARACTERS} characters, "
        f"got {len(REVIEW_LINE)}"
    )
    assert "\n" not in REVIEW_LINE, "review must be a single line"

    path = entry_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW_LINE)

    print(REVIEW_LINE)
    print(f"({len(REVIEW_LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
