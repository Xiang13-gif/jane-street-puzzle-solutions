import importlib.util
from pathlib import Path
import sys

import pytest

SPEC = importlib.util.spec_from_file_location(
    "arc_edge_acreage_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_two_exact_diagonal_face_lattices() -> None:
    even = MODULE.diamond_centers(0)
    odd = MODULE.diamond_centers(1)
    assert len(even) == len(odd) == 18
    assert set(even).isdisjoint(odd)
    assert len(MODULE.diamond_edges(even[0])) == 4
    with pytest.raises(ValueError, match="parity"):
        MODULE.diamond_centers(2)


def test_full_parity_boundary_has_22_segments() -> None:
    for parity in (0, 1):
        cells = set(MODULE.diamond_centers(parity))
        boundary = MODULE.boundary_edges(cells)
        assert len(boundary) == 22
        assert MODULE.is_single_cycle(boundary)


def test_two_removed_diamonds_give_expected_distribution() -> None:
    assert MODULE.base_shape_distribution() == {18: 2, 20: 36, 22: 56, 24: 16}


def test_balanced_arc_choices_and_final_answer() -> None:
    assert MODULE.curved_arrangements_for_perimeter(18) == 48_620
    assert MODULE.curved_arrangements_for_perimeter(22) == 705_432
    with pytest.raises(ValueError, match="even"):
        MODULE.curved_arrangements_for_perimeter(21)
    assert MODULE.solve() == 89_519_144
