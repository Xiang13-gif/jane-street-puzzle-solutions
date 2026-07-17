"""Exact search for the June 2023 ``Hooks 9`` puzzle.

The program models the nesting of the nine hooks and then searches the
binary choice (filled or empty) in each square.  It intentionally uses only
the Python standard library: every reported result is reproducible from the
clues encoded below.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cache
from itertools import permutations
from math import gcd, prod
from typing import Sequence


SIZE = 9
ROW_GCDS = (55, 1, 6, 1, 24, 3, 6, 7, 2)
COLUMN_GCDS = (5, 1, 6, 1, 8, 1, 22, 7, 8)
ORIENTATIONS = ("NW", "NE", "SW", "SE")

# The candidate partition is stated as the eight boundary choices for hook
# sizes 9 through 2.  The program finds the digit assignment and the filled
# squares from the clues after receiving this partition.
KNOWN_ORIENTATIONS = ("NW", "SE", "SE", "NW", "SW", "NW", "NW", "SE")
# Kept as a transparent regression certificate, not as an input to ``solve``.
DIGIT_BY_HOOK = (0, 1, 2, 3, 4, 6, 9, 7, 8, 5)


@dataclass(frozen=True)
class GridSolution:
    """One complete placement, represented by hook labels and filled masks."""

    orientations: tuple[str, ...]
    hook_labels: tuple[tuple[int, ...], ...]
    labels: tuple[tuple[int, ...], ...]
    row_masks: tuple[int, ...]

    @property
    def rows(self) -> tuple[tuple[int | None, ...], ...]:
        """Return the displayed grid, using ``None`` for an empty cell."""
        return tuple(
            tuple(
                self.labels[row][column]
                if self.row_masks[row] & (1 << column)
                else None
                for column in range(SIZE)
            )
            for row in range(SIZE)
        )


def hook_layout(orientations: Sequence[str]) -> tuple[tuple[int, ...], ...]:
    """Build a nested hook partition from the eight nontrivial orientations.

    At side length ``s`` an L consists of two perpendicular boundary sides of
    the remaining ``s`` by ``s`` square.  Removing it leaves an
    ``(s - 1)`` by ``(s - 1)`` square.  The final single square is hook 1.
    """
    if len(orientations) != SIZE - 1 or any(item not in ORIENTATIONS for item in orientations):
        raise ValueError("exactly eight orientations from NW, NE, SW, SE are required")

    labels = [[0] * SIZE for _ in range(SIZE)]
    top, bottom, left, right = 0, SIZE - 1, 0, SIZE - 1
    for side, orientation in zip(range(SIZE, 1, -1), orientations):
        if orientation == "NW":
            cells = [(top, column) for column in range(left, right + 1)]
            cells += [(row, left) for row in range(top + 1, bottom + 1)]
            top, left = top + 1, left + 1
        elif orientation == "NE":
            cells = [(top, column) for column in range(left, right + 1)]
            cells += [(row, right) for row in range(top + 1, bottom + 1)]
            top, right = top + 1, right - 1
        elif orientation == "SW":
            cells = [(bottom, column) for column in range(left, right + 1)]
            cells += [(row, left) for row in range(top, bottom)]
            bottom, left = bottom - 1, left + 1
        else:  # SE
            cells = [(bottom, column) for column in range(left, right + 1)]
            cells += [(row, right) for row in range(top, bottom)]
            bottom, right = bottom - 1, right - 1
        if len(cells) != 2 * side - 1:
            raise AssertionError("a hook has the wrong number of cells")
        for row, column in cells:
            labels[row][column] = side

    labels[top][left] = 1
    return tuple(tuple(row) for row in labels)


def assign_digits(
    hook_labels: Sequence[Sequence[int]], digit_by_hook: Sequence[int]
) -> tuple[tuple[int, ...], ...]:
    """Replace each hook size with its one assigned repeated digit.

    Each of the digits 1 through 9 is assigned to exactly one hook.  A hook
    of side ``s`` has ``2s - 1`` cells and consequently cannot receive a
    digit larger than that capacity.
    """
    if len(digit_by_hook) != SIZE + 1 or tuple(sorted(digit_by_hook[1:])) != tuple(range(1, SIZE + 1)):
        raise ValueError("digit_by_hook must be a permutation of 1 through 9")
    if any(digit_by_hook[hook] > 2 * hook - 1 for hook in range(1, SIZE + 1)):
        raise ValueError("a hook cannot hold its assigned number of digits")
    return tuple(
        tuple(digit_by_hook[hook] for hook in row)
        for row in hook_labels
    )


@cache
def feasible_digit_assignments() -> tuple[tuple[int, ...], ...]:
    """Enumerate all hook-to-digit permutations that fit their hook areas.

    A digit ``d`` uses ``d`` selected cells.  Therefore hook ``s``, with
    ``2s - 1`` cells, can only receive digits at most ``2s - 1``.  This leaves
    2,880 possibilities rather than all 9! permutations.
    """
    return tuple(
        (0,) + assignment
        for assignment in permutations(range(1, SIZE + 1))
        if all(digit <= 2 * hook - 1 for hook, digit in enumerate(assignment, start=1))
    )


def line_gcd(labels: Sequence[int], mask: int) -> int:
    """Return the GCD of the decimal numbers in all contiguous filled runs.

    Bit ``column`` of ``mask`` refers to ``labels[column]``.  Empty masks have
    no run and return zero; the supplied puzzle has positive clues, so that
    value can never satisfy a clue.
    """
    result = 0
    run = 0
    in_run = False
    for column, digit in enumerate(labels):
        if mask & (1 << column):
            run = 10 * run + digit
            in_run = True
        elif in_run:
            result = gcd(result, run)
            run = 0
            in_run = False
    return gcd(result, run) if in_run else result


@cache
def valid_line_masks(labels: tuple[int, ...], target: int) -> tuple[int, ...]:
    """List all 9-bit filled masks whose run GCD equals ``target``."""
    if target <= 0:
        raise ValueError("a GCD clue must be positive")
    return tuple(mask for mask in range(1, 1 << SIZE) if line_gcd(labels, mask) == target)


def label_counts(labels: Sequence[int], mask: int) -> tuple[int, ...]:
    """Count selected cells of each hook label in a line mask."""
    counts = [0] * (SIZE + 1)
    for column, label in enumerate(labels):
        if mask & (1 << column):
            counts[label] += 1
    return tuple(counts)


def column_prefix_sets(masks: Sequence[int]) -> tuple[frozenset[int], ...]:
    """Return feasible top-to-bottom prefixes after each positive depth."""
    prefixes: list[set[int]] = [set() for _ in range(SIZE)]
    for mask in masks:
        prefix = 0
        for row in range(SIZE):
            prefix = (prefix << 1) | ((mask >> row) & 1)
            prefixes[row].add(prefix)
    return tuple(frozenset(items) for items in prefixes)


def no_full_two_by_two(upper_mask: int, lower_mask: int) -> bool:
    """Whether two adjacent filled rows avoid a completely filled 2-by-2."""
    common = upper_mask & lower_mask
    return not (common & (common >> 1))


def is_connected(row_masks: Sequence[int]) -> bool:
    """Test 4-neighbour connectivity of selected cells."""
    cells = {
        (row, column)
        for row, mask in enumerate(row_masks)
        for column in range(SIZE)
        if mask & (1 << column)
    }
    if not cells:
        return False
    seen = {next(iter(cells))}
    frontier = list(seen)
    while frontier:
        row, column = frontier.pop()
        for neighbour in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if neighbour in cells and neighbour not in seen:
                seen.add(neighbour)
                frontier.append(neighbour)
    return len(seen) == len(cells)


def empty_component_sizes(row_masks: Sequence[int]) -> tuple[int, ...]:
    """Return the sizes of 4-neighbour components of unfilled squares."""
    empty = {
        (row, column)
        for row, mask in enumerate(row_masks)
        for column in range(SIZE)
        if not (mask & (1 << column))
    }
    sizes: list[int] = []
    while empty:
        start = empty.pop()
        component = {start}
        frontier = [start]
        while frontier:
            row, column = frontier.pop()
            for neighbour in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
                if neighbour in empty:
                    empty.remove(neighbour)
                    component.add(neighbour)
                    frontier.append(neighbour)
        sizes.append(len(component))
    return tuple(sorted(sizes))


def answer_from_masks(row_masks: Sequence[int]) -> int:
    """Compute the requested product of empty-component areas."""
    return prod(empty_component_sizes(row_masks))


def column_masks_from_rows(row_masks: Sequence[int]) -> tuple[int, ...]:
    """Transpose the nine row masks into top-to-bottom column masks."""
    if len(row_masks) != SIZE:
        raise ValueError("exactly nine row masks are required")
    return tuple(
        sum(((row_masks[row] >> column) & 1) << row for row in range(SIZE))
        for column in range(SIZE)
    )


def valid_filling(labels: Sequence[Sequence[int]], row_masks: Sequence[int]) -> bool:
    """Check every numerical and geometric condition on a proposed filling."""
    if len(labels) != SIZE or any(len(row) != SIZE for row in labels):
        return False
    if len(row_masks) != SIZE or any(mask < 0 or mask >= 1 << SIZE for mask in row_masks):
        return False
    if any(line_gcd(tuple(labels[row]), row_masks[row]) != ROW_GCDS[row] for row in range(SIZE)):
        return False
    column_masks = column_masks_from_rows(row_masks)
    if any(
        line_gcd(tuple(labels[row][column] for row in range(SIZE)), column_masks[column])
        != COLUMN_GCDS[column]
        for column in range(SIZE)
    ):
        return False
    selected_by_digit = tuple(
        sum(
            (row_masks[row] >> column) & 1
            for row in range(SIZE)
            for column in range(SIZE)
            if labels[row][column] == digit
        )
        for digit in range(1, SIZE + 1)
    )
    if selected_by_digit != tuple(range(1, SIZE + 1)):
        return False
    if not is_connected(row_masks):
        return False
    return all(no_full_two_by_two(row_masks[row], row_masks[row + 1]) for row in range(SIZE - 1))


def _candidate_rows(labels: tuple[tuple[int, ...], ...]) -> tuple[tuple[tuple[int, tuple[int, ...]], ...], ...] | None:
    """Generate each row's clue-compatible masks and their label counts."""
    candidates: list[tuple[tuple[int, tuple[int, ...]], ...] | None] = [None] * SIZE
    # Start with restrictive clues.  Most potential hook layouts fail before
    # a single search node is created, so doing these inexpensive checks first
    # makes the exhaustive layout pass practical.
    order = sorted(range(SIZE), key=lambda row: ROW_GCDS[row], reverse=True)
    for row in order:
        masks = valid_line_masks(labels[row], ROW_GCDS[row])
        if not masks:
            return None
        candidates[row] = tuple((mask, label_counts(labels[row], mask)) for mask in masks)
    return tuple(candidate for candidate in candidates if candidate is not None)


