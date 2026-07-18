"""Deterministic checks for Number Cross 4 local research helpers."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location("number_cross_4_solution", Path(__file__).with_name("solution.py"))
assert SPEC is not None and SPEC.loader is not None
solution = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = solution
SPEC.loader.exec_module(solution)


def test_sparse_shading() -> None:
    assert solution.is_sparse({(0, 0), (0, 2), (1, 1)})
    assert not solution.is_sparse({(0, 0), (0, 1)})
    assert not solution.is_sparse({(0, 0), (1, 0)})


def test_runs_and_number_formation() -> None:
    row = (3, 4, None, 5, 5, None, 1, 3, 7, 7, 5)
    assert solution.unshaded_runs(row) == ((3, 4), (5, 5), (1, 3, 7, 7, 5))
    assert solution.row_runs_are_well_formed(row)
    assert solution.digits_to_number((1, 3, 7, 7, 5)) == 13_775


def test_invalid_or_malformed_runs() -> None:
    assert not solution.row_runs_are_well_formed((1, None, 2, 3))
    assert not solution.row_runs_are_well_formed((0, 1))
    with pytest.raises(ValueError):
        solution.unshaded_runs((10,))
    with pytest.raises(ValueError):
        solution.digits_to_number((0, 1))


def test_local_region_adjacency_rule() -> None:
    assert solution.adjacent_digits_are_consistent(True, 4, 4)
    assert not solution.adjacent_digits_are_consistent(True, 4, 5)
    assert solution.adjacent_digits_are_consistent(False, 4, 5)
    assert not solution.adjacent_digits_are_consistent(False, 4, 4)
    assert solution.adjacent_digits_are_consistent(True, None, 4)
