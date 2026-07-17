"""Tests for the local Knight Moves 5 research model."""

from __future__ import annotations

from fractions import Fraction
import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location("knight_moves_5_solution", Path(__file__).with_name("solution.py"))
assert SPEC is not None and SPEC.loader is not None
solution = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = solution
SPEC.loader.exec_module(solution)


def test_three_dimensional_knight_condition() -> None:
    assert solution.is_three_dimensional_knight_move((0, 0, Fraction(4)), (1, 2, Fraction(4)))
    assert solution.is_three_dimensional_knight_move((0, 0, Fraction(4)), (0, 2, Fraction(5)))
    assert solution.is_three_dimensional_knight_move((0, 0, Fraction(4)), (1, 0, Fraction(6)))
    assert not solution.is_three_dimensional_knight_move((0, 0, Fraction(4)), (1, 1, Fraction(6)))


@pytest.mark.parametrize(
    ("delta", "expected"),
    [((1, 2), 0), ((2, 0), 1), ((0, 1), 2)],
)
def test_planar_displacement_determines_altitude_difference(
    delta: tuple[int, int], expected: int
) -> None:
    assert solution.required_altitude_difference(*delta) == expected


def test_invalid_planar_displacement_is_rejected() -> None:
    with pytest.raises(ValueError):
        solution.required_altitude_difference(1, 1)


def test_sinking_group_and_opposite_rise() -> None:
    result = solution.sink_while_waiting(
        (Fraction(0), Fraction(0), Fraction(3), Fraction(4)),
        current=0,
        opposite=3,
        minutes=Fraction(2),
    )
    assert result == (Fraction(-1), Fraction(-1), Fraction(3), Fraction(5))


def test_equal_height_opposite_is_excluded_from_motion() -> None:
    result = solution.sink_while_waiting(
        (Fraction(0), Fraction(0), Fraction(3), Fraction(0)),
        current=0,
        opposite=3,
        minutes=Fraction(2),
    )
    assert result == (Fraction(-1), Fraction(-1), Fraction(3), Fraction(0))
    with pytest.raises(ValueError):
        solution.sink_while_waiting((Fraction(0),), 0, 0, Fraction(1))
