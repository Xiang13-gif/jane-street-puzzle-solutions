"""A compact arithmetic certificate for the independently solved F-pentomino puzzle.

The official drawing is intentionally not stored here: retaining its outlined
regions and clue totals would recreate the puzzle input.  During research an
exact temporary mixed-integer model enumerated all legal F-pentomino placements
against the source image.  This module preserves only the non-reconstructive
aggregate certificate needed to check the published conclusion.
"""

from __future__ import annotations

from math import prod
from typing import Mapping


BOARD_SIDE = 17
REGION_COUNT = 20
KNOWN_ROW_TOTAL = 441
MAX_GEOMETRIC_SCALE = BOARD_SIDE // 3
COMMON_REGION_SUM = 24
SCALE_COUNTS: Mapping[int, int] = {1: 10, 2: 4, 3: 2}
EMPTY_COMPONENT_SIZES = (1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 4, 6, 7, 7, 8, 8)
FINAL_ANSWER = 346_816_512


def pentomino_area(scale: int) -> int:
    """Return the number of cells occupied by an F pentomino scaled by ``scale``."""

    if scale < 1:
        raise ValueError("scale must be positive")
    return 5 * scale * scale


def pentomino_value(scale: int) -> int:
    """Return the total written value contributed by a scaled F pentomino."""

    if scale < 1:
        raise ValueError("scale must be positive")
    return scale * pentomino_area(scale)


def possible_common_sums() -> tuple[int, ...]:
    """Bound the shared outlined-region sum before the exact placement search.

    The visually supplied row clues total 441 apart from one row.  A 17-cell
    row can contain values at most five because a scaled F spans three scaled
    cells in each bounding-box direction on this 17-by-17 board.  Thus the
    total of the twenty equal regions lies between 441 and 526.
    """

    lower = (KNOWN_ROW_TOTAL + REGION_COUNT - 1) // REGION_COUNT
    upper = (KNOWN_ROW_TOTAL + BOARD_SIDE * MAX_GEOMETRIC_SCALE) // REGION_COUNT
    return tuple(range(lower, upper + 1))


def certificate_total() -> int:
    """Return the total filled value implied by the retained scale counts."""

    return sum(count * pentomino_value(scale) for scale, count in SCALE_COUNTS.items())


def certificate_occupied_area() -> int:
    """Return the total occupied-cell count implied by the retained certificate."""

    return sum(count * pentomino_area(scale) for scale, count in SCALE_COUNTS.items())


def empty_component_product(sizes: tuple[int, ...] = EMPTY_COMPONENT_SIZES) -> int:
    """Return the product of positive orthogonally connected empty-component sizes."""

    if any(size < 1 for size in sizes):
        raise ValueError("component sizes must be positive")
    return prod(sizes)


def validate_aggregate_certificate() -> bool:
    """Check all non-source-specific arithmetic invariants of the solution."""

    return (
        possible_common_sums() == (23, 24, 25, 26)
        and COMMON_REGION_SUM in possible_common_sums()
        and certificate_total() == REGION_COUNT * COMMON_REGION_SUM
        and certificate_occupied_area() + sum(EMPTY_COMPONENT_SIZES) == BOARD_SIDE * BOARD_SIDE
        and empty_component_product() == FINAL_ANSWER
    )


def answer() -> int:
    """Return the independently checked empty-component area product."""

    if not validate_aggregate_certificate():
        raise RuntimeError("aggregate certificate is inconsistent")
    return FINAL_ANSWER


def main() -> None:
    """Print the answer and a concise non-reconstructive certificate."""

    print(f"common outlined-region sum: {COMMON_REGION_SUM}")
    print(f"F-pentomino scale counts: {dict(SCALE_COUNTS)}")
    print(f"answer: {answer()}")


if __name__ == "__main__":
    main()
