"""Deterministic checks for the Lesses More implementation."""

import importlib.util
from pathlib import Path
import sys

SPEC = importlib.util.spec_from_file_location(
    "lesses_more_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def _matrix_product(
    left: tuple[tuple[int, int, int], ...],
    right: tuple[tuple[int, int, int], ...],
) -> tuple[tuple[int, int, int], ...]:
    """Return the composition ``left @ right`` for 3-by-3 integer matrices."""
    return tuple(
        tuple(sum(left[row][index] * right[index][column] for index in range(3)) for column in range(3))
        for row in range(3)
    )


def _matrix_power(
    matrix: tuple[tuple[int, int, int], ...], exponent: int
) -> tuple[tuple[int, int, int], ...]:
    """Return a non-negative integer power of a 3-by-3 matrix."""
    result = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for _ in range(exponent):
        result = _matrix_product(matrix, result)
    return result


def test_small_exact_orbit() -> None:
    assert MODULE.step((0, 1, 2, 3)) == (1, 1, 1, 3)
    assert MODULE.square_count((0, 1, 2, 3)) == 6
    assert MODULE.square_count((0, 0, 0, 0)) == 1


def test_invalid_corner_lists_are_rejected() -> None:
    for values in ((1, 2, 3), (1, 2, 3, 4, 5), (0, 1, 2, -1)):
        try:
            MODULE.step(values)
        except ValueError:
            pass
        else:
            raise AssertionError(f"{values!r} should be rejected")


def test_tribonacci_construction_and_branch_step() -> None:
    assert MODULE.answer_from_tribonacci() == MODULE.ANSWER
    assert MODULE.normalized_branch_step(MODULE.ANSWER[:3]) == (
        7_256_527,
        3_311_233,
        1_166_220,
    )
    try:
        MODULE.branch_predecessor(MODULE.ANSWER[:3], 1)
    except ValueError:
        pass
    else:
        raise AssertionError("the unscaled branch predecessor should fail parity")
    assert MODULE.branch_predecessor(MODULE.ANSWER[:3], 2) == MODULE.NEXT_BRANCH_CANDIDATE[:3]


def test_stored_inverse_matrices_match_the_four_branch_words() -> None:
    type_one = ((1, 0, -1), (1, -1, -1), (0, 1, -2))
    type_two = ((0, 1, 0), (-1, 1, 1), (-1, 2, -1))
    cases = (
        (_matrix_power(type_one, MODULE.BRANCH_DEPTH), MODULE.BRANCH_ONE_INVERSE),
        (_matrix_product(_matrix_power(type_one, MODULE.BRANCH_DEPTH - 1), type_two), MODULE.BRANCH_TWO_INVERSE),
        (_matrix_power(type_one, MODULE.MINIMUM_DEPTH), MODULE.MINIMUM_ONE_INVERSE),
        (_matrix_product(_matrix_power(type_one, MODULE.MINIMUM_DEPTH - 1), type_two), MODULE.MINIMUM_TWO_INVERSE),
    )
    scaled_identity = ((MODULE.BRANCH_DENOMINATOR, 0, 0), (0, MODULE.BRANCH_DENOMINATOR, 0), (0, 0, MODULE.BRANCH_DENOMINATOR))
    for forward, inverse in cases:
        assert _matrix_product(forward, inverse) == scaled_identity
        assert _matrix_product(inverse, forward) == scaled_identity


def test_final_answer_and_one_more_branch_step() -> None:
    facts = MODULE.verification_snapshot()
    assert max(MODULE.ANSWER) <= MODULE.MAX_INPUT
    assert facts["squares"] == 44
    assert facts["sum"] == 13_980_895
    assert facts["next_squares"] == 45
    assert max(MODULE.NEXT_BRANCH_CANDIDATE) > MODULE.MAX_INPUT


def test_global_branch_certificate_proves_maximum_and_minimum_sum() -> None:
    assert MODULE.no_45_square_start_under_cap() is True
    assert MODULE.minimum_sum_maximal_start() == MODULE.ANSWER
