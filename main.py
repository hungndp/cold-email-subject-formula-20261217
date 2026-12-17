#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry.

The entry pairs one reusable fill-in formula with one filled example.
The rival's concrete move creates urgency, the recipient's visible gap
creates relevance, and the closing clause names what switching costs.
"""

import os
from pathlib import Path

FORMULA = (
    "Formula: {Name}, {rival} just {move}; your {asset} still {gap} "
    "— before your {customers} switch."
)
EXAMPLE = (
    "Example: Priya, Brightpath just added Sunday hours; your booking "
    "page still hides Saturdays — before your Saturday patients switch."
)
ENTRY = FORMULA + " " + EXAMPLE

MAX_CHARS = 280
MAX_WORDS = 39  # brief: under 40 words total


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, brief is under 40")
    for slot in ("{Name}", "{rival}", "{move}", "{asset}", "{gap}", "{customers}"):
        if slot not in text:
            raise ValueError(f"formula slot {slot} missing")
    # The filled example must visibly follow the formula's shape.
    for anchor in ("Priya,", "Brightpath just", "still hides", "before your"):
        if anchor not in text:
            raise ValueError(f"example anchor {anchor!r} missing")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    validate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    readback = target.read_text(encoding="utf-8").rstrip("\n")
    if readback != ENTRY:
        raise RuntimeError("readback does not match entry")
    print(f"formula+example ready: {len(ENTRY)} chars, "
          f"{len(ENTRY.split())} words, gate {MAX_CHARS} chars -> {target}")


if __name__ == "__main__":
    main()
