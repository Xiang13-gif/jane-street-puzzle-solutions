"""Exact optimization and numerical cross-checks for *Single-Cross 2*.

The puzzle is translation-invariant, so a segment's initial point is sampled
from one unit cube and its direction is sampled uniformly from the sphere.
For lengths at most one, the directional average has a closed form.  A
change-of-variables bound proves every longer length is worse.  The module
also supplies dependency-free Gauss--Legendre spherical quadrature as a
separate deterministic cross-check of that conclusion.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, localcontext
from functools import lru_cache
from math import cos, pi, sin, sqrt


ZERO = Decimal(0)
ONE = Decimal(1)
TWO = Decimal(2)
THREE = Decimal(3)
FOUR = Decimal(4)
SIX = Decimal(6)
NINE = Decimal(9)
SIXTEEN = Decimal(16)
FIFTY_FOUR = Decimal(54)
TWO_HUNDRED_FIFTY_SIX = Decimal(256)


@dataclass(frozen=True)
class TailScan:
    """A deterministic numerical corroboration over the possible tail range."""

    largest_sample: float
    largest_probability: float
    samples: int
    quadrature_order: int


def _arctan_inverse(inverse: int, precision: int) -> Decimal:
    """Return ``atan(1 / inverse)`` using an alternating Decimal series."""
    if inverse <= 0:
        raise ValueError("inverse must be positive")
    with localcontext() as context:
        context.prec = precision + 12
        reciprocal = ONE / Decimal(inverse)
        squared = reciprocal * reciprocal
        term = reciprocal
        total = term
        denominator = 3
        sign = -1
        tolerance = Decimal(10) ** (-(precision + 4))
        while abs(term) / denominator > tolerance:
            term *= squared
            contribution = term / denominator
            total = total - contribution if sign < 0 else total + contribution
            sign *= -1
            denominator += 2
        return +total


@lru_cache(maxsize=None)
def decimal_pi(precision: int = 60) -> Decimal:
    """Compute pi with Machin's formula to at least ``precision`` digits."""
    if precision < 16:
        raise ValueError("precision must be at least 16")
    with localcontext() as context:
        context.prec = precision + 12
        value = SIXTEEN * _arctan_inverse(5, precision + 8) - FOUR * _arctan_inverse(239, precision + 8)
        return +value


def short_length_probability(length: Decimal, precision: int = 60) -> Decimal:
    """Return the exact orientation-averaged probability for ``0 <= D <= 1``.

    For a unit vector with absolute coordinates ``(a, b, c)``, only one
    coordinate can cross a grid plane when ``D <= 1``.  Averaging the three
    possible crossed coordinates gives the cubic used here.
    """
    if length < ZERO or length > ONE:
        raise ValueError("the short-length formula requires 0 <= D <= 1")
    with localcontext() as context:
        context.prec = precision + 12
        pi_value = decimal_pi(precision + 8)
        result = THREE * length / TWO - FOUR * length * length / pi_value + THREE * length * length * length / (FOUR * pi_value)
        return +result


def optimal_length(precision: int = 60) -> Decimal:
    """Return the unique maximizer of the closed-form short-length cubic."""
    if precision < 16:
        raise ValueError("precision must be at least 16")
    with localcontext() as context:
        context.prec = precision + 12
        pi_value = decimal_pi(precision + 8)
        discriminant = TWO_HUNDRED_FIFTY_SIX - FIFTY_FOUR * pi_value
        return +(SIXTEEN - discriminant.sqrt()) / NINE


def optimal_probability(precision: int = 60) -> Decimal:
    """Return the exact-cubic probability at :func:`optimal_length`."""
    return short_length_probability(optimal_length(precision + 8), precision + 8)


def long_length_upper_bound(length: Decimal, precision: int = 60) -> Decimal:
    """Return a rigorous upper bound for the probability when ``D >= 1``.

    Write the term in which the first coordinate supplies the unique crossing
    in displacement coordinates ``(w, x, y) = D * (a, b, c)``.  Changing the
    first-octant sphere integral from ``(b, c)`` to ``(x, y)`` gives the area
    factor ``1 / (D*w)``.  Since the triangular one-crossing factor satisfies
    ``c(w) / w <= 1`` and the two zero-crossing factors are supported in the
    unit square, the three symmetric terms total at most ``3 / (2*pi*D)``.
    """
    if length < ONE:
        raise ValueError("the long-length bound requires D >= 1")
    with localcontext() as context:
        context.prec = precision + 12
        return +(THREE / (TWO * decimal_pi(precision + 8) * length))


def _zero_crossing_probability(displacement: float) -> float:
    """Return the chance that one coordinate crosses no integer plane."""
    return max(0.0, 1.0 - displacement)


def _one_crossing_probability(displacement: float) -> float:
    """Return the chance that one coordinate crosses exactly one plane."""
    return max(0.0, 1.0 - abs(displacement - 1.0))


