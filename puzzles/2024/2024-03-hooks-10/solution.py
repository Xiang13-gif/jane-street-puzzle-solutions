"""Non-source-specific local helpers for researching Hooks 10."""

from __future__ import annotations

from collections import deque
from typing import Iterable


Cell = tuple[int, int]


def hook_cell_count(size: int) -> int:
    """Return the number of cells in a one-cell-wide ``size``-by-``size`` L hook."""

    if size < 1:
        raise ValueError("hook size must be positive")
    return 2 * size - 1


def hook_offsets(
    size: int, vertical_sign: int = 1, horizontal_sign: int = 1
) -> frozenset[Cell]:
    """Return an L hook's offsets from its elbow without retaining a puzzle grid."""

    if size < 1:
        raise ValueError("hook size must be positive")
    if vertical_sign not in (-1, 1) or horizontal_sign not in (-1, 1):
        raise ValueError("hook directions must be either -1 or 1")
    vertical_arm = {(vertical_sign * step, 0) for step in range(size)}
    horizontal_arm = {(0, horizontal_sign * step) for step in range(size)}
    return frozenset(vertical_arm | horizontal_arm)


def is_orthogonally_connected(cells: Iterable[Cell]) -> bool:
    """Return whether a nonempty finite cell set is orthogonally connected."""

    remaining = set(cells)
    if not remaining:
        return False
    reached = {next(iter(remaining))}
    frontier = deque(reached)
    while frontier:
        row, column = frontier.popleft()
        for neighbor in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if neighbor in remaining and neighbor not in reached:
                reached.add(neighbor)
                frontier.append(neighbor)
    return reached == remaining


def contains_full_two_by_two(cells: Iterable[Cell]) -> bool:
    """Return whether a cell set contains all four cells of a 2-by-2 block."""

    occupied = set(cells)
    return any(
        {
            (row, column),
            (row + 1, column),
            (row, column + 1),
            (row + 1, column + 1),
        }
        <= occupied
        for row, column in occupied
    )


def main() -> None:
    """Report the conservative research status without publishing a grid model."""

    print("Researching: local hook geometry is modeled; no completed Hooks 10 grid is claimed.")


if __name__ == "__main__":
    main()
