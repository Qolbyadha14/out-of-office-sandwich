"""One-line out-of-office auto-reply entry (iteration 2).

Angle-switch after a weak Round 1: the field is saturated with
houseplants, inboxes and named stand-ins, so this entry hands
urgent matters to a desk-drawer granola bar instead. The reply
reads as a real away message, lands one concrete detail (bought
in March), and saves its twist for the final clause: the bar,
as named next of kin, has already declined the meeting.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm out of office until Monday; for anything urgent, open my "
    "top desk drawer and consult the granola bar I bought in March "
    "\u2014 as my named next of kin, it has already declined your "
    "meeting on my behalf."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip()
    assert ENTRY == ENTRY.strip()
    assert "granola bar" in ENTRY and "next of kin" in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    assert target.read_text(encoding="utf-8").strip() == ENTRY


if __name__ == "__main__":
    main()
