"""Solve the February 2023 Twenty Four Seven (Four-in-One) puzzle.

This module is intentionally dependency-free.  It models each outlined
7-by-7 grid as overlapping seven-cell row and column constraints, propagates
their common cell domains, and uses a finite backtracking search only when
propagation is insufficient.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from itertools import combinations, product


SIZE = 12
WINDOWS = ((0, 0), (0, 5), (5, 0), (5, 5))

# Coordinates are zero-based.  These are the supplied black values, not a
# reproduction of the official artwork.
GIVENS: dict[tuple[int, int], int] = {
    (1, 3): 1,
    (1, 9): 6,
    (1, 10): 5,
    (2, 5): 3,
    (2, 10): 6,
    (3, 1): 4,
    (3, 8): 7,
    (4, 4): 2,
    (4, 11): 7,
    (5, 2): 6,
    (5, 8): 3,
    (5, 9): 7,
    (8, 3): 7,
    (8, 5): 5,
    (9, 1): 5,
    (9, 5): 7,
    (10, 1): 6,
    (10, 2): 7,
    (11, 4): 6,
}

# A blue clue is either a full twelve-cell sum (the values over 7) or the
# first nonempty value seen from that edge (the values 1 through 7).
TOP = {0: 6, 1: 36, 2: 30, 3: 34, 4: 27, 5: 3, 6: 40, 7: 27, 10: 7}
BOTTOM = {0: 6, 3: 4, 11: 5}
LEFT = {0: 5, 1: 7, 2: 7, 3: 33, 4: 29, 5: 2, 6: 40, 7: 28, 10: 36}
RIGHT = {0: 4, 3: 1, 11: 7}


Line = tuple[int, ...]
Board = tuple[Line, ...]


@dataclass(frozen=True)
class Group:
    """One horizontal or vertical seven-cell segment in the outer board."""

    horizontal: bool
    index: int
    start: int

    def cells(self) -> tuple[tuple[int, int], ...]:
        """Return this group's cells in the same order as its candidate line."""
        if self.horizontal:
            return tuple((self.index, self.start + offset) for offset in range(7))
        return tuple((self.start + offset, self.index) for offset in range(7))


def first_nonempty(values: Iterable[int]) -> int | None:
    """Return the first positive entry, or ``None`` for an empty line."""
    return next((value for value in values if value), None)


def legal_seven_lines() -> tuple[Line, ...]:
    """Return all 7-cell lines with four numbers totaling 20."""
    lines: list[Line] = []
    for occupied in combinations(range(7), 4):
        for values in product(range(1, 8), repeat=4):
            if sum(values) != 20:
                continue
            line = [0] * 7
            for index, value in zip(occupied, values):
                line[index] = value
            lines.append(tuple(line))
    return tuple(lines)


SEVEN_LINES = legal_seven_lines()
ALL_VALUES = sum(1 << value for value in range(8))


def value_bit(value: int) -> int:
    """Return the bit used to represent one possible cell value."""
    return 1 << value


def mask_size(mask: int) -> int:
    """Return the count of possible values in a Python-3.9-compatible mask."""
    return bin(mask).count("1")


def all_groups() -> tuple[Group, ...]:
    """Return the 48 distinct seven-cell row and column segments."""
    horizontal = tuple(Group(True, row, start) for row in range(SIZE) for start in (0, 5))
    vertical = tuple(Group(False, column, start) for column in range(SIZE) for start in (0, 5))
    return horizontal + vertical


GROUPS = all_groups()


def overlap_target(front: int | None, back: int | None) -> int | None:
    """Infer the sum of a two-cell overlap from a twelve-cell sum clue."""
    sums = [clue for clue in (front, back) if clue is not None and clue > 7]
    if not sums:
        return None
    targets = {40 - clue for clue in sums}
    if len(targets) != 1:
        raise ValueError("incompatible sums on one outer line")
    return targets.pop()


def group_clues(group: Group) -> tuple[int | None, int | None, int | None]:
    """Return first-from-start, first-from-end, and overlap-sum restrictions."""
    if group.horizontal:
        front, back = LEFT.get(group.index), RIGHT.get(group.index)
    else:
        front, back = TOP.get(group.index), BOTTOM.get(group.index)
    start_clue = front if group.start == 0 and front is not None and front <= 7 else None
    end_clue = back if group.start == 5 and back is not None and back <= 7 else None
    return start_clue, end_clue, overlap_target(front, back)


def initial_group_candidates() -> dict[Group, tuple[Line, ...]]:
    """Create candidate lines after applying givens and edge restrictions."""
    result: dict[Group, tuple[Line, ...]] = {}
    for group in GROUPS:
        cells = group.cells()
        fixed = {offset: GIVENS[cell] for offset, cell in enumerate(cells) if cell in GIVENS}
        start_clue, end_clue, overlap_sum = group_clues(group)
        candidates: list[Line] = []
        for line in SEVEN_LINES:
            if not all(line[offset] == value for offset, value in fixed.items()):
                continue
            if start_clue is not None and first_nonempty(line) != start_clue:
                continue
            if end_clue is not None and first_nonempty(reversed(line)) != end_clue:
                continue
            if overlap_sum is not None:
                overlap = line[5] + line[6] if group.start == 0 else line[0] + line[1]
                if overlap != overlap_sum:
                    continue
            candidates.append(line)
        if not candidates:
            raise ValueError(f"no initial candidates for {group}")
        result[group] = tuple(candidates)
    return result


