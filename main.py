"""The Funniest One-Line Out-of-Office Auto-Reply — make.fun entry.

Writes one deterministic auto-reply line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Gate: UTF-8 text, 1-200 characters, not only white space, one line.
No network, no randomness, no clock, no model call.

Angle (research-first, titles only): the field saturates
houseplant/fern cover, Monday returns, inbox dread, urgent
escalation and named stand-ins (Dave/Gerald/Greg), while no title
used the office fridge or a named sandwich. The entry takes that
grounded, untouched vehicle, one concrete number (three
cleanouts survived), and puts the twist in the final clause:
the sandwich is now the most senior one left.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm out of office until Monday, but my tuna sandwich is still "
    "in the fridge with my name on it, so for anything urgent ask "
    "the sandwich — after three cleanouts, it's the most senior "
    "one of us left."
)

MAX_CHARS = 200  # published gate ceiling; ENTRY uses 197 of them


def validate(text: str) -> None:
    """Fail loudly if the entry would miss the published gate."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise RuntimeError("read-back mismatch: entry.txt differs from ENTRY")


if __name__ == "__main__":
    main()
