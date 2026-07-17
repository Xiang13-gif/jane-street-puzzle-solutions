"""Deterministic geometry checks for Some Off Square."""

from __future__ import annotations

import importlib.util
from math import isclose, pi
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location("some_off_square_solution", Path(__file__).with_name("solution.py"))
assert SPEC is not None and SPEC.loader is not None
solution = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = solution
SPEC.loader.exec_module(solution)


def test_diameter_circle_containment_examples() -> None:
    assert solution.circle_is_contained((0.2, 0.5), (0.8, 0.5))
    assert solution.circle_is_contained((0.5, 0.5), (0.5, 0.5))
    assert not solution.circle_is_contained((0.1, 0.1), (0.9, 0.9))


def test_invalid_points_are_rejected() -> None:
    with pytest.raises(ValueError):
        solution.circle_is_contained((-0.1, 0.5), (0.5, 0.5))
    with pytest.raises(ValueError):
        solution.circle_is_contained((0.5, 1.1), (0.5, 0.5))


def test_exact_probability_complement() -> None:
    assert isclose(solution.contained_probability(), pi / 6, rel_tol=0.0, abs_tol=1e-15)
    assert isclose(solution.off_square_probability(), 1 - pi / 6, rel_tol=0.0, abs_tol=1e-15)
