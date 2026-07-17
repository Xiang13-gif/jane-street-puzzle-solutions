"""Deterministic checks for the ``Getting from a to b`` certificate."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest


MODULE_PATH = Path(__file__).with_name("solution.py")
SPEC = importlib.util.spec_from_file_location("getting_from_a_to_b_solution", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
solution = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = solution
SPEC.loader.exec_module(solution)


def direct_count_for_tiny_n(n: int) -> int:
    """Directly enumerate positive exponents and signed bases for tiny ``n``."""

    target = n**n
    pairs = []
    for base in range(-target, target + 1):
        if base == 0:
            continue
        for exponent in range(1, target + 1):
            if base**exponent == target:
                pairs.append((base, exponent))
    return len(pairs)


@pytest.mark.parametrize(
    ("n", "expected"),
    [(2, 3), (3, 2), (4, 7)],
)
def test_formula_matches_direct_signed_enumeration(n: int, expected: int) -> None:
    assert direct_count_for_tiny_n(n) == expected
    assert solution.representation_count(n) == expected


def test_target_shapes_are_the_complete_2023_factor_split() -> None:
    assert solution.target_shapes(2023) == (
        (0, (6, 16, 16)),
        (0, (6, 288)),
        (0, (16, 118)),
        (0, (2022,)),
        (3, (16, 16)),
        (3, (288,)),
        (8, (6, 16)),
        (8, (118,)),
        (59, (16,)),
        (144, (6,)),
        (1011, ()),
    )


def test_smallest_available_odd_primes_do_not_treat_prime_powers_as_primes() -> None:
    assert solution._smallest_odd_primes_not_in({3, 5, 7}, 3) == (11, 13, 17)


def test_exact_structural_search_returns_six_minima() -> None:
    candidates = solution.structural_minima()
    assert len(candidates) == 6
    assert all(candidate.representation_count == 2023 for candidate in candidates)
    assert candidates == tuple(sorted(candidates, key=lambda candidate: candidate.value))


def test_least_candidate_and_its_count() -> None:
    answer = solution.least_candidate()
    assert answer.value == 26_273_633_422_851_562_500
    assert answer.factorization == ((2, 2), (3, 16), (5, 16))
    assert answer.exponent_gcd == 2
    assert answer.nh_factorization == ((2, 3), (3, 16), (5, 16))
    assert solution.representation_count_from_factorization(dict(answer.factorization)) == 2023


@pytest.mark.parametrize(
    ("target", "expected"),
    [(3, 2), (5, 27), (7, 4), (15, 162), (21, 36), (27, 225)],
)
def test_structural_search_matches_small_row_by_row_search(
    target: int, expected: int
) -> None:
    assert solution.least_candidate(target).value == expected
    assert next(
        n for n in range(2, expected + 1) if solution.representation_count(n) == target
    ) == expected


@pytest.mark.parametrize("bad", [0, -1])
def test_invalid_integer_inputs_are_rejected(bad: int) -> None:
    with pytest.raises(ValueError):
        solution.factor_integer(bad)
    with pytest.raises(ValueError):
        solution.representation_count(bad)


def test_even_targets_are_supported_by_the_generic_search() -> None:
    assert solution.target_shapes(2) == ((0, (1,)),)
    assert solution.least_candidate(2).value == 3
    assert solution.least_candidate(4).value == 15
