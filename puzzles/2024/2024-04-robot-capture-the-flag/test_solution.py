"""Deterministic minimax checks for Robot Capture-the-Flag."""

from __future__ import annotations

import importlib.util
from math import isclose, sqrt
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location("robot_capture_the_flag_solution", Path(__file__).with_name("solution.py"))
assert SPEC is not None and SPEC.loader is not None
solution = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = solution
SPEC.loader.exec_module(solution)


def test_conditional_best_response_cases() -> None:
    assert solution.best_response_radius(0.2, 0.5) == 0.0
    assert isclose(solution.best_response_radius(1.0, 0.5), sqrt(0.75), rel_tol=0.0, abs_tol=1e-15)
    assert solution.conditional_win_probability(0.2, 0.5) == 1.0
    assert solution.conditional_win_probability(0.25, 0.5) == 0.5
    assert isclose(solution.conditional_win_probability(1.0, 0.5), 1 / 6, rel_tol=0.0, abs_tol=1e-15)


def test_invalid_inputs_are_rejected() -> None:
    with pytest.raises(ValueError):
        solution.win_probability(-0.1)
    with pytest.raises(ValueError):
        solution.optimal_erin_distance(0)
    with pytest.raises(ValueError):
        solution.midpoint_cross_check(0.5, 0)


def test_unique_optimum_and_final_probability() -> None:
    distance = solution.optimal_erin_distance()
    assert isclose(distance, 0.501306994212753, rel_tol=0.0, abs_tol=1e-14)
    assert abs(solution.stationary_equation(distance)) < 1e-12
    assert isclose(solution.answer(), 0.166186486474009, rel_tol=0.0, abs_tol=1e-14)
    assert solution.win_probability(distance) < solution.win_probability(0.45)
    assert solution.win_probability(distance) < solution.win_probability(0.55)


def test_midpoint_quadrature_agrees_with_closed_form() -> None:
    distance = solution.optimal_erin_distance()
    assert isclose(solution.midpoint_cross_check(distance), solution.win_probability(distance), rel_tol=0.0, abs_tol=2e-6)
