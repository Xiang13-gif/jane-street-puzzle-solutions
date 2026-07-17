"""Deterministic checks for the independently encoded Four-in-One solver."""

import importlib.util
from pathlib import Path
import sys


SPEC = importlib.util.spec_from_file_location(
    "twenty_four_seven_four_in_one_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


EXPECTED_BOARD = (
    (0, 5, 0, 6, 0, 3, 6, 0, 0, 0, 7, 4),
    (0, 7, 7, 1, 0, 0, 5, 0, 4, 6, 5, 0),
    (0, 0, 0, 7, 5, 3, 5, 0, 6, 0, 6, 0),
    (6, 4, 3, 0, 0, 7, 0, 5, 7, 1, 0, 0),
    (7, 0, 0, 0, 2, 7, 4, 2, 0, 0, 0, 7),
    (2, 0, 6, 6, 6, 0, 0, 6, 3, 7, 0, 4),
    (5, 4, 4, 0, 7, 0, 0, 7, 0, 6, 2, 5),
    (7, 0, 0, 0, 1, 5, 7, 1, 0, 0, 7, 0),
    (0, 5, 3, 7, 0, 5, 0, 0, 5, 0, 4, 6),
    (6, 5, 0, 0, 0, 7, 2, 0, 6, 0, 0, 5),
    (0, 6, 7, 3, 0, 0, 4, 6, 6, 4, 0, 0),
    (0, 0, 0, 4, 6, 3, 7, 0, 0, 3, 7, 0),
)


def test_legal_seven_line_catalog() -> None:
    """Every generated local line has the required count and sum."""
    assert len(MODULE.SEVEN_LINES) == 5_215
    assert all(sum(value > 0 for value in line) == 4 and sum(line) == 20 for line in MODULE.SEVEN_LINES)


def test_sum_clues_fix_the_two_cell_overlap_total() -> None:
    """A full-line sum determines its duplicated two-cell overlap."""
    assert MODULE.overlap_target(40, None) == 0
    assert MODULE.overlap_target(36, None) == 4
    assert MODULE.overlap_target(None, 27) == 13


def test_solver_returns_the_unique_completed_board() -> None:
    """The finite search resolves the encoded puzzle to the regression board."""
    solutions = MODULE.solve()
    assert solutions == (EXPECTED_BOARD,)
    assert MODULE.is_valid(solutions[0])


def test_answer_and_empty_component_areas() -> None:
    """The requested product is calculated from all empty components."""
    areas = MODULE.empty_component_sizes(EXPECTED_BOARD)
    assert areas == (1, 1, 1, 1, 1, 2, 3, 3, 4, 4, 4, 5, 5, 6, 6, 8, 9)
    assert MODULE.answer(EXPECTED_BOARD) == 74_649_600


def test_invalid_given_is_rejected() -> None:
    """Changing a supplied value makes the completed board invalid."""
    damaged = [list(row) for row in EXPECTED_BOARD]
    damaged[1][3] = 2
    assert not MODULE.is_valid(tuple(tuple(row) for row in damaged))


def test_empty_outer_line_is_rejected_without_raising() -> None:
    """The public validator handles an all-empty line as an invalid board."""
    damaged = [list(row) for row in EXPECTED_BOARD]
    damaged[0] = [0] * MODULE.SIZE
    assert not MODULE.is_valid(tuple(tuple(row) for row in damaged))
