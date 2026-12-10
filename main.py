#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry (v2).

Writes one line, the sentence mom repeats most often, to /output/entry.txt.
Standard library only. Deterministic: same output on every run.

v2 revision: new entry line (the dinner-table line instead of the
phone-call line) and a restructured writer — the line is assembled from
its spoken clauses and validated by a dedicated function.
"""

import os
import sys

# The dinner-table line, in the order mom actually says it.
CLAUSES = [
    "Eat your rice first, the chicken is for your father",
    "and don't you dare leave one grain on your plate",
    "some child out there is starving.",
]

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def build_entry() -> str:
    """Join the spoken clauses into the single line mom repeats."""
    first, *rest = CLAUSES
    return first + " — " + ", ".join(rest)


def validate(text: str) -> None:
    """Gate: UTF-8 text, 1-200 characters, not only whitespace."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200 limit")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text


def write_entry(path: str = OUTPUT_PATH) -> int:
    text = build_entry()
    validate(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return len(text)


def main() -> int:
    chars = write_entry()
    print(f"wrote {chars} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
