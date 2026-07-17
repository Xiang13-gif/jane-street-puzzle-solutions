"""A small extraction certificate for the Hall of Mirrors 2 meta answer.

The official drawing is not reproduced.  This module intentionally stores only
the sixteen decoded letter symbols, rather than its mirror layout or ray path.
It checks the final text assembly, including the separate apostrophe mark.
"""

from __future__ import annotations

from typing import Sequence


PANEL_LETTERS = ("S", "E", "A", "S", "O", "N", "S", "G", "R", "E", "E", "T", "I", "N", "G", "S")
APOSTROPHE_AFTER = 6
FINAL_ANSWER = "SEASON'S GREETINGS"


def decode_panels(letters: Sequence[str]) -> str:
    """Assemble the phrase from sixteen ordered semaphore-panel letters.

    The separate orange mark is an apostrophe, inserted after the first six
    panel letters.  This helper validates a compact semantic certificate, not
    the copyrighted mirror drawing that produced it.
    """

    if len(letters) != 16:
        raise ValueError("exactly sixteen panel letters are required")
    if any(len(letter) != 1 or not letter.isalpha() or not letter.isupper() for letter in letters):
        raise ValueError("panel letters must be one uppercase alphabetic character each")
    first = "".join(letters[:APOSTROPHE_AFTER])
    second = "".join(letters[APOSTROPHE_AFTER:])
    return f"{first}'S {second[1:]}" if second.startswith("S") else f"{first}' {second}"


def answer() -> str:
    """Return the solved phrase after checking its compact extraction certificate."""

    message = decode_panels(PANEL_LETTERS)
    if message != FINAL_ANSWER:
        raise RuntimeError("the extraction certificate is inconsistent")
    return message


def main() -> None:
    """Print the answer without reproducing source-image geometry."""

    print(f"decoded panels: {len(PANEL_LETTERS)}")
    print(f"answer: {answer()}")


if __name__ == "__main__":
    main()