def candidate_masks(groups: dict[Group, tuple[Line, ...]]) -> list[list[int]]:
    """Return every cell's values supported by every incident group."""
    masks = [[ALL_VALUES] * SIZE for _ in range(SIZE)]
    for group, candidates in groups.items():
        local = [0] * 7
        for line in candidates:
            for offset, value in enumerate(line):
                local[offset] |= value_bit(value)
        for (row, column), mask in zip(group.cells(), local):
            masks[row][column] &= mask
    return masks


def filter_groups(
    groups: dict[Group, tuple[Line, ...]], masks: list[list[int]]
) -> dict[Group, tuple[Line, ...]]:
    """Discard group candidates incompatible with the current cell masks."""
    result: dict[Group, tuple[Line, ...]] = {}
    for group, candidates in groups.items():
        cells = group.cells()
        remaining = tuple(
            line
            for line in candidates
            if all(masks[row][column] & value_bit(value) for (row, column), value in zip(cells, line))
        )
        if not remaining:
            raise ValueError(f"no candidates remain for {group}")
        result[group] = remaining
    return result


def constrain_digit_counts(masks: list[list[int]]) -> bool:
    """Apply the required multiplicities 1,2,...,7 in all four windows."""
    changed = False
    for row0, column0 in WINDOWS:
        cells = [(row0 + row, column0 + column) for row in range(7) for column in range(7)]
        for digit in range(1, 8):
            bit = value_bit(digit)
            possible = [(row, column) for row, column in cells if masks[row][column] & bit]
            fixed = [(row, column) for row, column in possible if masks[row][column] == bit]
            if len(fixed) > digit or len(possible) < digit:
                raise ValueError(f"digit count {digit} is impossible in window {(row0, column0)}")
            if len(fixed) == digit:
                for row, column in possible:
                    if masks[row][column] != bit:
                        old = masks[row][column]
                        masks[row][column] &= ~bit
                        if not masks[row][column]:
                            raise ValueError("a digit-count exclusion emptied a cell domain")
                        changed |= masks[row][column] != old
            elif len(possible) == digit:
                for row, column in possible:
                    if masks[row][column] != bit:
                        masks[row][column] = bit
                        changed = True
    return changed


def constrain_empty_squares(masks: list[list[int]]) -> bool:
    """Require every 2-by-2 block of the outer board to be able to be empty."""
    changed = False
    empty = value_bit(0)
    for row in range(SIZE - 1):
        for column in range(SIZE - 1):
            cells = ((row, column), (row + 1, column), (row, column + 1), (row + 1, column + 1))
            possible = [(r, c) for r, c in cells if masks[r][c] & empty]
            if not possible:
                raise ValueError(f"2-by-2 block at {(row, column)} cannot contain an empty cell")
            if len(possible) == 1:
                r, c = possible[0]
                if masks[r][c] != empty:
                    masks[r][c] = empty
                    changed = True
    return changed


def propagate(
    groups: dict[Group, tuple[Line, ...]], masks: list[list[int]] | None = None
) -> tuple[dict[Group, tuple[Line, ...]], list[list[int]]]:
    """Reach a fixed point of line agreement and local constraints."""
    if masks is None:
        masks = [[ALL_VALUES] * SIZE for _ in range(SIZE)]
    else:
        masks = [line[:] for line in masks]
    while True:
        groups = filter_groups(groups, masks)
        supported = candidate_masks(groups)
        changed = False
        for row in range(SIZE):
            for column in range(SIZE):
                new = masks[row][column] & supported[row][column]
                if not new:
                    raise ValueError(f"cell {(row, column)} has no supported value")
                if new != masks[row][column]:
                    masks[row][column] = new
                    changed = True
        changed |= constrain_digit_counts(masks)
        changed |= constrain_empty_squares(masks)
        if not changed:
            return groups, masks


def is_connected(board: Board, row0: int = 0, column0: int = 0, size: int = SIZE) -> bool:
    """Test orthogonal connectivity of positive cells in a square board region."""
    occupied = {
        (row, column)
        for row in range(row0, row0 + size)
        for column in range(column0, column0 + size)
        if board[row][column]
    }
    if not occupied:
        return False
    seen = {next(iter(occupied))}
    frontier = list(seen)
    while frontier:
        row, column = frontier.pop()
        for neighbor in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if neighbor in occupied and neighbor not in seen:
                seen.add(neighbor)
                frontier.append(neighbor)
    return seen == occupied


def board_from_masks(masks: list[list[int]]) -> Board:
    """Convert singleton cell masks into an immutable numerical board."""
    if any(mask_size(mask) != 1 for row in masks for mask in row):
        raise ValueError("board is not fully determined")
    return tuple(tuple(mask.bit_length() - 1 for mask in row) for row in masks)


