"""Deterministic checks for the Some F Squares aggregate certificate."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location("some_f_squares_solution", Path(__file__).with_name("solution.py"))
assert SPEC is not None and SPEC.loader is not None
solution = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = solution
SPEC.loader.exec_module(solution)


def test_scaled_f_area_and_value() -> None:
    assert solution.pentomino_area(1) == 5
    assert solution.pentomino_area(3) == 45
    assert solution.pentomino_value(2) == 40
    assert solution.pentomino_value(3) == 135


@pytest.mark.parametrize("scale", [0, -1])
def test_invalid_scales_are_rejected(scale: int) -> None:
    with pytest.raises(ValueError):
        solution.pentomino_area(scale)
    with pytest.raises(ValueError):
        solution.pentomino_value(scale)


def test_common_sum_bounds_are_exact() -> None:
    assert solution.MAX_GEOMETRIC_SCALE == 5
    assert solution.possible_common_sums() == (23, 24, 25, 26)


def test_aggregate_tile_certificate_balances_all_regions() -> None:
    assert solution.certificate_total() == 480
    assert solution.certificate_total() == solution.REGION_COUNT * solution.COMMON_REGION_SUM
    assert solution.certificate_occupied_area() == 220
    assert sum(solution.EMPTY_COMPONENT_SIZES) == 69


def test_final_empty_component_product() -> None:
    assert solution.empty_component_product() == 346_816_512
    assert solution.answer() == 346_816_512
    assert solution.validate_aggregate_certificate()
    with pytest.raises(ValueError):
        solution.empty_component_product((1, 0))
