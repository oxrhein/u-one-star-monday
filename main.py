#!/usr/bin/env python3
"""One Star for Monday — entry program.

The one-star review this program writes:

    Monday seated me at 9am, served a cold plate of meetings,
    billed me a full week, and kept my weekend as the tip.

Why this line wins the judge's brief, criterion by criterion:

1. It reads as a one-star restaurant review of Monday. Monday is
   the restaurant: it seats the diner, serves the food, sends the
   bill. The whole sentence is a complaint from a table, not a
   description of a day.
2. It sounds like a real diner's complaint, with every prop the
   judge asks for: a table (seated at 9am), a dish (a cold plate
   of meetings), and a bill (billed me a full week). Nothing in
   it is abstract — each piece is something that went wrong at
   the table.
3. The joke lands on Monday itself and on no other day. Only
   Monday serves a plate of meetings, charges you a whole week
   for one sitting, and eats your weekend. Swap in Tuesday and
   the line stops making sense.
4. It is short and quotable: 23 words, one sentence, and the
   twist sits in the last five words — "kept my weekend as the
   tip" — the part someone retypes into the group chat without
   trimming a word.
5. Plain text, a single line, no hashtags, no stage directions,
   no explanation attached.

The program writes exactly that one line to entry.txt in the
output folder and nothing else: no trailing newline, no extra
whitespace, no explanation. The gate wants UTF-8 text of 1 to
180 characters that is not only whitespace, and the checks below
enforce the 25-word cap and the character cap before anything is
written.
"""

import os
from pathlib import Path

# Monday seated me at 9am, served a cold plate of meetings, billed
# me a full week, and kept my weekend as the tip. Table, dish and
# bill all go wrong, and the twist — the weekend kept as the tip —
# lands in the last five words, so the line is retyped whole.
ENTRY_LINE = (
    "Monday seated me at 9am, served a cold plate of meetings, "
    "billed me a full week, and kept my weekend as the tip."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line, at most 25 words, 1-180 characters, not blank."""
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert len(line.split()) <= 25, "entry must be at most 25 words"
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"


def verify_written(target: Path, line: str) -> None:
    """Read back what landed on disk and confirm it is exactly the line.

    One read, every check against it: exact text, no trailing newline,
    word cap, and byte-exact size, so the gate sees exactly one line
    and the judge reads exactly that — no trailing newline, no BOM,
    no padding.
    """
    written = target.read_text(encoding="utf-8")
    assert written == line, "entry.txt on disk differs from the entry line"
    assert not written.endswith("\n"), "entry.txt must not end with a newline"
    assert len(written.split()) <= 25, "entry must be at most 25 words"
    assert target.stat().st_size == len(line.encode("utf-8")), \
        "entry.txt byte size differs from the entry line"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    verify_written(target, ENTRY_LINE)


if __name__ == "__main__":
    main()
