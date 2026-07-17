import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location(
    "choco_banana_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_solution_grid_satisfies_the_retained_region_certificate() -> None:
    result = MODULE.solve()
    assert all(
        MODULE.is_rectangle(component.cells)
        for component in result.components
        if component.shaded
    )
    assert all(
        not MODULE.is_rectangle(component.cells)
        for component in result.components
        if not component.shaded
    )


def test_optional_generic_clues_check_component_area_without_source_data() -> None:
    coordinate = (0, 2)  # Deliberately not a copied puzzle-clue coordinate.
    expected_area = next(
        component.area for component in MODULE.connected_components(MODULE.SOLUTION_GRID)
        if coordinate in component.cells
    )
    assert MODULE.validate_grid(MODULE.SOLUTION_GRID, {coordinate: expected_area}).answer == 809_321_103_360
    with pytest.raises(ValueError, match="clue"):
        MODULE.validate_grid(MODULE.SOLUTION_GRID, {coordinate: expected_area + 1})


def test_answer_extraction_is_exact() -> None:
    result = MODULE.solve()
    assert result.unshaded_counts == (15, 6, 12, 9, 11, 12, 11, 7, 8, 16, 8, 8)
    assert result.answer == 809_321_103_360


def test_region_area_mismatch_is_rejected() -> None:
    damaged = list(MODULE.SOLUTION_GRID)
    damaged[0] = damaged[0][0] + "#" + damaged[0][2:]
    with pytest.raises(ValueError, match="component"):
        MODULE.validate_grid(damaged)


def test_grid_validation_rejects_bad_dimensions_and_symbols() -> None:
    with pytest.raises(ValueError, match="expected 12 rows"):
        MODULE.validate_grid(MODULE.SOLUTION_GRID[:-1])
    malformed = list(MODULE.SOLUTION_GRID)
    malformed[0] = "x" + malformed[0][1:]
    with pytest.raises(ValueError, match="invalid cell symbols"):
        MODULE.validate_grid(malformed)


def test_rectangle_predicate_covers_positive_and_negative_cases() -> None:
    assert MODULE.is_rectangle({(0, 0), (0, 1), (1, 0), (1, 1)})
    assert not MODULE.is_rectangle({(0, 0), (0, 1), (1, 0)})
    assert not MODULE.is_rectangle(set())
