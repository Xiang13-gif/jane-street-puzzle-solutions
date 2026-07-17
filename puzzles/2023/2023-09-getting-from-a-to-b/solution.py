"""Exact search certificate for the September 2023 ``Getting from a to b`` puzzle.

The public functions work with a factorization of ``n`` rather than factoring a
possibly very large answer.  This is both faster and a closer match to the
number-theoretic derivation in the accompanying notes.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from itertools import permutations
from math import gcd, isqrt
from typing import Dict, Iterable, Iterator, Mapping, Sequence, Tuple


TARGET_REPRESENTATIONS = 2023


Factorization = Tuple[Tuple[int, int], ...]


@dataclass(frozen=True)
class Candidate:
    """One smallest representative of a feasible exponent structure."""

    value: int
    factorization: Factorization
    exponent_gcd: int
    nh_factorization: Factorization
    representation_count: int


def factor_integer(value: int) -> Dict[int, int]:
    """Return the prime factorization of a positive integer.

    The target search factors only small integers (at most 2023), so simple
    trial division is sufficient and keeps the implementation dependency-free.
    """

    if value < 1:
        raise ValueError("value must be a positive integer")

    remaining = value
    factors: Dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            remaining //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if remaining > 1:
        factors[remaining] = factors.get(remaining, 0) + 1
    return factors


def factorization_value(factors: Mapping[int, int]) -> int:
    """Build an integer from a prime-to-positive-exponent mapping."""

    value = 1
    for prime, exponent in factors.items():
        if prime < 2 or exponent < 1:
            raise ValueError("factorizations need primes with positive exponents")
        value *= prime**exponent
    return value


def exponent_gcd(factors: Mapping[int, int]) -> int:
    """Return the gcd of the positive exponents in a factorization."""

    if not factors:
        raise ValueError("a factorization must not be empty")
    result = 0
    for exponent in factors.values():
        if exponent < 1:
            raise ValueError("exponents must be positive")
        result = gcd(result, exponent)
    return result


def nh_factorization(factors: Mapping[int, int]) -> Dict[int, int]:
    """Factor ``n*h``, where ``h`` is the gcd of the exponents of ``n``."""

    result = dict(factors)
    for prime, exponent in factor_integer(exponent_gcd(factors)).items():
        result[prime] = result.get(prime, 0) + exponent
    return result


def representation_count_from_factorization(factors: Mapping[int, int]) -> int:
    """Count signed nonzero integer pairs ``(a, b)`` with ``a**b = n**n``.

    ``factors`` is the prime factorization of an integer ``n > 1``.  The
    formula is derived in the documentation: if ``n*h`` has 2-adic exponent
    ``alpha`` and odd-prime exponents ``f_p``, the count is

    ``(2*alpha + 1) * product(f_p + 1)``.
    """

    expanded = nh_factorization(factors)
    alpha = expanded.pop(2, 0)
    odd_divisor_count = 1
    for exponent in expanded.values():
        odd_divisor_count *= exponent + 1
    return (2 * alpha + 1) * odd_divisor_count


def representation_count(n: int) -> int:
    """Count representations for a small positive integer ``n > 1``.

    This convenience wrapper uses trial division, so the target answer should
    be checked through :func:`representation_count_from_factorization` instead.
    """

    if n <= 1:
        raise ValueError("n must be greater than 1")
    return representation_count_from_factorization(factor_integer(n))


def divisors(value: int) -> Tuple[int, ...]:
    """Return the positive divisors of ``value`` in increasing order."""

    if value < 1:
        raise ValueError("value must be positive")
    lower = []
    upper = []
    for divisor in range(1, isqrt(value) + 1):
        if value % divisor == 0:
            lower.append(divisor)
            if divisor * divisor != value:
                upper.append(value // divisor)
    return tuple(lower + list(reversed(upper)))


def multiplicative_partitions(value: int, minimum: int = 2) -> Iterator[Tuple[int, ...]]:
    """Yield unordered multiplicative partitions with factors at least two."""

    if value < minimum:
        return
    yield (value,)
    for divisor in range(minimum, isqrt(value) + 1):
        if value % divisor == 0:
            for tail in multiplicative_partitions(value // divisor, divisor):
                yield (divisor,) + tail


def target_shapes(target: int) -> Tuple[Tuple[int, Tuple[int, ...]], ...]:
    """Return possible ``(alpha, odd exponents)`` shapes for a positive target.

    A shape describes the factorization of ``n*h`` compatible with the count:
    ``alpha`` is the exponent of 2 and every item in ``odd exponents`` is an
    exponent of one odd prime.  The latter are kept in increasing order.
    """

    if target < 1:
        raise ValueError("the representation target must be positive")

    shapes = []
    for two_factor in divisors(target):
        if two_factor % 2 == 0:
            continue
        alpha = (two_factor - 1) // 2
        odd_product = target // two_factor
        if odd_product == 1:
            shapes.append((alpha, ()))
            continue
        for partition in multiplicative_partitions(odd_product):
            shapes.append((alpha, tuple(factor - 1 for factor in partition)))
    return tuple(sorted(set(shapes)))


def _smallest_odd_primes_not_in(excluded: Iterable[int], count: int) -> Tuple[int, ...]:
    """Return the first ``count`` odd primes outside ``excluded``."""

    excluded_set = set(excluded)
    result = []
    candidate = 3
    while len(result) < count:
        if candidate not in excluded_set and factor_integer(candidate) == {candidate: 1}:
            result.append(candidate)
        candidate += 2
    return tuple(result)


def _subtract_assignment(values: Sequence[int], assignment: Sequence[int]) -> Tuple[int, ...]:
    """Remove the multiset ``assignment`` from the multiset ``values``."""

    remaining = Counter(values)
    remaining.subtract(assignment)
    if any(count < 0 for count in remaining.values()):
        raise ValueError("assignment is not a submultiset of values")
    output = []
    for value, count in remaining.items():
        output.extend([value] * count)
    return tuple(output)


def _make_candidate(
    target: int,
    h: int,
    alpha: int,
    odd_exponents: Sequence[int],
    odd_h_primes: Sequence[int],
    assignment: Sequence[int],
) -> Candidate | None:
    """Build the minimum candidate for one exact structural assignment."""

    h_factors = factor_integer(h)
    base_factors: Dict[int, int] = {}

    two_power_in_h = h_factors.get(2, 0)
    if two_power_in_h:
        if alpha < two_power_in_h:
            return None
        if alpha > two_power_in_h:
            exponent = alpha - two_power_in_h
            if exponent % h:
                return None
            base_factors[2] = exponent
    elif alpha:
        if alpha % h:
            return None
        base_factors[2] = alpha

    for prime, f_exponent in zip(odd_h_primes, assignment):
        h_exponent = h_factors[prime]
        if f_exponent < h_exponent:
            return None
        base_exponent = f_exponent - h_exponent
        if base_exponent:
            if base_exponent % h:
                return None
            base_factors[prime] = base_exponent

    remaining_exponents = _subtract_assignment(odd_exponents, assignment)
    if any(exponent % h for exponent in remaining_exponents):
        return None

    external_primes = _smallest_odd_primes_not_in(
        h_factors, len(remaining_exponents)
    )
    for prime, exponent in zip(
        external_primes, sorted(remaining_exponents, reverse=True)
    ):
        base_factors[prime] = exponent

    if not base_factors or exponent_gcd(base_factors) != h:
        return None
    if representation_count_from_factorization(base_factors) != target:
        return None

    final_factorization = tuple(sorted(base_factors.items()))
    return Candidate(
        value=factorization_value(base_factors),
        factorization=final_factorization,
        exponent_gcd=h,
        nh_factorization=tuple(sorted(nh_factorization(base_factors).items())),
        representation_count=target,
    )


def structural_minima(target: int = TARGET_REPRESENTATIONS) -> Tuple[Candidate, ...]:
    """Enumerate the minimum integer from every feasible target structure.

    For a fixed factorization pattern of ``n*h``, the gcd ``h`` cannot exceed
    its largest exponent.  The routine therefore checks finitely many ``h``.
    Each prime dividing ``h`` must occupy an exponent slot; every remaining
    base prime is replaced by the smallest available odd prime, with larger
    exponents assigned to smaller primes.  That replacement can only decrease
    ``n``, so one record per structure is enough for a least-value proof.
    """

    records = set()
    for alpha, odd_exponents in target_shapes(target):
        bound = max((alpha,) + tuple(odd_exponents))
        for h in range(1, bound + 1):
            h_factors = factor_integer(h)
            odd_h_primes = tuple(prime for prime in h_factors if prime != 2)
            if len(odd_h_primes) > len(odd_exponents):
                continue
            assignments = set(permutations(odd_exponents, len(odd_h_primes)))
            for assignment in assignments:
                candidate = _make_candidate(
                    target,
                    h,
                    alpha,
                    odd_exponents,
                    odd_h_primes,
                    assignment,
                )
                if candidate is not None:
                    records.add(candidate)
    return tuple(
        sorted(records, key=lambda candidate: (candidate.value, candidate.factorization))
    )


def least_candidate(target: int = TARGET_REPRESENTATIONS) -> Candidate:
    """Return the least positive integer with exactly ``target`` representations."""

    candidates = structural_minima(target)
    if not candidates:
        raise ValueError("no candidate was found")
    return candidates[0]


def format_factorization(factors: Sequence[Tuple[int, int]]) -> str:
    """Format a factorization compactly for command-line output."""

    return " * ".join(
        str(prime) if exponent == 1 else f"{prime}^{exponent}"
        for prime, exponent in factors
    )


def main() -> None:
    """Print the exact least-row certificate for the documented target."""

    candidates = structural_minima()
    answer = candidates[0]
    print(f"least n: {answer.value}")
    print(f"factorization: {format_factorization(answer.factorization)}")
    print(f"gcd of exponents h: {answer.exponent_gcd}")
    print(f"n*h: {format_factorization(answer.nh_factorization)}")
    print(f"representations: {answer.representation_count}")
    print(f"structural minima checked: {len(candidates)}")


if __name__ == "__main__":
    main()
