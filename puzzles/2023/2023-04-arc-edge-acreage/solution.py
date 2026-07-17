"""Count exact-area quarter-circle loops for Arc-edge Acreage."""

from __future__ import annotations

from collections import Counter, deque
from itertools import combinations
from math import comb

Point = tuple[int, int]
Edge = tuple[Point, Point]

GRID_SIZE = 7


def diamond_centers(parity: int) -> tuple[Point, ...]:
    """Return the 18 diamond-face centers of one diagonal-grid parity."""
    if parity not in (0, 1):
        raise ValueError("parity must be zero or one")
    return tuple(
        (column, row)
        for column in range(1, GRID_SIZE)
        for row in range(1, GRID_SIZE)
        if (column + row) % 2 == parity
    )


def normalized_edge(first: Point, second: Point) -> Edge:
    """Return an undirected diagonal edge in a canonical order."""
    return tuple(sorted((first, second)))  # type: ignore[return-value]


def diamond_edges(center: Point) -> tuple[Edge, ...]:
    """Return the four diagonal sides of the area-two diamond at ``center``."""
    column, row = center
    vertices = (
        (column - 1, row),
        (column, row + 1),
        (column + 1, row),
        (column, row - 1),
    )
    return tuple(
        normalized_edge(start, end)
        for start, end in zip(vertices, vertices[1:] + vertices[:1])
    )


def boundary_edges(cells: set[Point]) -> tuple[Edge, ...]:
    """Return edges used by exactly one diamond in a cell set."""
    multiplicities: Counter[Edge] = Counter()
    for center in cells:
        multiplicities.update(diamond_edges(center))
    return tuple(edge for edge, count in multiplicities.items() if count == 1)


def is_single_cycle(edges: tuple[Edge, ...]) -> bool:
    """Check that boundary edges form one degree-two connected component."""
    if not edges:
        return False
    adjacency: dict[Point, list[Point]] = {}
    for first, second in edges:
        adjacency.setdefault(first, []).append(second)
        adjacency.setdefault(second, []).append(first)
    if any(len(neighbors) != 2 for neighbors in adjacency.values()):
        return False
    seen = {next(iter(adjacency))}
    queue = deque(seen)
    while queue:
        current = queue.popleft()
        for neighbor in adjacency[current]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return len(seen) == len(adjacency)


def base_shape_distribution() -> Counter[int]:
    """Count valid 16-diamond diagonal regions by boundary length.

    A rational area of 32 requires sixteen area-two diamonds. Each parity has
    eighteen available diamonds, hence exactly two are omitted. A valid simple
    curve requires the residual boundary to be one cycle.
    """
    distribution: Counter[int] = Counter()
    for parity in (0, 1):
        all_cells = set(diamond_centers(parity))
        for removed in combinations(all_cells, 2):
            boundary = boundary_edges(all_cells - set(removed))
            if is_single_cycle(boundary):
                distribution[len(boundary)] += 1
    return distribution


def curved_arrangements_for_perimeter(perimeter: int) -> int:
    """Count π-cancelling inward/outward choices on one straight boundary."""
    if perimeter < 0 or perimeter % 2:
        raise ValueError("a relevant perimeter must be nonnegative and even")
    return comb(perimeter, perimeter // 2)


def solve() -> int:
    """Return the number of simple quarter-circle loops with area exactly 32."""
    distribution = base_shape_distribution()
    return sum(
        count * curved_arrangements_for_perimeter(perimeter)
        for perimeter, count in distribution.items()
    )


def main() -> None:
    """Print the independently enumerated base shapes and final count."""
    distribution = base_shape_distribution()
    print(f"base perimeter distribution = {dict(sorted(distribution.items()))}")
    print(f"answer = {solve()}")


if __name__ == "__main__":
    main()
