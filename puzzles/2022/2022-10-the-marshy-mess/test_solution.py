import importlib.util
from pathlib import Path
import sys

import pytest

SPEC = importlib.util.spec_from_file_location(
    "the_marshy_mess_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_tiny_hashi_field_has_expected_bridge_counts() -> None:
    field = (
        MODULE.Island(0, 0, 1),
        MODULE.Island(0, 2, 2),
        MODULE.Island(2, 2, 1),
    )
    targets = tuple(island.clue for island in field)
    assert MODULE._solve_targets(field, targets) == ((1, 1),)


def test_all_four_repairs_are_unique() -> None:
    solutions = tuple(MODULE.solve_field(field) for field in MODULE.FIELDS)
    assert MODULE.corrected_shape() == (5, 4, 3, 1)
    assert [
        (
            field[solution.wrong_island].row,
            field[solution.wrong_island].column,
            field[solution.wrong_island].clue,
            solution.corrected_clue,
        )
        for field, solution in zip(MODULE.FIELDS, solutions)
    ] == [
        (4, 2, 2, 5),
        (6, 12, 1, 4),
        (6, 4, 5, 3),
        (10, 10, 4, 1),
    ]


def test_two_probability_derivations_agree() -> None:
    shape = (5, 4, 3, 1)
    expected = MODULE.Fraction(8640, 28561)
    assert MODULE.no_ace_probability(shape) == expected
    assert MODULE.no_ace_probability_by_counting(shape) == expected
    assert MODULE.solve() == expected


def test_double_bridges_render_the_instruction() -> None:
    bitmaps = tuple(
        MODULE.render_double_bridges(field, MODULE.solve_field(field))
        for field in MODULE.FIELDS
    )
    assert MODULE.DOUBLE_BRIDGE_MESSAGES == ("PROB", "NO ACES", "GIVEN", "SHAPE")
    assert all("#" in bitmap for bitmap in bitmaps)
    assert [len(bitmap.splitlines()) for bitmap in bitmaps] == [13, 13, 13, 13]


def test_invalid_bridge_shapes_are_rejected() -> None:
    with pytest.raises(ValueError, match="four nonnegative"):
        MODULE.no_ace_probability((5, 4, 3))
    with pytest.raises(ValueError, match="summing to 13"):
        MODULE.no_ace_probability((5, 4, 3, 2))
