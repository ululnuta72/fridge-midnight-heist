"""Emit the one-liner this entry stakes its midnight on.

Premise, kept deliberately small: the fridge door opens with the
care of a safe being cracked, and the loot turns out to be a
resolution the narrator swore to only a few hours earlier.
"""

import os
import sys
from pathlib import Path

# The whole entry. One sentence, comfortably inside the length cap,
# with the turn saved for the final clause.
SENTENCE = (
    "I opened the fridge at midnight like a burglar cracking a safe, "
    "except the only thing I was stealing was a decision I'd made "
    "at dinner."
)

MAX_CHARS = 280


def validate(sentence: str) -> str:
    """Refuse anything the gate would refuse, before writing a byte."""
    if not sentence or sentence != sentence.strip():
        raise ValueError("the sentence must be present and trimmed")
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"{len(sentence)} characters exceeds {MAX_CHARS}")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("the sentence must stay on one line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("exactly one full stop, and it closes the line")
    return sentence


def destination() -> Path:
    """Where the grader expects the text: entry.txt in the output dir."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> int:
    sentence = validate(SENTENCE)
    target = destination()
    target.write_text(sentence, encoding="utf-8")
    # Read it back: a silent short write would sink the entry.
    if target.read_text(encoding="utf-8") != sentence:
        raise RuntimeError("the file on disk differs from the sentence")
    words = len(sentence.split())
    print(f"wrote {len(sentence)} characters ({words} words) to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
