"""Reusable local rules for researching the Knight Moves 5 optimization puzzle.

The source altitude board is not retained because it is a complete official
puzzle input.  These helpers model the unambiguous local 3-D knight condition
and one stationary sinking operation under the documented interpretation.  A
global longest-tour certificate has not yet been established.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Sequence


Point3D = tuple[int, int, Fraction]


def is_three_dimensional_knight_move(start: Point3D, finish: Point3D) -> bool:
    """Return whether the coordinate differences are a permutation of ``0,1,2``."""

    differences = sorted(abs(finish[index] - start[index]) for index in range(3))
    return differences == [0, 1, 2]


def required_altitude_difference(delta_row: int, delta_column: int) -> int:
    """Return the required absolute altitude difference for a planar displacement.

    A planar ordinary-knight displacement needs vertical difference zero; a
    two-square straight displacement needs vertical difference one; and a
    one-square straight displacement needs vertical difference two.
    """

    planar = sorted((abs(delta_row), abs(delta_column)))
    if planar == [1, 2]:
        return 0
    if planar == [0, 2]:
        return 1
    if planar == [0, 1]:
        return 2
    raise ValueError("the planar displacement cannot be completed to a 3-D knight move")


def sink_while_waiting(
    altitudes: Sequence[Fraction],
    current: int,
    opposite: int,
    minutes: Fraction,
) -> tuple[Fraction, ...]:
    """Apply one stationary sinking interval under the recorded local model.

    Every point at the current altitude sinks by ``minutes / n``.  If the
    diametrically opposite point began at that same altitude, it is excluded
    from the sinking group and remains fixed; otherwise it rises by the same
    amount.  The function does not claim to search or optimize a full tour.
    """

    if not altitudes:
        raise ValueError("at least one altitude is required")
    if not 0 <= current < len(altitudes) or not 0 <= opposite < len(altitudes):
        raise ValueError("current and opposite indices must be in range")
    if current == opposite:
        raise ValueError("current and opposite points must be distinct")
    if minutes < 0:
        raise ValueError("waiting time must be non-negative")
    level = altitudes[current]
    sinking = [index for index, altitude in enumerate(altitudes) if altitude == level and index != opposite]
    if not sinking:
        raise RuntimeError("the current point must belong to the sinking group")
    change = minutes / len(sinking)
    result = list(altitudes)
    for index in sinking:
        result[index] -= change
    if altitudes[opposite] != level:
        result[opposite] += change
    return tuple(result)


def main() -> None:
    """Report the deliberately conservative research status."""

    print("Researching: local move and sinking rules are modeled; no longest tour is claimed.")


if __name__ == "__main__":
    main()
