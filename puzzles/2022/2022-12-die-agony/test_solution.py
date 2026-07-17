import importlib.util
from fractions import Fraction
from pathlib import Path
import sys

import pytest

SPEC = importlib.util.spec_from_file_location(
    "die_agony_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_die_rolls_have_expected_inverses() -> None:
    orientation = MODULE.INITIAL_ORIENTATION
    assert MODULE.roll(MODULE.roll(orientation, "N"), "S") == orientation
    assert MODULE.roll(MODULE.roll(orientation, "E"), "W") == orientation
    rolled = orientation
    for _ in range(4):
        rolled = MODULE.roll(rolled, "N")
    assert rolled == orientation
    with pytest.raises(ValueError, match="unknown"):
        MODULE.roll(orientation, "Q")


def test_required_top_value_uses_exact_arithmetic() -> None:
    assert MODULE.required_top_value((5, 0), (4, 0), 1) == 5
    assert MODULE.required_top_value((4, 0), (4, 1), 2) == 9
    assert MODULE.required_top_value((4, 1), (4, 2), 3) == -9
    assert MODULE.required_top_value((5, 0), (5, 1), 2) == Fraction(77, 2)


def test_exhaustive_search_finds_one_journey_and_labeling() -> None:
    report = MODULE.exhaustive_search()
    assert report.states_explored == 136
    assert report.deepest_move == 32
    assert len(report.journeys) == 1
    journey = report.journeys[0]
    assert len(journey.path) - 1 == 32
    assert sorted(journey.face_values) == [-9, -3, 5, 7, 9, 9]
    MODULE.verify_journey(journey)


def test_unvisited_cells_and_final_sum() -> None:
    journey = MODULE.exhaustive_search().journeys[0]
    assert len(set(journey.path)) == 29
    assert MODULE.unvisited_positions(journey) == (
        (0, 0),
        (0, 3),
        (0, 4),
        (2, 4),
        (2, 5),
        (3, 0),
        (4, 4),
    )
    assert MODULE.solve() == 1935
