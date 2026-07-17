"""Regression and equilibrium checks for Robot Long Jump."""

from decimal import Decimal
import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location(
    "robot_long_jump_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_two_root_solvers_agree_on_the_unique_threshold() -> None:
    bisection = MODULE.solve_threshold(60)
    newton = MODULE.solve_threshold_newton(16, 60)
    assert abs(bisection - newton) < Decimal("1e-55")
    assert abs(MODULE.threshold_residual(bisection)) < Decimal("1e-55")
    assert f"{bisection:.12f}" == "0.416195354858"


def test_renewal_series_matches_closed_form_positive_probability() -> None:
    threshold = MODULE.solve_threshold()
    exact = MODULE.positive_probability(threshold)
    truncated = MODULE.positive_probability_by_series(threshold, 24)
    assert ZERO < exact - truncated < Decimal("1e-30")
    assert f"{exact:.12f}" == "0.885154114019"
    assert MODULE.answer() == Decimal("0.114845886")


def test_score_distribution_has_the_expected_atom_and_endpoints() -> None:
    threshold = MODULE.solve_threshold()
    zero = MODULE.zero_probability(threshold)
    assert MODULE.score_cdf(Decimal("-0.1"), threshold) == ZERO
    assert MODULE.score_cdf(ZERO, threshold) == zero
    assert MODULE.score_cdf(threshold, threshold) == zero
    assert MODULE.score_cdf(MODULE.TWO, threshold) == MODULE.ONE
    samples = [
        MODULE.score_cdf(Decimal(index) / Decimal(40), threshold)
        for index in range(81)
    ]
    assert samples == sorted(samples)


def test_threshold_is_a_best_response_on_both_sides() -> None:
    report = MODULE.equilibrium_report(200)
    assert abs(report.boundary_advantage) < Decimal("1e-55")
    assert report.largest_continue_advantage < ZERO
    assert report.smallest_stop_advantage > ZERO
    threshold = report.threshold
    q = MODULE.ONE - threshold
    assert abs(MODULE.jump_value(threshold, threshold) + report.positive_probability - q) < Decimal("1e-55")


def test_invalid_parameters_are_rejected() -> None:
    with pytest.raises(ValueError, match="strictly"):
        MODULE.threshold_residual(ZERO)
    with pytest.raises(ValueError, match="at least"):
        MODULE.solve_threshold(9)
    with pytest.raises(ValueError, match="positive"):
        MODULE.positive_probability_by_series(terms=0)
    with pytest.raises(ValueError, match=r"\[0, 2\]"):
        MODULE.integrated_cdf(Decimal("2.1"))
    with pytest.raises(ValueError, match="nonnegative"):
        MODULE.answer(-1)


ZERO = Decimal("0")