def is_valid(board: Board, require_connected: bool = True) -> bool:
    """Verify all independently encoded rules on a completed board."""
    if len(board) != SIZE or any(len(row) != SIZE for row in board):
        return False
    if any(value not in range(8) for row in board for value in row):
        return False
    if any(board[row][column] != value for (row, column), value in GIVENS.items()):
        return False
    for row in range(SIZE):
        if LEFT.get(row, 0) > 7 and sum(board[row]) != LEFT[row]:
            return False
        if LEFT.get(row, 0) in range(1, 8) and first_nonempty(board[row]) != LEFT[row]:
            return False
        if RIGHT.get(row, 0) > 7 and sum(board[row]) != RIGHT[row]:
            return False
        if RIGHT.get(row, 0) in range(1, 8) and first_nonempty(reversed(board[row])) != RIGHT[row]:
            return False
    for column in range(SIZE):
        values = tuple(board[row][column] for row in range(SIZE))
        if TOP.get(column, 0) > 7 and sum(values) != TOP[column]:
            return False
        if TOP.get(column, 0) in range(1, 8) and first_nonempty(values) != TOP[column]:
            return False
        if BOTTOM.get(column, 0) > 7 and sum(values) != BOTTOM[column]:
            return False
        if BOTTOM.get(column, 0) in range(1, 8) and first_nonempty(reversed(values)) != BOTTOM[column]:
            return False
    for row0, column0 in WINDOWS:
        cells = [board[row0 + row][column0 + column] for row in range(7) for column in range(7)]
        counts = Counter(cells)
        if any(counts[digit] != digit for digit in range(1, 8)):
            return False
        for offset in range(7):
            row = board[row0 + offset][column0 : column0 + 7]
            column = tuple(board[row0 + index][column0 + offset] for index in range(7))
            if sum(value > 0 for value in row) != 4 or sum(row) != 20:
                return False
            if sum(value > 0 for value in column) != 4 or sum(column) != 20:
                return False
        if require_connected and not is_connected(board, row0, column0, 7):
            return False
    for row in range(SIZE - 1):
        for column in range(SIZE - 1):
            if all(board[r][c] for r, c in ((row, column), (row + 1, column), (row, column + 1), (row + 1, column + 1))):
                return False
    return not require_connected or is_connected(board)


def choose_cell(masks: list[list[int]]) -> tuple[int, int] | None:
    """Choose the unresolved cell with the fewest possible values."""
    choices = [
        (mask_size(mask), row, column)
        for row, line in enumerate(masks)
        for column, mask in enumerate(line)
        if mask_size(mask) > 1
    ]
    if not choices:
        return None
    _, row, column = min(choices)
    return row, column


def search(
    groups: dict[Group, tuple[Line, ...]], masks: list[list[int]], solutions: list[Board], limit: int
) -> None:
    """Collect up to ``limit`` fully valid boards using deterministic DFS."""
    if len(solutions) >= limit:
        return
    cell = choose_cell(masks)
    if cell is None:
        board = board_from_masks(masks)
        if is_valid(board):
            solutions.append(board)
        return
    row, column = cell
    for value in range(8):
        bit = value_bit(value)
        if not masks[row][column] & bit:
            continue
        next_masks = [line[:] for line in masks]
        next_masks[row][column] = bit
        try:
            next_groups, next_masks = propagate(groups, next_masks)
        except ValueError:
            continue
        search(next_groups, next_masks, solutions, limit)
        if len(solutions) >= limit:
            return


def solve(limit: int = 2) -> tuple[Board, ...]:
    """Return up to ``limit`` solutions satisfying every encoded puzzle rule."""
    groups, masks = propagate(initial_group_candidates())
    solutions: list[Board] = []
    search(groups, masks, solutions, limit)
    return tuple(solutions)


def empty_component_sizes(board: Board) -> tuple[int, ...]:
    """Return sorted areas of orthogonally connected empty-cell components."""
    unseen = {(row, column) for row in range(SIZE) for column in range(SIZE) if board[row][column] == 0}
    sizes: list[int] = []
    while unseen:
        start = unseen.pop()
        area = 1
        frontier = [start]
        while frontier:
            row, column = frontier.pop()
            for neighbor in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    frontier.append(neighbor)
                    area += 1
        sizes.append(area)
    return tuple(sorted(sizes))


def answer(board: Board) -> int:
    """Return the required product of empty-component areas."""
    result = 1
    for size in empty_component_sizes(board):
        result *= size
    return result


def format_board(board: Board) -> str:
    """Render zeros as dots for a readable command-line solution."""
    return "\n".join(" ".join("." if value == 0 else str(value) for value in row) for row in board)


def main() -> None:
    """Solve and print the unique verified board and its requested answer."""
    solutions = solve()
    if len(solutions) != 1:
        raise SystemExit(f"expected one solution, found {len(solutions)}")
    board = solutions[0]
    print(format_board(board))
    print(f"empty component sizes: {empty_component_sizes(board)}")
    print(f"answer: {answer(board)}")


if __name__ == "__main__":
    main()
