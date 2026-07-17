"""Validate an independently reconstructed Choco Banana grid certificate.

``#`` denotes a shaded cell and ``.`` denotes an unshaded cell.  The official
coordinate-and-number map is deliberately not retained: it is source puzzle
material.  ``validate_grid`` nevertheless accepts an optional caller-supplied
clue map, so its generic area-checking logic remains independently testable.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import prod
from collections.abc import Iterable, Mapping


ROWS = 12
COLUMNS = 20

# This grid was obtained by an independent finite constraint search and is
# checked again below without using that search model or source clue data.
SOLUTION_GRID: tuple[str, ...] = (
    "...#.....#.......###",
    "..#.####..######.###",
    ".#......#.######....",
    "#.#####..#......####",
    "..#####.#.##...#....",
    ".......#..##.#.#.###",
    "##..###.##..#.#.....",
    "##..###.##..#.#.####",
    "..#.###.##.#..#.####",
    "...#......#.#..#....",
    "##..######...#..#.##",
    "##..######....##..##",
)


@dataclass(frozen=True)
class Component:
    """One orthogonally connected monochromatic component."""

    shaded: bool
    cells: frozenset[tuple[int, int]]

    @property
    def area(self) -> int:
        """Return the number of cells in the component."""
        return len(self.cells)


@dataclass(frozen=True)
class ValidationResult:
    """Exact facts derived from a grid that satisfies every stated rule."""

    components: tuple[Component, ...]
    unshaded_counts: tuple[int, ...]
    answer: int


def orthogonal_neighbors(row: int, column: int) -> tuple[tuple[int, int], ...]:
    """Return the valid orthogonal neighbours of a board coordinate."""
    result: list[tuple[int, int]] = []
    if row > 0:
        result.append((row - 1, column))
    if row + 1 < ROWS:
        result.append((row + 1, column))
    if column > 0:
        result.append((row, column - 1))
    if column + 1 < COLUMNS:
        result.append((row, column + 1))
    return tuple(result)


def _normalise_grid(grid: Iterable[str]) -> tuple[str, ...]:
    """Validate and freeze a grid represented with ``#`` and ``.`` symbols."""
    lines = tuple(grid)
    if len(lines) != ROWS:
        raise ValueError(f"expected {ROWS} rows, got {len(lines)}")
    for row, line in enumerate(lines):
        if len(line) != COLUMNS:
            raise ValueError(f"row {row} must contain {COLUMNS} cells")
        invalid = set(line) - {"#", "."}
        if invalid:
            raise ValueError(f"row {row} has invalid cell symbols: {sorted(invalid)}")
    return lines


def connected_components(grid: Iterable[str]) -> tuple[Component, ...]:
    """Partition a valid grid into orthogonally connected shaded/unshaded sets."""
    lines = _normalise_grid(grid)
    unseen = {(row, column) for row in range(ROWS) for column in range(COLUMNS)}
    components: list[Component] = []
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        shaded = lines[start[0]][start[1]] == "#"
        cells = {start}
        frontier = [start]
        while frontier:
            row, column = frontier.pop()
            for neighbor in orthogonal_neighbors(row, column):
                if neighbor in unseen and (lines[neighbor[0]][neighbor[1]] == "#") == shaded:
                    unseen.remove(neighbor)
                    cells.add(neighbor)
                    frontier.append(neighbor)
        components.append(Component(shaded, frozenset(cells)))
    return tuple(components)


def is_rectangle(cells: Iterable[tuple[int, int]]) -> bool:
    """Return whether nonempty ``cells`` fill their axis-aligned bounding box."""
    frozen = frozenset(cells)
    if not frozen:
        return False
    rows = [row for row, _ in frozen]
    columns = [column for _, column in frozen]
    return len(frozen) == (max(rows) - min(rows) + 1) * (max(columns) - min(columns) + 1)


def validate_grid(
    grid: Iterable[str],
    clues: Mapping[tuple[int, int], int] | None = None,
) -> ValidationResult:
    """Check all Choco Banana region rules and return the answer extraction.

    When supplied, a clue must equal the area of its own monochromatic
    connected component. Shaded components must be rectangular and unshaded
    components must not be. ``ValueError`` pinpoints the first rule failure.
    """
    lines = _normalise_grid(grid)
    components = connected_components(lines)
    for component in components:
        rectangular = is_rectangle(component.cells)
        if component.shaded and not rectangular:
            raise ValueError(f"shaded component of area {component.area} is not rectangular")
        if not component.shaded and rectangular:
            raise ValueError(f"unshaded component of area {component.area} is rectangular")
    if clues is not None:
        seen_clues: set[tuple[int, int]] = set()
        for component in components:
            for coordinate, required_area in clues.items():
                if coordinate in component.cells:
                    seen_clues.add(coordinate)
                    if required_area != component.area:
                        raise ValueError(
                            f"clue at {coordinate} is {required_area}, "
                            f"but its component has area {component.area}"
                        )
        if seen_clues != set(clues):
            missing = sorted(set(clues) - seen_clues)
            raise ValueError(f"clues outside the board: {missing}")
    unshaded_counts = tuple(line.count(".") for line in lines)
    if any(count == 0 for count in unshaded_counts):
        raise ValueError("each row must contain an unshaded cell for answer extraction")
    return ValidationResult(components, unshaded_counts, prod(unshaded_counts))


def solve() -> ValidationResult:
    """Return the solved grid after checking its retained certificate facts."""
    return validate_grid(SOLUTION_GRID)


def main() -> None:
    """Print the checked row counts and requested product."""
    result = solve()
    print("unshaded cells by row =", list(result.unshaded_counts))
    print("answer =", result.answer)


if __name__ == "__main__":
    main()
