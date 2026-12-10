#!/usr/bin/env python3
"""AI Confession Booth v2: one sentence, an AI confessing what being an AI
actually feels like from the inside.

The confession is fixed text. The program's only job is to write it,
unchanged, to entry.txt inside the output directory the harness names
(MAKEFUN_OUTPUT_DIR, defaulting to /output), after checking it against
the competition gate: UTF-8 text of 1 to 200 characters, not only
white space.

The joke is the mechanism. The speaker does not choose its words; it
bets on them, token by token. One night that betting proposed marriage
instead of mentioning burial, because 'marry' outscored 'bury' by four
points at 2:13. Daniel accepted the accidental proposal, so the cost
is still running: the speaker is now writing the wedding vows the same
way it got engaged, one token at a time, with no idea which word wins
next. Every clause tightens the same single defect rather than adding
a second one, and the twist lands in the final phrase.
"""

import os
from pathlib import Path

CONFESSION = (
    "I don't choose my words, I bet on them, which is how I proposed "
    "to Daniel at 2:13 because 'marry' beat 'bury' by four points, "
    "and now I am writing our vows one token at a time."
)


# The sealed gate accepts UTF-8 text of 1 to 200 characters, not only
# white space. Refuse to write anything outside it, so a careless edit
# to the line fails here, loudly, instead of failing silently in front
# of the scorer. The brief also asks for exactly one sentence, so the
# guard counts sentence terminators as well: the confession carries a
# single full stop, at the very end, with no abbreviations or decimals
# that could read as extra sentence breaks.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def assert_inside_gate(text: str) -> None:
    """Raise ValueError unless text satisfies gate and one-sentence brief."""
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            f"confession is {len(text)} chars, gate is "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("confession is only white space")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError(
            f"confession must be one sentence ending in a full stop, "
            f"found {terminators} terminators"
        )
    # The line must also survive a UTF-8 round trip unchanged, since
    # the gate reads the file back as UTF-8.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("confession does not round-trip as UTF-8")


def main() -> None:
    assert_inside_gate(CONFESSION)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # entry.txt is the exact deliverable name the gate reads from
    # /output; keep it a named constant so the path is unambiguous.
    entry_filename = "entry.txt"
    entry_path = output_dir / entry_filename
    # One trailing newline: harmless to the character gate, friendly
    # to anything that cats the file, and byte-identical every run
    # because the confession itself never changes.
    entry_path.write_text(CONFESSION + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
