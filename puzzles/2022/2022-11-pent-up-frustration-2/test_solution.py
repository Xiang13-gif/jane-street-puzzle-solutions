import importlib.util
from math import sin, pi
from pathlib import Path
import sys

import pytest

SPEC = importlib.util.spec_from_file_location(
    "pent_up_frustration_2_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_exact_cyclotomic_neighbor_encoding() -> None:
    assert MODULE.ZETA_POWERS[5] == (-1, 0, 0, 0)
    adjacent = MODULE.neighbors(MODULE.ORIGIN)
    assert len(set(adjacent)) == 5
    assert all(MODULE.ORIGIN in MODULE.neighbors(state) for state in adjacent)


def test_four_pentagon_reduced_example() -> None:
    result = MODULE.enumerated_minimum(4)
    assert result.states_examined == 76
    assert result.graph_distance == 3
    assert result.gap == pytest.approx(sin(pi / 5), abs=1e-10)


def test_17_pentagon_exhaustive_lower_bound() -> None:
    result = MODULE.enumerated_minimum(17)
    assert result.states_examined == 27_501
    assert result.graph_distance == 14
    assert result.gap == pytest.approx(0.1387572757128879, abs=1e-10)
    assert result.next_distinct_gap == pytest.approx(
        0.2245139882897911, abs=1e-10
    )


def test_witness_attains_the_lower_bound_without_overlap() -> None:
    assert len(MODULE.WITNESS) == 17
    assert MODULE.WITNESS[0] == MODULE.ORIGIN
    assert MODULE.WITNESS[-1] == MODULE.TARGET
    assert MODULE.validate_witness() == pytest.approx(
        MODULE.enumerated_minimum(17).gap, abs=1e-10
    )


def test_exact_expression_and_final_rounding() -> None:
    assert MODULE.solve() == pytest.approx(
        MODULE.enumerated_minimum(17).gap, abs=1e-10
    )
    assert f"{MODULE.solve():.7f}" == "0.1387573"
