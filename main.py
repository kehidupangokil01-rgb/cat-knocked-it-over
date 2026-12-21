#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over — make.fun bounty entry."""
import os
from pathlib import Path
LINE = "Your mug said 'shatterproof' on the bottom, so I checked from the counter at 6:48; that crack isn't damage, it's peer review."
def publish() -> Path:
    assert len(LINE) <= 280
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(LINE + "\n", encoding="utf-8")
    return saved
if __name__ == "__main__":
    publish()
    print(LINE)
