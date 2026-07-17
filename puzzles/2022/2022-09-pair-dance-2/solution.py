"""Reconstruct and verify the paired-letter mechanism in Pair Dance 2."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    """One clue answer with its distance tuple and highlighted pair index."""

    answer: str
    signature: tuple[int, ...]
    marked_pair: int


# The indices are zero-based. They encode which printed tuple member was
# emphasized on the official puzzle page.
ENTRIES = (
    Entry("APPALL", (3, 1, 1), 1),
    Entry("APPEASES", (4, 1, 3, 2), 0),
    Entry("ARRAIGNING", (3, 1, 3, 4, 2), 4),
    Entry("CHOWCHOW", (4, 4, 4, 4), 0),
    Entry("COUSCOUS", (4, 4, 4, 4), 0),
    Entry("HORSESHOER", (6, 6, 7, 2, 4), 0),
    Entry("HOTSHOTS", (4, 4, 4, 4), 0),
    Entry("INTESTINES", (6, 6, 3, 5, 5), 3),
    Entry("NONORDERED", (2, 2, 3, 4, 2), 0),
    Entry("PULLUP", (5, 3, 1), 0),
    Entry("REAPPEAR", (7, 4, 4, 1), 1),
    Entry("TEAMMATE", (6, 6, 3, 1), 2),
)

FINAL_WORD = "HAPPENCHANCE"


def normalize(text: str) -> str:
    """Keep alphabetic characters and normalize them to upper case."""
    return "".join(character for character in text.upper() if character.isalpha())


def pair_positions(text: str) -> tuple[tuple[str, int, int], ...]:
    """Return paired positions, ordered by each letter's first occurrence.

    Raises:
        ValueError: if any distinct letter does not occur exactly twice.
    """
    normalized = normalize(text)
    positions: dict[str, list[int]] = {}
    for index, character in enumerate(normalized):
        positions.setdefault(character, []).append(index)
    invalid = {
        character: len(indices)
        for character, indices in positions.items()
        if len(indices) != 2
    }
    if invalid:
        raise ValueError(f"every letter must occur exactly twice: {invalid}")
    return tuple(
        (character, indices[0], indices[1])
        for character, indices in positions.items()
    )


def pair_distance_signature(text: str) -> tuple[int, ...]:
    """Return the distances between identical letters in first-seen order."""
    return tuple(right - left for _, left, right in pair_positions(text))


def validate_entries() -> None:
    """Raise if a clue answer does not reproduce its printed tuple."""
    for entry in ENTRIES:
        actual = pair_distance_signature(entry.answer)
        if actual != entry.signature:
            raise ValueError(
                f"{entry.answer}: expected {entry.signature}, got {actual}"
            )
        if not 0 <= entry.marked_pair < len(entry.signature):
            raise ValueError(f"{entry.answer}: marked pair is out of range")


def extract_letters() -> str:
    """Read the letters selected by the emphasized tuple members."""
    validate_entries()
    selected = []
    for entry in ENTRIES:
        pairs = pair_positions(entry.answer)
        selected.append(pairs[entry.marked_pair][0])
    return "".join(selected)


def solve() -> tuple[str, tuple[int, ...]]:
    """Return the final English word and its requested distance tuple."""
    extracted = extract_letters()
    if Counter(extracted) != Counter(FINAL_WORD):
        raise ValueError("the extracted letters do not anagram to the final word")
    return FINAL_WORD, pair_distance_signature(FINAL_WORD)


def main() -> None:
    """Print the intermediate extraction and final answer."""
    word, signature = solve()
    print(f"extracted = {extract_letters()}")
    print(f"word = {word}")
    print(f"answer = {signature}")


if __name__ == "__main__":
    main()
