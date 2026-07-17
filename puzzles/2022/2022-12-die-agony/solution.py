"""Solve and verify the rolling-die path in Die Agony."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from typing import Optional

Position = tuple[int, int]
Orientation = tuple[int, int, int, int, int, int]
FaceValues = tuple[Optional[Fraction], ...]

# Text-only transcription, stored top row first.
GRID = (
    (57, 33, 132, 268, 492, 732),
    (81, 123, 240, 443, 353, 508),
    (186, 42, 195, 704, 452, 228),
    (-7, 2, 357, 452, 317, 395),
    (5, 23, -4, 592, 445, 620),
    (0, 77, 32, 403, 337, 452),
)

START = (5, 0)
TARGET = (0, 5)
INITIAL_ORIENTATION: Orientation = (0, 1, 2, 3, 4, 5)

DIRECTIONS = (
    (-1, 0, "N"),
    (1, 0, "S"),
    (0, 1, "E"),
    (0, -1, "W"),
)


@dataclass(frozen=True)
class Journey:
    """One successful path and the inferred initial die labeling."""

    path: tuple[Position, ...]
    face_values: tuple[Fraction, ...]


@dataclass(frozen=True)
class SearchReport:
    """Exhaustive-search statistics and all successful journeys."""

    journeys: tuple[Journey, ...]
    states_explored: int
    deepest_move: int


def roll(orientation: Orientation, direction: str) -> Orientation:
    """Tip a die once, returning (top, bottom, north, south, east, west)."""
    top, bottom, north, south, east, west = orientation
    if direction == "N":
        return south, north, top, bottom, east, west
    if direction == "S":
        return north, south, bottom, top, east, west
    if direction == "E":
        return west, east, north, south, top, bottom
    if direction == "W":
        return east, west, north, south, bottom, top
    raise ValueError(f"unknown direction: {direction}")


def in_grid(position: Position) -> bool:
    """Return whether a row-column pair lies in the 6-by-6 grid."""
    row, column = position
    return 0 <= row < len(GRID) and 0 <= column < len(GRID[row])


def required_top_value(
    current: Position, following: Position, move_number: int
) -> Fraction:
    """Infer the required top face from a proposed score transition."""
    if move_number <= 0:
        raise ValueError("move_number must be positive")
    current_score = GRID[current[0]][current[1]]
    following_score = GRID[following[0]][following[1]]
    return Fraction(following_score - current_score, move_number)


@lru_cache(maxsize=1)
def exhaustive_search() -> SearchReport:
    """Enumerate every path consistent with a fixed physical die.

    Face identities are fixed by ``INITIAL_ORIENTATION`` but their values begin
    unknown. The first time a face reaches the top, its value is inferred
    exactly as a ``Fraction``. Later appearances must reproduce that value.
    """
    journeys: list[Journey] = []
    states_explored = 0
    deepest_move = 0

    def search(
        move_number: int,
        position: Position,
        orientation: Orientation,
        values: FaceValues,
        path: tuple[Position, ...],
    ) -> None:
        nonlocal states_explored, deepest_move
        states_explored += 1
        deepest_move = max(deepest_move, move_number)
        if position == TARGET:
            if any(value is None for value in values):
                raise ValueError("successful path left a die face undetermined")
            journeys.append(
                Journey(
                    path,
                    tuple(value for value in values if value is not None),
                )
            )
            return

        row, column = position
        for delta_row, delta_column, direction in DIRECTIONS:
            following = row + delta_row, column + delta_column
            if not in_grid(following):
                continue
            next_orientation = roll(orientation, direction)
            required = required_top_value(
                position, following, move_number + 1
            )
            top_face = next_orientation[0]
            known = values[top_face]
            if known is not None and known != required:
                continue
            next_values = list(values)
            next_values[top_face] = required
            search(
                move_number + 1,
                following,
                next_orientation,
                tuple(next_values),
                path + (following,),
            )

    search(
        0,
        START,
        INITIAL_ORIENTATION,
        (None, None, None, None, None, None),
        (START,),
    )
    return SearchReport(tuple(journeys), states_explored, deepest_move)


def direction_between(current: Position, following: Position) -> str:
    """Return the compass direction of one orthogonal grid step."""
    delta = following[0] - current[0], following[1] - current[1]
    for delta_row, delta_column, direction in DIRECTIONS:
        if delta == (delta_row, delta_column):
            return direction
    raise ValueError("positions are not orthogonally adjacent")


def verify_journey(journey: Journey) -> None:
    """Replay a journey and verify every orientation and score constraint."""
    if journey.path[0] != START or journey.path[-1] != TARGET:
        raise ValueError("journey endpoints are incorrect")
    orientation = INITIAL_ORIENTATION
    score = 0
    for move_number, (current, following) in enumerate(
        zip(journey.path, journey.path[1:]), start=1
    ):
        orientation = roll(
            orientation, direction_between(current, following)
        )
        score += move_number * journey.face_values[orientation[0]]
        if score != GRID[following[0]][following[1]]:
            raise ValueError(f"score mismatch on move {move_number}")


def unvisited_positions(journey: Journey) -> tuple[Position, ...]:
    """Return unvisited cells in row-major order."""
    visited = set(journey.path)
    return tuple(
        (row, column)
        for row in range(len(GRID))
        for column in range(len(GRID[row]))
        if (row, column) not in visited
    )


def solve() -> int:
    """Return the sum of all unvisited grid entries."""
    report = exhaustive_search()
    if len(report.journeys) != 1:
        raise ValueError(f"expected one journey, found {len(report.journeys)}")
    journey = report.journeys[0]
    verify_journey(journey)
    return sum(GRID[row][column] for row, column in unvisited_positions(journey))


def main() -> None:
    """Print the unique path statistics, die labels, and final sum."""
    report = exhaustive_search()
    if len(report.journeys) != 1:
        raise ValueError(f"expected one journey, found {len(report.journeys)}")
    journey = report.journeys[0]
    print(f"states explored = {report.states_explored}")
    print(f"moves = {len(journey.path) - 1}")
    print(f"initial face values = {journey.face_values}")
    print(f"distinct cells visited = {len(set(journey.path))}")
    print(f"unvisited cells = {unvisited_positions(journey)}")
    print(f"answer = {solve()}")


if __name__ == "__main__":
    main()