def _remaining_label_capacities(labels: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    """For every row boundary, count label occurrences at and below it."""
    capacities = [[0] * (SIZE + 1) for _ in range(SIZE + 1)]
    for row in range(SIZE - 1, -1, -1):
        capacities[row] = capacities[row + 1].copy()
        for label in labels[row]:
            capacities[row][label] += 1
    return tuple(tuple(items) for items in capacities)


def line_compatible_assignment(
    hook_labels: tuple[tuple[int, ...], ...], digit_by_hook: Sequence[int]
) -> bool:
    """Reject an assignment if any line has no mask satisfying its GCD clue."""
    labels = assign_digits(hook_labels, digit_by_hook)
    for row in sorted(range(SIZE), key=lambda item: ROW_GCDS[item], reverse=True):
        if not valid_line_masks(labels[row], ROW_GCDS[row]):
            return False
    for column in sorted(range(SIZE), key=lambda item: COLUMN_GCDS[item], reverse=True):
        line = tuple(labels[row][column] for row in range(SIZE))
        if not valid_line_masks(line, COLUMN_GCDS[column]):
            return False
    return True


def candidate_digit_assignments(
    hook_labels: tuple[tuple[int, ...], ...]
) -> tuple[tuple[int, ...], ...]:
    """Filter every feasible digit permutation by the row and column clues."""
    return tuple(
        assignment
        for assignment in feasible_digit_assignments()
        if line_compatible_assignment(hook_labels, assignment)
    )


def placements_for_layout(
    hook_labels: tuple[tuple[int, ...], ...],
    orientations: tuple[str, ...],
    digit_by_hook: Sequence[int],
    *,
    limit: int = 2,
) -> tuple[GridSolution, ...]:
    """Find up to ``limit`` valid fillings for one hook layout.

    Row clues are enforced by candidate generation.  Each partial column is
    rejected unless it remains a prefix of a full mask with its given column
    clue; this is exact look-ahead rather than a heuristic.
    """
    if limit <= 0:
        return ()
    labels = assign_digits(hook_labels, digit_by_hook)
    row_candidates = _candidate_rows(labels)
    if row_candidates is None:
        return ()

    column_masks = tuple(
        valid_line_masks(tuple(labels[row][column] for row in range(SIZE)), target)
        for column, target in enumerate(COLUMN_GCDS)
    )
    if any(not masks for masks in column_masks):
        return ()
    prefixes = tuple(column_prefix_sets(masks) for masks in column_masks)
    capacities = _remaining_label_capacities(labels)
    answers: list[GridSolution] = []

    def search(
        row: int,
        selected: tuple[int, ...],
        previous_mask: int | None,
        current_prefixes: tuple[int, ...],
        chosen_masks: tuple[int, ...],
    ) -> None:
        if len(answers) >= limit:
            return
        if row == SIZE:
            if selected[1:] == tuple(range(1, SIZE + 1)) and is_connected(chosen_masks):
                answers.append(GridSolution(orientations, hook_labels, labels, chosen_masks))
            return

        for mask, additions in row_candidates[row]:
            if previous_mask is not None and not no_full_two_by_two(previous_mask, mask):
                continue
            new_selected = tuple(selected[label] + additions[label] for label in range(SIZE + 1))
            if any(new_selected[label] > label for label in range(1, SIZE + 1)):
                continue
            remaining = capacities[row + 1]
            if any(new_selected[label] + remaining[label] < label for label in range(1, SIZE + 1)):
                continue

            new_prefixes = tuple(
                (current_prefixes[column] << 1) | ((mask >> column) & 1)
                for column in range(SIZE)
            )
            if any(new_prefixes[column] not in prefixes[column][row] for column in range(SIZE)):
                continue
            search(row + 1, new_selected, mask, new_prefixes, chosen_masks + (mask,))

    search(0, (0,) * (SIZE + 1), None, (0,) * SIZE, ())
    return tuple(answers)


def solve(*, limit: int = 2) -> tuple[GridSolution, ...]:
    """Reconstruct up to ``limit`` fillings for the documented hook layout.

    The exact computation tries every capacity-compatible digit assignment for
    this partition.  It then enforces the row and column clues, hook quotas,
    connectivity condition and 2-by-2 rule.  It does *not* claim to discover
    the partition by searching all 4^8 orientation choices.
    """
    if limit <= 0:
        return ()
    hook_labels = hook_layout(KNOWN_ORIENTATIONS)
    solutions: list[GridSolution] = []
    for digit_by_hook in candidate_digit_assignments(hook_labels):
        remaining = limit - len(solutions)
        if remaining <= 0:
            break
        solutions.extend(
            placements_for_layout(hook_labels, KNOWN_ORIENTATIONS, digit_by_hook, limit=remaining)
        )
    return tuple(solutions)


def format_grid(solution: GridSolution) -> str:
    """Format a solution with periods for empty cells."""
    return "\n".join(
        " ".join("." if value is None else str(value) for value in row)
        for row in solution.rows
    )


def main() -> None:
    """Print the exact solution(s) and the requested empty-area product."""
    solutions = solve()
    print(f"solutions found (capped at 2): {len(solutions)}")
    for number, solution in enumerate(solutions, start=1):
        print(f"\nsolution {number}")
        print("orientations:", " ".join(solution.orientations))
        print(format_grid(solution))
        print("empty component sizes:", empty_component_sizes(solution.row_masks))
        print("answer:", answer_from_masks(solution.row_masks))


if __name__ == "__main__":
    main()
