"""Solve and verify the four altered Hashi fields in The Marshy Mess."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import comb


@dataclass(frozen=True)
class Island:
    """An island at a grid coordinate with its displayed degree."""

    row: int
    column: int
    clue: int


@dataclass(frozen=True)
class HashiSolution:
    """A uniquely repaired field and its bridge multiplicities."""

    wrong_island: int
    corrected_clue: int
    bridges: tuple[int, ...]


Field = tuple[Island, ...]
Edge = tuple[int, int]


def _field(*values: tuple[int, int, int]) -> Field:
    return tuple(Island(*value) for value in values)


# Coordinates are a text-only transcription of the four official diagrams.
FIELDS = (
    _field(
        (0, 0, 4), (0, 6, 5), (0, 8, 3), (0, 14, 4), (0, 16, 1),
        (2, 8, 2),
        (4, 0, 6), (4, 2, 2), (4, 6, 5), (4, 8, 5), (4, 12, 4),
        (6, 2, 3), (6, 14, 6), (6, 16, 4),
        (8, 2, 6), (8, 6, 3),
        (10, 0, 2), (10, 8, 4), (10, 12, 4),
        (12, 2, 3), (12, 14, 5), (12, 16, 4),
    ),
    _field(
        (0, 0, 4), (0, 2, 4), (0, 4, 4), (0, 10, 5), (0, 14, 2),
        (0, 16, 1),
        (2, 2, 4), (2, 12, 1),
        (4, 0, 3), (4, 2, 2), (4, 4, 4), (4, 8, 4), (4, 10, 4),
        (4, 14, 5), (4, 16, 3),
        (6, 0, 5), (6, 2, 4), (6, 4, 4), (6, 6, 3), (6, 10, 5),
        (6, 12, 1),
        (8, 10, 6), (8, 12, 4), (8, 14, 5), (8, 16, 4),
        (10, 0, 6), (10, 2, 6),
        (12, 0, 3), (12, 2, 4), (12, 4, 5), (12, 8, 2),
        (12, 10, 4), (12, 12, 2), (12, 14, 2), (12, 16, 4),
    ),
    _field(
        (0, 0, 4), (0, 2, 4), (0, 4, 2), (0, 8, 2), (0, 10, 4),
        (0, 14, 4), (0, 16, 2),
        (2, 2, 4), (2, 10, 4), (2, 16, 1),
        (4, 0, 4), (4, 2, 7), (4, 4, 6), (4, 6, 4), (4, 14, 5),
        (4, 16, 4),
        (6, 4, 5), (6, 14, 4),
        (8, 6, 4), (8, 8, 5), (8, 10, 7), (8, 12, 2), (8, 14, 2),
        (8, 16, 2),
        (10, 0, 3), (10, 2, 4), (10, 10, 4),
        (12, 0, 1), (12, 4, 3), (12, 7, 1), (12, 10, 4),
        (12, 14, 4), (12, 16, 2),
    ),
    _field(
        (0, 0, 4), (0, 2, 2), (0, 4, 3), (0, 6, 4), (0, 10, 5),
        (0, 12, 5), (0, 16, 4),
        (2, 6, 5), (2, 10, 6),
        (4, 0, 4), (4, 2, 4), (4, 12, 6), (4, 16, 4),
        (6, 6, 4), (6, 10, 4), (6, 14, 4), (6, 16, 2),
        (8, 0, 3), (8, 2, 4), (8, 4, 6), (8, 8, 4),
        (10, 10, 4), (10, 12, 4), (10, 14, 7), (10, 16, 3),
        (12, 0, 2), (12, 4, 3), (12, 8, 2), (12, 14, 4),
        (12, 16, 3),
    ),
)

# Reading the block letters formed by doubled bridges.
DOUBLE_BRIDGE_MESSAGES = ("PROB", "NO ACES", "GIVEN", "SHAPE")


@lru_cache(maxsize=None)
def build_graph(
    field: Field,
) -> tuple[tuple[Edge, ...], tuple[frozenset[int], ...], tuple[tuple[int, ...], ...]]:
    """Build visible-neighbor edges, crossing sets, and incident-edge lists."""
    coordinates = tuple((island.row, island.column) for island in field)
    edges: list[Edge] = []
    for start, (row, column) in enumerate(coordinates):
        right = [
            (other_column, other)
            for other, (other_row, other_column) in enumerate(coordinates)
            if other_row == row and other_column > column
        ]
        down = [
            (other_row, other)
            for other, (other_row, other_column) in enumerate(coordinates)
            if other_column == column and other_row > row
        ]
        if right:
            edges.append((start, min(right)[1]))
        if down:
            edges.append((start, min(down)[1]))

    crossings: list[set[int]] = [set() for _ in edges]
    for first, (a, b) in enumerate(edges):
        row_a, column_a = coordinates[a]
        row_b, column_b = coordinates[b]
        first_horizontal = row_a == row_b
        for second, (c, d) in enumerate(edges[:first]):
            row_c, column_c = coordinates[c]
            row_d, column_d = coordinates[d]
            second_horizontal = row_c == row_d
            if first_horizontal == second_horizontal:
                continue
            if first_horizontal:
                intersects = (
                    min(column_a, column_b) < column_c < max(column_a, column_b)
                    and min(row_c, row_d) < row_a < max(row_c, row_d)
                )
            else:
                intersects = (
                    min(column_c, column_d) < column_a < max(column_c, column_d)
                    and min(row_a, row_b) < row_c < max(row_a, row_b)
                )
            if intersects:
                crossings[first].add(second)
                crossings[second].add(first)

    incident: list[list[int]] = [[] for _ in field]
    for edge_index, (start, end) in enumerate(edges):
        incident[start].append(edge_index)
        incident[end].append(edge_index)
    return (
        tuple(edges),
        tuple(frozenset(values) for values in crossings),
        tuple(tuple(values) for values in incident),
    )


def _solve_targets(
    field: Field, targets: tuple[int, ...], limit: int = 2
) -> tuple[tuple[int, ...], ...]:
    """Find up to ``limit`` connected, noncrossing Hashi solutions."""
    edges, crossings, incident = build_graph(field)
    values = [-1] * len(edges)
    solutions: list[tuple[int, ...]] = []

    def domain(edge_index: int) -> set[int]:
        if values[edge_index] >= 0:
            return {values[edge_index]}
        possible = {0, 1, 2}
        if any(values[other] > 0 for other in crossings[edge_index]):
            possible = {0}
        for island_index in edges[edge_index]:
            assigned = sum(
                values[other]
                for other in incident[island_index]
                if values[other] >= 0
            )
            unassigned_others = sum(
                values[other] < 0 and other != edge_index
                for other in incident[island_index]
            )
            possible = {
                value
                for value in possible
                if 0
                <= targets[island_index] - assigned - value
                <= 2 * unassigned_others
            }
        return possible

    def connected() -> bool:
        seen = {0}
        stack = [0]
        while stack:
            island_index = stack.pop()
            for edge_index in incident[island_index]:
                if values[edge_index] <= 0:
                    continue
                start, end = edges[edge_index]
                neighbor = end if start == island_index else start
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        return len(seen) == len(field)

    def search() -> None:
        if len(solutions) >= limit:
            return
        for island_index, target in enumerate(targets):
            assigned = sum(
                values[edge_index]
                for edge_index in incident[island_index]
                if values[edge_index] >= 0
            )
            unassigned = sum(
                values[edge_index] < 0 for edge_index in incident[island_index]
            )
            if not assigned <= target <= assigned + 2 * unassigned:
                return

        choices: list[tuple[int, int, set[int]]] = []
        for edge_index, value in enumerate(values):
            if value >= 0:
                continue
            possible = domain(edge_index)
            if not possible:
                return
            choices.append((len(possible), edge_index, possible))
        if not choices:
            if connected():
                solutions.append(tuple(values))
            return

        _, edge_index, possible = min(choices)
        for value in sorted(possible, reverse=True):
            values[edge_index] = value
            search()
            values[edge_index] = -1

    search()
    return tuple(solutions)


@lru_cache(maxsize=None)
def solve_field(field: Field) -> HashiSolution:
    """Locate the single wrong clue and return the unique repaired solution."""
    _, _, incident = build_graph(field)
    candidates: list[HashiSolution] = []
    displayed = tuple(island.clue for island in field)
    for wrong_island, island in enumerate(field):
        maximum = 2 * len(incident[wrong_island])
        for corrected in range(1, maximum + 1):
            if corrected == island.clue:
                continue
            targets = list(displayed)
            targets[wrong_island] = corrected
            solutions = _solve_targets(field, tuple(targets))
            if solutions:
                if len(solutions) != 1:
                    raise ValueError("a repaired field has multiple solutions")
                candidates.append(
                    HashiSolution(wrong_island, corrected, solutions[0])
                )
    if len(candidates) != 1:
        raise ValueError(f"expected one repair, found {len(candidates)}")
    return candidates[0]


def corrected_shape() -> tuple[int, ...]:
    """Return the four corrected clues in diagram order."""
    return tuple(solve_field(field).corrected_clue for field in FIELDS)


def render_double_bridges(field: Field, solution: HashiSolution) -> str:
    """Render doubled spans as a small monospaced bitmap for visual reading."""
    edges, _, _ = build_graph(field)
    height = max(island.row for island in field) + 1
    width = max(island.column for island in field) + 1
    canvas = [[" " for _ in range(width)] for _ in range(height)]
    for multiplicity, (start, end) in zip(solution.bridges, edges):
        if multiplicity != 2:
            continue
        first, second = field[start], field[end]
        if first.row == second.row:
            for column in range(
                min(first.column, second.column),
                max(first.column, second.column) + 1,
            ):
                canvas[first.row][column] = "#"
        else:
            for row in range(
                min(first.row, second.row), max(first.row, second.row) + 1
            ):
                canvas[row][first.column] = "#"
    return "\n".join("".join(row).rstrip() for row in canvas).rstrip()


def no_ace_probability(shape: tuple[int, ...]) -> Fraction:
    """Return P(no aces | specified suit counts) by suit independence."""
    if len(shape) != 4 or sum(shape) != 13 or any(not 0 <= count <= 13 for count in shape):
        raise ValueError("a bridge shape must contain four nonnegative counts summing to 13")
    probability = Fraction(1)
    for count in shape:
        probability *= Fraction(13 - count, 13)
    return probability


def no_ace_probability_by_counting(shape: tuple[int, ...]) -> Fraction:
    """Independently count ace-free and unrestricted hands of a fixed shape."""
    if len(shape) != 4 or sum(shape) != 13 or any(not 0 <= count <= 13 for count in shape):
        raise ValueError("a bridge shape must contain four nonnegative counts summing to 13")
    favorable = 1
    total = 1
    for count in shape:
        favorable *= comb(12, count)
        total *= comb(13, count)
    return Fraction(favorable, total)


def solve() -> Fraction:
    """Return the requested exact conditional probability."""
    shape = corrected_shape()
    first = no_ace_probability(shape)
    second = no_ace_probability_by_counting(shape)
    if first != second:
        raise ValueError("independent probability methods disagree")
    return first


def main() -> None:
    """Print repairs, double-bridge lettering, and the final probability."""
    for index, field in enumerate(FIELDS, start=1):
        solution = solve_field(field)
        island = field[solution.wrong_island]
        print(
            f"field {index}: ({island.row}, {island.column}) "
            f"{island.clue}->{solution.corrected_clue}"
        )
        print(render_double_bridges(field, solution))
    probability = solve()
    print(f"shape = {corrected_shape()}")
    print(f"answer = {probability} = {float(probability):.7f}")


if __name__ == "__main__":
    main()
