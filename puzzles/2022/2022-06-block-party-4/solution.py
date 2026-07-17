"""Exact constraint solver for the 10-by-10 Block Party 4 grid."""

from __future__ import annotations

from math import prod

SIZE = 10
# A 1 denotes an open boundary; a 0 denotes a thick region boundary.
VERTICAL_OPEN = (
    (0, 1, 1, 0, 1, 1, 1, 1, 1), (1, 0, 1, 1, 0, 0, 1, 0, 1),
    (1, 0, 1, 0, 1, 0, 0, 0, 1), (1, 0, 0, 0, 0, 1, 1, 0, 1),
    (0, 1, 0, 1, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 0, 1, 0, 1),
    (0, 0, 0, 1, 1, 0, 0, 1, 1), (1, 0, 0, 0, 0, 0, 0, 1, 0),
    (1, 1, 0, 1, 0, 1, 0, 1, 0), (1, 1, 1, 0, 1, 0, 1, 1, 1),
)
HORIZONTAL_OPEN = (
    (1, 0, 1, 1, 0, 1, 0, 0, 1, 1), (1, 1, 0, 0, 0, 0, 0, 1, 0, 0),
    (1, 1, 0, 1, 0, 0, 1, 0, 1, 1), (1, 0, 1, 0, 1, 0, 0, 1, 0, 1),
    (1, 0, 1, 0, 0, 1, 0, 0, 0, 1), (1, 0, 0, 1, 0, 0, 1, 0, 0, 0),
    (0, 1, 1, 0, 1, 0, 0, 0, 0, 0), (1, 1, 0, 1, 0, 0, 1, 1, 1, 1),
    (1, 1, 1, 0, 1, 0, 1, 0, 0, 1),
)
GIVENS = {1: 3, 5: 7, 13: 4, 28: 2, 33: 1, 40: 6, 42: 1, 57: 3, 59: 6, 66: 2, 71: 2, 86: 6, 94: 5, 98: 2}


def regions() -> tuple[tuple[int, ...], ...]:
    """Build regions from the open-boundary representation of the published grid."""
    labels = [-1] * (SIZE * SIZE)
    output: list[tuple[int, ...]] = []
    for start in range(SIZE * SIZE):
        if labels[start] != -1:
            continue
        labels[start] = len(output)
        component = [start]
        for cell in component:
            row, column = divmod(cell, SIZE)
            candidates = []
            if row and HORIZONTAL_OPEN[row - 1][column]: candidates.append(cell - SIZE)
            if row < SIZE - 1 and HORIZONTAL_OPEN[row][column]: candidates.append(cell + SIZE)
            if column and VERTICAL_OPEN[row][column - 1]: candidates.append(cell - 1)
            if column < SIZE - 1 and VERTICAL_OPEN[row][column]: candidates.append(cell + 1)
            for neighbor in candidates:
                if labels[neighbor] == -1:
                    labels[neighbor] = labels[start]
                    component.append(neighbor)
        output.append(tuple(component))
    return tuple(output)


def solve() -> tuple[tuple[int, ...], ...]:
    """Return the uniquely constrained grid using region and distance propagation."""
    region_cells = regions()
    cell_region = {cell: index for index, cells in enumerate(region_cells) for cell in cells}
    region_sizes = [len(cells) for cells in region_cells]
    distances = [[abs(i // SIZE - j // SIZE) + abs(i % SIZE - j % SIZE) for j in range(SIZE * SIZE)] for i in range(SIZE * SIZE)]
    at_distance = [[tuple(j for j in range(SIZE * SIZE) if i != j and distances[i][j] == value) for value in range(SIZE + 1)] for i in range(SIZE * SIZE)]
    values = [0] * (SIZE * SIZE)
    for cell, value in GIVENS.items(): values[cell] = value

    def domain(cell: int) -> tuple[int, ...]:
        used = {values[other] for other in region_cells[cell_region[cell]] if values[other]}
        return tuple(value for value in range(1, region_sizes[cell_region[cell]] + 1) if value not in used)

    def has_support(cell: int, value: int) -> bool:
        return any(values[other] == value or (not values[other] and value in domain(other)) for other in at_distance[cell][value])

    def candidate_ok(cell: int, value: int) -> bool:
        return all(other == cell or placed != value or distances[cell][other] >= value for other, placed in enumerate(values)) and has_support(cell, value)

    def all_placed_supported() -> bool:
        return all(not value or has_support(cell, value) for cell, value in enumerate(values))

    def search() -> bool:
        best_cell = -1
        options: tuple[int, ...] | None = None
        for cell, placed in enumerate(values):
            if placed:
                continue
            choices = tuple(value for value in domain(cell) if candidate_ok(cell, value))
            if not choices:
                return False
            if options is None or len(choices) < len(options):
                best_cell, options = cell, choices
        if options is None:
            return True
        for value in options:
            values[best_cell] = value
            if all_placed_supported() and search():
                return True
            values[best_cell] = 0
        return False

    if not search():
        raise RuntimeError("the encoded puzzle has no solution")
    return tuple(tuple(values[row * SIZE:(row + 1) * SIZE]) for row in range(SIZE))


def answer(grid: tuple[tuple[int, ...], ...]) -> int:
    """Compute the required sum of row products."""
    return sum(prod(row) for row in grid)


def main() -> None:
    """Print the solved grid and its requested final value."""
    grid = solve()
    print(*grid, sep="\n")
    print(f"answer = {answer(grid)}")


if __name__ == "__main__":
    main()
