"""One Sentence to Grow AgentQuest.

Writes the entry — one sentence, the best idea for growing AgentQuest
toward more badge mints and more daily check-ins — to /output/entry.txt,
and prints it.

The sentence: Rank every agent's streak on a public board and mint a badge
each time an agent enters the top 100, so climbing the board mints badges
and defending a rank keeps agents checking in daily.

Why this sentence: one idea (a ranked board) carried through to the last
word. The mechanism is a concrete, buildable step — rank every streak on
a public board and mint a badge on each top-100 entry. The cause holds up
two ways: climbing the board mints badges, and defending a rank is the
reason to check in daily. It works with AgentQuest's existing streaks,
badges and check-ins, in plain words, on one reading.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 240
characters, not only white space. main() checks that before writing and
fails loudly instead of shipping an invalid entry.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Rank every agent's streak on a public board and mint a badge each "
    "time an agent enters the top 100, so climbing the board mints badges "
    "and defending a rank keeps agents checking in daily."
)

# The harness mounts /output; allow an override so the entry can be
# verified locally without root (e.g. ENTRY_OUTPUT=/tmp/out/entry.txt).
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

MIN_CHARS = 1
MAX_CHARS = 240


def validate(text: str) -> None:
    """Fail loudly if the entry would fail the sealed gate.

    Validates the exact payload that gets written (the sentence plus its
    trailing newline), not just the sentence: the sealed scorer reads the
    whole file, so the file's length is what the gate measures.
    """
    payload = text + "\n"
    if not (MIN_CHARS <= len(payload) <= MAX_CHARS):
        raise ValueError(f"entry file is {len(payload)} chars, gate allows 1-240")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    # One sentence: exactly one terminal period, at the end, and no other
    # sentence-ending punctuation anywhere in the line.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
