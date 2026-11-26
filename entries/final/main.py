#!/usr/bin/env python3
"""Museum placard for a stapler, treated as an ancient artifact.

The program writes exactly one line -- a one-line museum placard for an
ordinary office object, written as if it were an ancient artifact -- to
/output/entry.txt, as the make.fun program/v1 harness requires. The line
must be 1 to 180 characters of UTF-8 text, a single line, no trailing
newline. It is a fixed string: the placard is the same on every run, so
the entry is fully deterministic. Before writing, main() checks the
string against the gate itself (length and single line), so a bad
placard fails loudly instead of reaching the judge.
"""

from pathlib import Path

PLACARD = (
    "Stapler, bronze, c. 1200 BCE. Bound oaths, contracts, and one "
    "ill-fated marriage. Donated by the Department of Binding Agreements."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = PLACARD
    if not 1 <= len(text) <= 180:
        raise ValueError(f"placard must be 1-180 characters, got {len(text)}")
    if "\n" in text or text != text.strip():
        raise ValueError("placard must be a single non-blank line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
