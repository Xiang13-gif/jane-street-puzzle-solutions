"""Exhaustively verify the minimum gap between 17 edge-joined pentagons."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from functools import lru_cache
from math import cos, inf, pi, sin, sqrt, tan

Ring = tuple[int, int, int, int]
State = tuple[Ring, int]
Point = complex
Polygon = tuple[Point, ...]

GEOMETRY_TOLERANCE = 1e-10
ORIGIN: State = ((0, 0, 0, 0), 0)
TARGET: State = ((3, 2, -6, 5), 0)


def multiply_by_zeta(value: Ring) -> Ring:
    """Multiply by ζ using ζ⁴ = ζ³ - ζ² + ζ - 1."""
    a0, a1, a2, a3 = value
    return -a3, a0 + a3, a1 - a3, a2 + a3


def _zeta_powers() -> tuple[Ring, ...]:
    powers = [(1, 0, 0, 0)]
    for _ in range(9):
        powers.append(multiply_by_zeta(powers[-1]))
    return tuple(powers)


ZETA_POWERS = _zeta_powers()
ZETA = complex(cos(pi / 5), sin(pi / 5))
COMPLEX_BASIS = tuple(ZETA**power for power in range(4))
CENTER_STEP = 1 / tan(pi / 5)
CIRCUMRADIUS = 1 / (2 * sin(pi / 5))


def add_ring(left: Ring, right: Ring) -> Ring:
    """Add two exact cyclotomic coordinate tuples."""
    return tuple(a + b for a, b in zip(left, right))  # type: ignore[return-value]


def neighbors(state: State) -> tuple[State, ...]:
    """Return the five pentagons obtained by reflecting across one side."""
    position, parity = state
    return tuple(
        (
            add_ring(position, ZETA_POWERS[(2 * side + 1 + parity) % 10]),
            1 - parity,
        )
        for side in range(5)
    )


@lru_cache(maxsize=None)
def reachable_states(max_edges: int) -> dict[State, int]:
    """Breadth-first enumerate exact relative placements within ``max_edges``."""
    if max_edges < 0:
        raise ValueError("max_edges must be nonnegative")
    distances = {ORIGIN: 0}
    queue = deque([ORIGIN])
    while queue:
        state = queue.popleft()
        distance = distances[state]
        if distance == max_edges:
            continue
        for neighbor in neighbors(state):
            if neighbor not in distances:
                distances[neighbor] = distance + 1
                queue.append(neighbor)
    return distances


def center(state: State) -> Point:
    """Convert an exact placement state to its numerical center."""
    position, _ = state
    return CENTER_STEP * sum(
        coefficient * basis
        for coefficient, basis in zip(position, COMPLEX_BASIS)
    )


@lru_cache(maxsize=None)
def polygon(state: State) -> Polygon:
    """Return the five vertices of a unit-side regular pentagon."""
    position, parity = state
    midpoint = center((position, parity))
    angle = parity * pi / 5
    return tuple(
        midpoint
        + CIRCUMRADIUS
        * complex(cos(angle + 2 * pi * vertex / 5), sin(angle + 2 * pi * vertex / 5))
        for vertex in range(5)
    )


def interiors_overlap(first: Polygon, second: Polygon) -> bool:
    """Use the separating-axis theorem to test strict interior overlap."""
    for source in (first, second):
        for index, start in enumerate(source):
            edge = source[(index + 1) % len(source)] - start
            axis = complex(-edge.imag, edge.real)
            first_projection = tuple(
                point.real * axis.real + point.imag * axis.imag for point in first
            )
            second_projection = tuple(
                point.real * axis.real + point.imag * axis.imag for point in second
            )
            if (
                max(first_projection)
                <= min(second_projection) + GEOMETRY_TOLERANCE
                or max(second_projection)
                <= min(first_projection) + GEOMETRY_TOLERANCE
            ):
                return False
    return True


def point_segment_distance(point: Point, start: Point, end: Point) -> float:
    """Return the Euclidean distance from a point to a closed segment."""
    direction = end - start
    parameter = (
        (point - start).real * direction.real
        + (point - start).imag * direction.imag
    ) / (direction.real**2 + direction.imag**2)
    parameter = max(0.0, min(1.0, parameter))
    return abs(point - (start + parameter * direction))


def polygon_distance(first: Polygon, second: Polygon) -> float:
    """Return boundary distance for two polygons with disjoint interiors."""
    if interiors_overlap(first, second):
        raise ValueError("distance requested for overlapping pentagons")
    distances = []
    for source, target in ((first, second), (second, first)):
        for point in source:
            for index, start in enumerate(target):
                distances.append(
                    point_segment_distance(
                        point, start, target[(index + 1) % len(target)]
                    )
                )
    return min(distances)


@dataclass(frozen=True)
class SearchResult:
    """Summary of the exhaustive relative-placement lower-bound search."""

    gap: float
    graph_distance: int
    state: State
    states_examined: int
    next_distinct_gap: float


@lru_cache(maxsize=None)
def enumerated_minimum(max_tiles: int) -> SearchResult:
    """Find the least positive nonoverlap gap reachable with ``max_tiles``."""
    if max_tiles < 2:
        raise ValueError("at least two pentagons are required")
    placements = reachable_states(max_tiles - 1)
    origin_polygon = polygon(ORIGIN)
    records: list[tuple[float, int, State]] = []
    for state, graph_distance in placements.items():
        if state == ORIGIN:
            continue
        candidate = polygon(state)
        if interiors_overlap(origin_polygon, candidate):
            continue
        gap = polygon_distance(origin_polygon, candidate)
        if gap > GEOMETRY_TOLERANCE:
            records.append((gap, graph_distance, state))
    if not records:
        raise ValueError("no positive gap was found")
    records.sort()
    best_gap, best_distance, best_state = records[0]
    next_gap = next(
        (
            gap
            for gap, _, _ in records
            if gap > best_gap + GEOMETRY_TOLERANCE
        ),
        inf,
    )
    return SearchResult(
        best_gap,
        best_distance,
        best_state,
        len(placements),
        next_gap,
    )


# A collision-free 16-edge path from ORIGIN to TARGET. It is a complete
# 17-pentagon polyform witness, expressed without reproducing official artwork.
WITNESS: tuple[State, ...] = (
    ((0, 0, 0, 0), 0),
    ((0, 0, 0, 1), 1),
    ((-1, 1, -1, 2), 0),
    ((-1, 1, -2, 2), 1),
    ((-1, 0, -2, 2), 0),
    ((-1, 0, -3, 2), 1),
    ((0, 0, -3, 2), 0),
    ((0, 0, -4, 2), 1),
    ((1, 0, -4, 2), 0),
    ((1, 0, -5, 2), 1),
    ((2, 0, -5, 2), 0),
    ((2, 1, -5, 2), 1),
    ((3, 1, -5, 2), 0),
    ((3, 1, -5, 3), 1),
    ((4, 1, -5, 3), 0),
    ((4, 1, -5, 4), 1),
    ((3, 2, -6, 5), 0),
)


def validate_witness() -> float:
    """Validate connectivity, nonoverlap, and minimum gap of the witness."""
    if len(WITNESS) != 17 or len(set(WITNESS)) != 17:
        raise ValueError("witness must contain 17 distinct pentagons")
    for current, following in zip(WITNESS, WITNESS[1:]):
        if following not in neighbors(current):
            raise ValueError("consecutive witness pentagons do not share a side")

    minimum = inf
    for first_index, first_state in enumerate(WITNESS):
        first_polygon = polygon(first_state)
        for second_state in WITNESS[first_index + 1 :]:
            second_polygon = polygon(second_state)
            if interiors_overlap(first_polygon, second_polygon):
                raise ValueError("witness pentagons overlap in their interiors")
            gap = polygon_distance(first_polygon, second_polygon)
            if gap > GEOMETRY_TOLERANCE:
                minimum = min(minimum, gap)
    return minimum


def exact_gap() -> float:
    """Evaluate the independently derived exact radical for the minimum."""
    return sqrt((65 - 29 * sqrt(5)) / 8)


@lru_cache(maxsize=None)
def solve() -> float:
    """Prove the lower bound by enumeration and match it with the witness."""
    lower_bound = enumerated_minimum(17).gap
    witness_gap = validate_witness()
    exact = exact_gap()
    if not (
        abs(lower_bound - witness_gap) < GEOMETRY_TOLERANCE
        and abs(lower_bound - exact) < GEOMETRY_TOLERANCE
    ):
        raise ValueError("lower bound, witness, and exact expression disagree")
    return exact


def main() -> None:
    """Print exhaustive-search evidence and the final rounded answer."""
    result = enumerated_minimum(17)
    print(f"states examined = {result.states_examined}")
    print(f"minimizing graph distance = {result.graph_distance}")
    print(f"next distinct gap = {result.next_distinct_gap:.10f}")
    print(f"witness pentagons = {len(WITNESS)}")
    print(f"answer = {solve():.10f} (rounded: {solve():.7f})")


if __name__ == "__main__":
    main()
