"""Cold-email subject line formula entry (v2).

Writes a single deterministic artifact: a reusable subject-line
formula plus a concrete worked example, sized for the gate
(1-280 characters, under 40 words).
"""

import os
from pathlib import Path

MAX_CHARS = 280
MAX_WORDS = 40  # exclusive upper bound from the brief

FORMULA = "Formula: {Name}: {rival} added {move}—will your {customers} switch?"
EXAMPLE = (
    "Example: Priya: Brightpath added Sunday hours—will your Saturday "
    "patients switch?"
)
TEXT = f"{FORMULA} {EXAMPLE}"


def output_path():
    """Resolve the artifact location from the runner environment."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def validate(text):
    """Guard the competition gate; return (char_count, word_count)."""
    chars = len(text)
    words = len(text.split())
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError(f"char gate failed: {chars} not in 1..{MAX_CHARS}")
    if words >= MAX_WORDS:
        raise ValueError(f"word gate failed: {words} not < {MAX_WORDS}")
    return chars, words


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").rstrip("\n")
    if written != TEXT:
        raise ValueError("read-back mismatch: artifact differs from TEXT")
    chars, words = validate(written)
    print(f"{chars} chars, {words} words -> {path}")


if __name__ == "__main__":
    main()
