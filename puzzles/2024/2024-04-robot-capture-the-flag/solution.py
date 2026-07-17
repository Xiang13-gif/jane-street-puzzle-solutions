"""One-dimensional minimax calculation for Robot Capture-the-Flag."""

from __future__ import annotations

from math import acos, asin, pi, sqrt


def _validate_distance(distance: float) -> None:
    """Raise ``ValueError`` unless a distance is in the unit-radius interval."""

    if not 0.0 <= distance <= 1.0:
        raise ValueError("distances must lie in [0, 1]")


def best_response_radius(flag_radius: float, erin_distance: float) -> float:
    """Return Aaron's best radial move length away from the measure-zero boundary case."""

    _validate_distance(flag_radius)
    _validate_distance(erin_distance)
    if flag_radius <= erin_distance / 2:
        return 0.0
    return sqrt(erin_distance * (2 * flag_radius - erin_distance))


def conditional_win_probability(flag_radius: float, erin_distance: float) -> float:
    """Return Aaron's optimal angular win probability conditional on the flag radius.

    The equality case ``flag_radius == erin_distance / 2`` has probability zero
    in the continuous model; its limiting value one half is used here.
    """

    _validate_distance(flag_radius)
    _validate_distance(erin_distance)
    if flag_radius < erin_distance / 2:
        return 1.0
    if flag_radius == erin_distance / 2:
        return 0.5
    threshold = sqrt(erin_distance * (2 * flag_radius - erin_distance)) / flag_radius
    return acos(max(-1.0, min(1.0, threshold))) / pi


def win_probability(erin_distance: float) -> float:
    """Return Aaron's optimized win probability against Erin's fixed distance.

    This is the closed form obtained by integrating the conditional probability
    against the unit disk's radial density ``2r``. At zero it uses the limiting
    supremum, which does not affect the unique interior minimizer.
    """

    _validate_distance(erin_distance)
    distance = erin_distance
    radical = sqrt(distance * (2 - distance))
    correction = asin(1 - distance) + 4 * distance * distance / 3
    correction -= (1 + distance) * radical / 3
    return distance * distance / 8 + correction / pi


def stationary_equation(erin_distance: float) -> float:
    """Return the monotone equation whose unique zero gives Erin's optimum."""

    _validate_distance(erin_distance)
    return (
        (32 + 3 * pi) ** 2 * erin_distance**3
        - 64 * (2 - erin_distance) * (1 + erin_distance) ** 2
    )


def optimal_erin_distance(iterations: int = 80) -> float:
    """Find Erin's unique optimal fixed move distance by deterministic bisection."""

    if iterations < 1:
        raise ValueError("at least one bisection iteration is required")
    lower, upper = 0.0, 1.0
    for _ in range(iterations):
        midpoint = (lower + upper) / 2
        if stationary_equation(midpoint) > 0:
            upper = midpoint
        else:
            lower = midpoint
    return (lower + upper) / 2


def midpoint_cross_check(erin_distance: float, intervals: int = 100_000) -> float:
    """Numerically integrate the radial conditional formula by midpoint quadrature."""

    _validate_distance(erin_distance)
    if intervals < 1:
        raise ValueError("at least one interval is required")
    width = 1 / intervals
    return sum(
        2
        * (index + 0.5)
        * width
        * conditional_win_probability((index + 0.5) * width, erin_distance)
        * width
        for index in range(intervals)
    )


def answer() -> float:
    """Return the requested optimal Aaron win probability."""

    return win_probability(optimal_erin_distance())

def main() -> None:
    """Print the minimax distance and requested probability."""

    print(f"Erin fixed distance: {optimal_erin_distance():.12f}")
    print(f"Aaron win probability: {answer():.10f}")


if __name__ == "__main__":
    main()
