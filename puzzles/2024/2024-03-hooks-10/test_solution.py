"""Tests for source-independent Hooks 10 local geometry helpers."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location("hooks_10_solution", Path(__file__).with_name("solution.py"))
assert SPEC is not None and SPEC.loader is not None
solution = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = solution
SPEC.loader.exec_module(solution)


def test_hook_area_and_orientations() -> None:
    assert solution.hook_cell_count(1) == 1
    assert solution.hook_cell_count(9) == 17
    hook = solution.hook_offsets(4, vertical_sign=-1, horizontal_sign=1)
    assert len(hook) == 7
    assert solution.is_orthogonally_connected(hook)


def test_invalid_hook_parameters_are_rejected() -> None:
    with pytest.raises(ValueError):
        solution.hook_cell_count(0)
    with pytest.raises(ValueError):
        solution.hook_offsets(3, vertical_sign=0)


def test_connectivity_and_two_by_two_predicates() -> None:
    assert not solution.is_orthogonally_connected(set())
    assert not solution.is_orthogonally_connected({(0, 0), (2, 0)})
    assert solution.is_orthogonally_connected({(0, 0), (0, 1), (1, 1)})
    assert solution.contains_full_two_by_two({(0, 0), (0, 1), (1, 0), (1, 1)})
    assert not solution.contains_full_two_by_two({(0, 0), (0, 1), (1, 1)})
