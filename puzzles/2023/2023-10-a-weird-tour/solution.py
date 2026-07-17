"""Verify the vowel-permutation itinerary in *A Weird Tour*.

The implementation keeps only the derived vowel-swap schedule and the
independently solved destination names.  It does not reproduce the official
puzzle prose or any artwork.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations, permutations


VOWELS = "aeiou"
START_ORDER = "aeiou"

# Consecutive vowel transpositions inferred from the ten travel descriptions.
SWAP_SCHEDULE: tuple[tuple[str, str], ...] = (
    ("a", "e"),
    ("o", "u"),
    ("i", "u"),
    ("u", "a"),
    ("u", "e"),
    ("a", "i"),
    ("o", "a"),
    ("i", "e"),
    ("o", "e"),
    ("i", "o"),
)

# These are original clue resolutions, not a transcription of puzzle text.
SOLVED_NAMES: tuple[str, ...] = (
    "facetious",
    "gregarious",
    "reading up on",
    "exhaustion",
    "permutation",
    "super mario",
    "lupe fiasco",
    "question mark",
    "businesswoman",
    "burst into tears",
    "subcontinental",
)

# (One-based stop number, one-based letter positions).  Spaces are ignored.
EXTRACTION_PLAN: tuple[tuple[int, tuple[int, ...]], ...] = (
    (2, (1, 6, 8)),
    (3, (8, 9)),
    (6, (4,)),
    (7, (1,)),
    (8, (3,)),
    (9, (11,)),
    (10, (11,)),
    (11, (9, 12)),
)
META_CLUE = "group element"
MISSING_NAME = "permutation"


@dataclass(frozen=True)
class TourReport:
    """A checked certificate for the reconstructed itinerary."""

    region_count: int
    route_orders: tuple[str, ...]
    extracted_clue: str
    answer: str


def vowel_signature(text: str) -> str:
    """Return the ASCII-vowel order in ``text``, ignoring case and spacing."""
    return "".join(character for character in text.lower() if character in VOWELS)


def _validate_order(order: str) -> None:
    """Raise ``ValueError`` unless ``order`` is a permutation of the five vowels."""
    if len(order) != len(VOWELS) or set(order) != set(VOWELS):
        raise ValueError("order must contain each of a, e, i, o, u exactly once")


def swap_vowels(order: str, left: str, right: str) -> str:
    """Swap two vowel labels in a valid regional order.

    The operation is a transposition in the symmetric group on the five
    vowel letters.  It swaps labels, rather than swapping adjacent positions.
    """
    _validate_order(order)
    left, right = left.lower(), right.lower()
    if left not in VOWELS or right not in VOWELS or left == right:
        raise ValueError("a swap must use two distinct vowels")
    translation = str.maketrans({left: right, right: left})
    return order.translate(translation)


def all_region_orders() -> frozenset[str]:
    """Return the 120 possible regional vowel orders."""
    return frozenset("".join(order) for order in permutations(VOWELS))


def route_orders(start: str = START_ORDER) -> tuple[str, ...]:
    """Apply the derived transposition schedule to ``start`` inclusively."""
    _validate_order(start)
    route = [start]
    current = start
    for left, right in SWAP_SCHEDULE:
        current = swap_vowels(current, left, right)
        route.append(current)
    return tuple(route)


def indexed_letter(name: str, position: int) -> str:
    """Return one one-based alphabetic character from ``name``.

    Spaces and punctuation do not occupy positions in the puzzle's extraction.
    """
    letters = "".join(character for character in name if character.isalpha())
    if position < 1 or position > len(letters):
        raise ValueError("position is outside the name")
    return letters[position - 1]


def extract_meta_clue(names: tuple[str, ...] = SOLVED_NAMES) -> str:
    """Extract the unspaced final letter string from the solved names."""
    if len(names) != len(SOLVED_NAMES):
        raise ValueError("the itinerary must contain exactly eleven names")
    pieces: list[str] = []
    for stop, positions in EXTRACTION_PLAN:
        for position in positions:
            pieces.append(indexed_letter(names[stop - 1], position))
    return "".join(pieces)


def answer() -> str:
    """Return the missing fifth regional name in display form."""
    return MISSING_NAME.upper()


def validate_solution() -> TourReport:
    """Check the complete exact certificate and return a compact report.

    This is deliberately stronger than checking that the final word has the
    right vowel order: it verifies all 120 region states, all ten distinct
    transpositions, every solved name, the eleven-state route, and the
    letter extraction.
    """
    regions = all_region_orders()
    if len(regions) != 120:
        raise AssertionError("five vowels should have exactly 120 orders")

    expected_pairs = {frozenset(pair) for pair in combinations(VOWELS, 2)}
    schedule_pairs = {frozenset(pair) for pair in SWAP_SCHEDULE}
    if len(SWAP_SCHEDULE) != 10 or schedule_pairs != expected_pairs:
        raise AssertionError("the schedule must use every unordered vowel pair once")

    route = route_orders()
    if len(route) != len(SOLVED_NAMES) or len(set(route)) != len(route):
        raise AssertionError("the tour must visit eleven distinct regions")
    if not set(route) <= regions:
        raise AssertionError("a route state is not a valid regional order")

    observed_orders = tuple(vowel_signature(name) for name in SOLVED_NAMES)
    if observed_orders != route:
        raise AssertionError("a solved name does not match its regional vowel order")
    if SOLVED_NAMES[4] != MISSING_NAME:
        raise AssertionError("the fifth name does not match the reported answer")

    extracted = extract_meta_clue()
    if extracted != META_CLUE.replace(" ", ""):
        raise AssertionError("the indexed letters do not produce the meta-clue")

    return TourReport(
        region_count=len(regions),
        route_orders=route,
        extracted_clue=META_CLUE,
        answer=answer(),
    )


def main() -> None:
    """Print the independently checked final answer."""
    report = validate_solution()
    print(f"Answer: {report.answer}")
    print(f"Regions: {report.region_count}; visited: {len(report.route_orders)}")
    print(f"Extraction: {report.extracted_clue.upper()}")


if __name__ == "__main__":
    main()
