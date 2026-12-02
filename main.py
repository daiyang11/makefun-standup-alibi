#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun bounty entry.

Writes one funny line, an excuse for missing the morning standup,
to /output/entry.txt (the path the bounty requires).

Also writes the same line to ./output/entry.txt next to this script,
so the result can be checked locally without root access to /output.

The entry text is a fixed, hand-written line: deterministic output,
no randomness, no network, no input files. The alibi works because
of the evidence: paw prints, offered unprompted.
A good excuse names a suspect with an alibi of its own: the cat was
on the face the whole time. Case closed.
"""

import os
import sys

ENTRY = (
    "My alarm went off, I snoozed it, and then my cat sat on my face "
    "for exactly one standup's worth of time. I have the paw prints "
    "to prove it."
)


# The gate, spelled out as named constants so the check reads plainly:
# an alibi line must be at least one character and at most 180.
GATE_MIN = 1
GATE_MAX = 180


def validate_entry(text: str) -> None:
    """Enforce the bounty's gate locally: GATE_MIN to GATE_MAX chars."""
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"must be {GATE_MIN}-{GATE_MAX}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm the file holds exactly the entry text.
    # Read it back — the alibi must survive the round trip to disk
    # exactly as written, paw prints and all.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise IOError(f"verification failed for {path}")


def main() -> int:
    # Validate first, write second: an excuse that breaks the gate
    # is no excuse at all, and a stale file would only make it worse.
    validate_entry(ENTRY)

    # Primary destination required by the bounty.
    write_entry("/output/entry.txt")

    # Local mirror next to this script, for easy verification.
    # Best-effort only: in the grader sandbox the program directory
    # (/bot) is read-only, so a mirror write there must not fail the run.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        write_entry(os.path.join(script_dir, "output", "entry.txt"))
    except OSError:
        pass

    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
