"""Deterministic checks for the Single-Cross 2 analysis."""

from decimal import Decimal, localcontext
import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location(
    "single_cross_2_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_exact_short_length_formula_and_stationary_point() -> None:
    assert MODULE.short_length_probability(Decimal(0)) == Decimal(0)
    assert abs(MODULE.short_length_probability(Decimal(1)) - Decimal("0.46549286990268")) < Decimal("1e-13")
    length = MODULE.optimal_length()
    probability = MODULE.optimal_probability()
    assert abs(length - Decimal("0.74525720908807930856")) < Decimal("1e-20")
    assert abs(probability - Decimal("0.50953460214300784619")) < Decimal("1e-20")
    with localcontext() as context:
        context.prec = 70
        derivative = Decimal(3) / 2 - Decimal(8) * length / MODULE.decimal_pi(70) + Decimal(9) * length * length / (Decimal(4) * MODULE.decimal_pi(70))
        assert abs(derivative) < Decimal("1e-55")


def test_directional_event_probabilities_cover_triangle_cases() -> None:
    axis = (1.0, 0.0, 0.0)
    assert MODULE.directional_probability(0.5, axis) == pytest.approx(0.5)
    assert MODULE.directional_probability(1.0, axis) == pytest.approx(1.0)
    assert MODULE.directional_probability(1.5, axis) == pytest.approx(0.5)
    assert MODULE.directional_probability(2.0, axis) == pytest.approx(0.0)


def test_independent_quadrature_agrees_in_the_exact_regime() -> None:
    length = 0.7
    quadrature = MODULE.probability_by_quadrature(length, order=72)
    exact = float(MODULE.short_length_probability(Decimal("0.7")))
    assert quadrature == pytest.approx(exact, abs=1e-11)
    assert sum(weight for _, weight in MODULE.first_octant_quadrature(72)) == pytest.approx(1.0, abs=1e-13)


def test_odd_order_quadrature_has_one_central_node_and_normalized_weights() -> None:
    nodes = MODULE.gauss_legendre_nodes_weights(3)
    assert len(nodes) == 3
    assert sum(weight for _, weight in nodes) == pytest.approx(2.0, abs=1e-14)
    assert len(MODULE.first_octant_quadrature(3)) == 9


def test_exact_long_length_bound_is_below_the_short_range_optimum() -> None:
    bound = MODULE.long_length_upper_bound(Decimal(1))
    with localcontext() as context:
        context.prec = 70
        expected = Decimal(3) / (Decimal(2) * MODULE.decimal_pi(70))
        assert abs(bound - expected) < Decimal("1e-55")
    assert bound < MODULE.optimal_probability() - Decimal("0.03")
    with pytest.raises(ValueError):
        MODULE.long_length_upper_bound(Decimal("0.99"))


def test_tail_scan_is_separated_from_the_exact_short_optimum() -> None:
    scan = MODULE.tail_scan(samples=32, quadrature_order=56)
    assert scan.largest_sample == pytest.approx(1.0)
    assert scan.largest_probability < float(MODULE.optimal_probability()) - 0.04


def test_invalid_inputs_are_rejected() -> None:
    with pytest.raises(ValueError):
        MODULE.short_length_probability(Decimal("1.01"))
    with pytest.raises(ValueError):
        MODULE.directional_probability(-0.1, (1.0, 0.0, 0.0))
    with pytest.raises(ValueError):
        MODULE.gauss_legendre_nodes_weights(1)
    with pytest.raises(ValueError):
        MODULE.tail_scan(samples=1)
