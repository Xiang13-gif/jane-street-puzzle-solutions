"""Solve the symmetric stopping-game equilibrium in Robot Long Jump.

The standard-library :class:`decimal.Decimal` keeps the threshold calculation
reproducible to substantially more than the nine places requested by the
puzzle.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP, localcontext


ZERO = Decimal("0")
ONE = Decimal("1")
TWO = Decimal("2")
THREE = Decimal("3")
SIX = Decimal("6")
WORKING_PRECISION = 80


@dataclass(frozen=True)
class EquilibriumReport:
    """Numerical checks for the threshold strategy."""

    threshold: Decimal
    positive_probability: Decimal
    zero_probability: Decimal
    boundary_advantage: Decimal
    largest_continue_advantage: Decimal
    smallest_stop_advantage: Decimal


def _validate_threshold(threshold: Decimal) -> None:
    """Raise ``ValueError`` unless ``threshold`` is strictly between zero and one."""
    if not ZERO < threshold < ONE:
        raise ValueError("threshold must lie strictly between 0 and 1")


def threshold_residual(threshold: Decimal) -> Decimal:
    """Return the indifference equation's residual at a proposed threshold.

    If ``a`` is the first running position at which a robot jumps, equilibrium
    indifference gives

    ``a = exp(a) * (1-a)^2 * (2+a) / 3``.
    """
    _validate_threshold(threshold)
    with localcontext() as context:
        context.prec = max(context.prec, WORKING_PRECISION)
        remainder = ONE - threshold
        return +(threshold - threshold.exp() * remainder * remainder * (TWO + threshold) / THREE)


def solve_threshold(precision: int = 60) -> Decimal:
    """Find the unique equilibrium threshold by monotone bisection.

    ``precision`` is the requested number of reliable significant decimal
    digits; additional guard digits are used internally.
    """
    if precision < 10:
        raise ValueError("precision must be at least 10")
    with localcontext() as context:
        context.prec = precision + 20
        lower, upper = ZERO, ONE
        # The residual is negative at zero and positive at one.  Its right-hand
        # side is strictly decreasing on (0, 1), so this bracket has one root.
        for _ in range(4 * precision):
            midpoint = (lower + upper) / TWO
            if threshold_residual(midpoint) > ZERO:
                upper = midpoint
            else:
                lower = midpoint
        return +((lower + upper) / TWO)


def solve_threshold_newton(iterations: int = 16, precision: int = 60) -> Decimal:
    """Independently recompute the threshold with Newton's method.

    This is used as a numerical cross-check on the bisection implementation.
    """
    if iterations < 1:
        raise ValueError("iterations must be positive")
    if precision < 10:
        raise ValueError("precision must be at least 10")
    with localcontext() as context:
        context.prec = precision + 20
        value = Decimal("0.4")
        for _ in range(iterations):
            polynomial = value**3 - THREE * value + TWO
            residual = value - value.exp() * polynomial / THREE
            derivative = ONE - value.exp() * (
                polynomial + THREE * value * value - THREE
            ) / THREE
            value -= residual / derivative
        _validate_threshold(value)
        return +value


def _parameters(threshold: Decimal | None = None) -> tuple[Decimal, Decimal, Decimal, Decimal]:
    """Return ``(a, q, exp(a), m)`` for a valid threshold.

    Here ``q = 1-a`` and ``m`` is the probability that an attempt earns a
    positive score under the threshold strategy.
    """
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        a = solve_threshold() if threshold is None else threshold
        _validate_threshold(a)
        q = ONE - a
        density = a.exp()
        positive = density * q
        return +a, +q, +density, +positive


def positive_probability(threshold: Decimal | None = None) -> Decimal:
    """Return the chance an attempt makes a positive score under threshold play."""
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        return +_parameters(threshold)[3]


def zero_probability(threshold: Decimal | None = None) -> Decimal:
    """Return the chance an attempt overshoots before it jumps."""
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        return +(ONE - positive_probability(threshold))


def positive_probability_by_series(
    threshold: Decimal | None = None, terms: int = 24
) -> Decimal:
    """Sum a renewal-series calculation of the positive-score probability.

    The term with index ``k`` is the contribution from a takeoff after
    ``k + 1`` running advances.  This independently reproduces
    ``(1-a) exp(a)`` as the number of terms grows.
    """
    if terms < 1:
        raise ValueError("terms must be positive")
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        a, q, _, _ = _parameters(threshold)
        term = ONE
        total = ZERO
        for index in range(terms):
            if index:
                term *= a / Decimal(index)
            total += term
        return +(q * total)


def score_cdf(score: Decimal, threshold: Decimal | None = None) -> Decimal:
    """Return the terminal-score CDF under the threshold strategy.

    The distribution has an atom at zero and a continuous part on ``[a, 2]``.
    Values outside the support are handled as ordinary CDF endpoints.
    """
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        a, q, density, positive = _parameters(threshold)
        if score < ZERO:
            return ZERO
        zero = ONE - positive
        if score < a:
            return +zero
        if score <= ONE:
            return +(zero + density * (score - a) ** 2 / TWO)
        if score <= ONE + a:
            return +(zero + density * q * q / TWO + positive * (score - ONE))
        if score < TWO:
            return +(ONE - density * (TWO - score) ** 2 / TWO)
        return ONE


def integrated_cdf(score: Decimal, threshold: Decimal | None = None) -> Decimal:
    """Return ``integral_0^score score_cdf(t) dt`` for ``0 <= score <= 2``."""
    if not ZERO <= score <= TWO:
        raise ValueError("score must lie in [0, 2]")
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        a, q, density, positive = _parameters(threshold)
        zero = ONE - positive
        if score <= a:
            return +(zero * score)
        at_one = zero + density * q**3 / SIX
        if score <= ONE:
            return +(zero * score + density * (score - a) ** 3 / SIX)
        base = zero + density * q * q / TWO
        offset = score - ONE
        if score <= ONE + a:
            return +(at_one + base * offset + positive * offset * offset / TWO)
        at_one_plus_a = at_one + base * a + positive * a * a / TWO
        tail_offset = score - (ONE + a)
        return +(
            at_one_plus_a
            + tail_offset
            - density * (q**3 - (q - tail_offset) ** 3) / SIX
        )


def jump_value(position: Decimal, threshold: Decimal | None = None) -> Decimal:
    """Return the signed one-round payoff from jumping immediately at ``position``."""
    if not ZERO <= position <= ONE:
        raise ValueError("position must lie in [0, 1]")
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        return +(TWO * (integrated_cdf(position + ONE, threshold) - integrated_cdf(position, threshold)) - ONE)


def continuation_value(position: Decimal, threshold: Decimal | None = None) -> Decimal:
    """Return the signed payoff from waiting one more running advance.

    This value assumes that all later decisions use the equilibrium threshold.
    """
    if not ZERO <= position <= ONE:
        raise ValueError("position must lie in [0, 1]")
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        a, q, density, positive = _parameters(threshold)
        at_boundary = jump_value(a, a)
        if position <= a:
            return +(-positive + (at_boundary + positive) * (a - position).exp())

        offset = position - a
        # An antiderivative of J(a+r)-J(a), obtained from the score CDF.
        primitive = lambda r: (
            q * r * r
            - q * q * r * r / TWO
            + q * r**3 / THREE
            - r**4 / SIX
        )
        future_jumps = (q - offset) * at_boundary + density * (
            primitive(q) - primitive(offset)
        )
        return +(future_jumps - position * positive)


def jump_advantage(position: Decimal, threshold: Decimal | None = None) -> Decimal:
    """Return immediate-jump value minus one-more-advance value at ``position``."""
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        return +(jump_value(position, threshold) - continuation_value(position, threshold))


def equilibrium_report(samples: int = 200) -> EquilibriumReport:
    """Check indifference at the threshold and action signs on a fixed mesh."""
    if samples < 2:
        raise ValueError("samples must be at least 2")
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        a = solve_threshold()
        continue_advantages = [
            jump_advantage(a * Decimal(index) / Decimal(samples), a)
            for index in range(samples)
        ]
        stop_advantages = [
            jump_advantage(
                a + (ONE - a) * Decimal(index) / Decimal(samples), a
            )
            for index in range(1, samples + 1)
        ]
        return EquilibriumReport(
            threshold=a,
            positive_probability=positive_probability(a),
            zero_probability=zero_probability(a),
            boundary_advantage=jump_advantage(a, a),
            largest_continue_advantage=max(continue_advantages),
            smallest_stop_advantage=min(stop_advantages),
        )


def answer(places: int = 9) -> Decimal:
    """Return the requested zero-score probability rounded to ``places`` decimals."""
    if places < 0:
        raise ValueError("places must be nonnegative")
    with localcontext() as context:
        context.prec = WORKING_PRECISION
        unit = ONE.scaleb(-places)
        return +zero_probability().quantize(unit, rounding=ROUND_HALF_UP)


def main() -> None:
    """Print the equilibrium threshold and the requested rounded probability."""
    report = equilibrium_report()
    print(f"threshold = {report.threshold:.12f}")
    print(f"positive-score probability = {report.positive_probability:.12f}")
    print(f"zero-score probability = {report.zero_probability:.12f}")
    print(f"boundary jump advantage = {report.boundary_advantage:.3E}")
    print(f"answer = {answer():.9f}")


if __name__ == "__main__":
    main()