def directional_probability(length: float, direction: tuple[float, float, float]) -> float:
    """Return the conditional single-cross probability for one direction.

    The three coordinates are independent after conditioning on direction,
    because the start point is uniform modulo one in each coordinate.
    """
    if length < 0.0:
        raise ValueError("length must be non-negative")
    a, b, c = (length * abs(value) for value in direction)
    first = _one_crossing_probability(a) * _zero_crossing_probability(b) * _zero_crossing_probability(c)
    second = _one_crossing_probability(b) * _zero_crossing_probability(a) * _zero_crossing_probability(c)
    third = _one_crossing_probability(c) * _zero_crossing_probability(a) * _zero_crossing_probability(b)
    return first + second + third


@lru_cache(maxsize=None)
def gauss_legendre_nodes_weights(order: int) -> tuple[tuple[float, float], ...]:
    """Return nodes and weights for Gauss--Legendre integration on ``[-1, 1]``."""
    if order < 2:
        raise ValueError("quadrature order must be at least two")
    pairs: list[tuple[float, float]] = []
    for index in range(1, (order + 1) // 2 + 1):
        root = cos(pi * (index - 0.25) / (order + 0.5))
        while True:
            current, previous = 1.0, 0.0
            for degree in range(1, order + 1):
                before_previous = previous
                previous = current
                current = ((2 * degree - 1) * root * previous - (degree - 1) * before_previous) / degree
            derivative = order * (root * current - previous) / (root * root - 1.0)
            next_root = root - current / derivative
            if abs(next_root - root) < 1e-15:
                root = next_root
                break
            root = next_root
        weight = 2.0 / ((1.0 - root * root) * derivative * derivative)
        if abs(root) < 1e-14:
            # An odd-order rule has a single central root, not a duplicated
            # ``-0``/``+0`` pair.
            pairs.append((0.0, weight))
        else:
            pairs.append((-root, weight))
            pairs.append((root, weight))
    return tuple(sorted(pairs))


@lru_cache(maxsize=None)
def first_octant_quadrature(order: int) -> tuple[tuple[tuple[float, float, float], float], ...]:
    """Return weighted unit directions whose weights sum to one.

    The polar and azimuthal angles are both integrated over the first octant;
    the factor ``2 / pi`` converts surface area to the conditional uniform
    distribution on that octant.
    """
    nodes = gauss_legendre_nodes_weights(order)
    directions: list[tuple[tuple[float, float, float], float]] = []
    for node_theta, weight_theta in nodes:
        theta = (node_theta + 1.0) * pi / 4.0
        sine_theta, cosine_theta = sin(theta), cos(theta)
        for node_phi, weight_phi in nodes:
            phi = (node_phi + 1.0) * pi / 4.0
            direction = (sine_theta * cos(phi), sine_theta * sin(phi), cosine_theta)
            weight = weight_theta * weight_phi * pi * sine_theta / 8.0
            directions.append((direction, weight))
    return tuple(directions)


def probability_by_quadrature(length: float, order: int = 96) -> float:
    """Numerically average :func:`directional_probability` over directions."""
    if length < 0.0:
        raise ValueError("length must be non-negative")
    return sum(weight * directional_probability(length, direction) for direction, weight in first_octant_quadrature(order))


def tail_scan(samples: int = 72, quadrature_order: int = 96) -> TailScan:
    """Numerically corroborate the exact bound on ``[1, sqrt(6)]``.

    A successful single cross puts the endpoints in face-adjacent unit cubes,
    so their coordinate differences have magnitudes below ``(2, 1, 1)`` in
    some order.  Thus no length at least ``sqrt(6)`` can succeed.  This is a
    deterministic cross-check of the analytic long-length bound.
    """
    if samples < 2:
        raise ValueError("at least two tail samples are required")
    endpoint = sqrt(6.0)
    best_length, best_probability = 1.0, probability_by_quadrature(1.0, quadrature_order)
    for index in range(1, samples):
        length = 1.0 + (endpoint - 1.0) * index / (samples - 1)
        probability = probability_by_quadrature(length, quadrature_order)
        if probability > best_probability:
            best_length, best_probability = length, probability
    return TailScan(best_length, best_probability, samples, quadrature_order)


def answer(places: int = 10) -> tuple[str, str]:
    """Return the requested comma-separated values rounded to significant digits."""
    if places < 1:
        raise ValueError("places must be positive")
    length = optimal_length(places + 20)
    probability = optimal_probability(places + 20)
    return format(float(length), f".{places}g"), format(float(probability), f".{places}g")


def main() -> None:
    """Print the exact short-range optimum and a reproducible tail check."""
    length, probability = answer()
    scan = tail_scan()
    print(f"answer = {length},{probability}")
    print(f"tail scan maximum = D={scan.largest_sample:.12g}, P={scan.largest_probability:.12g}")


if __name__ == "__main__":
    main()
