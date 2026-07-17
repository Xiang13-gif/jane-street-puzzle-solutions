import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location(
    "hooks_9_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


EXPECTED_MASKS = (99, 350, 500, 282, 118, 210, 446, 170, 59)


def assignment_in_solution(solution: object) -> tuple[int, ...]:
    """Recover the hook-to-digit assignment encoded by a grid solution."""
    hook_labels = solution.hook_labels
    labels = solution.labels
    assignment = [0] * (MODULE.SIZE + 1)
    for hook in range(1, MODULE.SIZE + 1):
        values = {
            labels[row][column]
            for row in range(MODULE.SIZE)
            for column in range(MODULE.SIZE)
            if hook_labels[row][column] == hook
        }
        assert len(values) == 1
        assignment[hook] = values.pop()
    return tuple(assignment)


def test_hook_partition_has_the_required_odd_areas() -> None:
    layout = MODULE.hook_layout(MODULE.KNOWN_ORIENTATIONS)
    assert tuple(
        sum(cell == hook for row in layout for cell in row)
        for hook in range(1, MODULE.SIZE + 1)
    ) == tuple(2 * hook - 1 for hook in range(1, MODULE.SIZE + 1))
    assert MODULE.assign_digits(layout, MODULE.DIGIT_BY_HOOK)[0] == (5,) * MODULE.SIZE


def test_line_gcd_uses_separate_contiguous_runs() -> None:
    # The two groups are 55 and 55, whose GCD is 55.
    assert MODULE.line_gcd((5,) * 9, 0b001100011) == 55
    # An empty line has no decimal run and cannot satisfy a positive clue.
    assert MODULE.line_gcd((5,) * 9, 0) == 0


def test_all_capacity_compatible_assignments_are_filtered_by_the_clues() -> None:
    layout = MODULE.hook_layout(MODULE.KNOWN_ORIENTATIONS)
    assert len(MODULE.feasible_digit_assignments()) == 2_880
    candidates = MODULE.candidate_digit_assignments(layout)
    assert candidates == (
        (0, 1, 2, 3, 4, 6, 7, 9, 8, 5),
        MODULE.DIGIT_BY_HOOK,
    )


def test_exact_search_reconstructs_one_valid_filling_and_answer() -> None:
    solutions = MODULE.solve()
    assert len(solutions) == 1
    solution = solutions[0]
    assert solution.row_masks == EXPECTED_MASKS
    assert assignment_in_solution(solution) == MODULE.DIGIT_BY_HOOK
    assert MODULE.valid_filling(solution.labels, solution.row_masks)
    assert MODULE.empty_component_sizes(solution.row_masks) == (1, 1, 1, 1, 1, 2, 3, 3, 3, 6, 6, 8)
    assert MODULE.answer_from_masks(solution.row_masks) == 15_552


def test_invalid_inputs_are_rejected() -> None:
    with pytest.raises(ValueError, match="eight orientations"):
        MODULE.hook_layout(("NW",) * 7)
    with pytest.raises(ValueError, match="permutation"):
        MODULE.assign_digits(MODULE.hook_layout(MODULE.KNOWN_ORIENTATIONS), (0,) * 10)
    with pytest.raises(ValueError, match="positive"):
        MODULE.valid_line_masks((1,) * MODULE.SIZE, 0)
    with pytest.raises(ValueError, match="nine row masks"):
        MODULE.column_masks_from_rows(())
