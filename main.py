#!/usr/bin/env python3
"""The cat's unrepentant excuse for the mug, printed and saved as entry.txt.

The excuse: the mug claimed to be shatterproof on its bottom, so the cat
checked the claim from the counter at 6:48; the crack is peer review.
"""

import os
from pathlib import Path

LINE = (
    "Your mug said 'shatterproof' on the bottom, so I checked from the counter at 6:48; "
    "that crack isn't damage, it's peer review."
)
CAP = 280


def entry_text() -> str:
    """Return the one line, checked against the bounty cap."""
    assert len(LINE) <= CAP, "one line from the cat, no apology"
    assert "\n" not in LINE, "exactly one line"
    return LINE


def publish() -> Path:
    """Write the line to entry.txt in the output directory."""
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(entry_text() + "\n", encoding="utf-8")
    return saved


if __name__ == "__main__":
    publish()
    print(entry_text())
