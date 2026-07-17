"""Exact geometry helpers for the independently derived Some Off Square result."""

from __future__ import annotations

from math import hypot, pi


Point = tuple[float, float]


def _validate_point(point: Point) -> None:
    """Raise ``ValueError`` unless ``point`` lies in the closed unit square."""

    if len(point) != 2 or any(coordinate < 0.0 or coordinate > 1.0 for coordinate in point):
        raise ValueError("points must lie in the closed unit square")


def circle_is_contained(first: Point, second: Point) -> bool:
    """Return whether the circle with ``first``--``second`` as diameter fits."""

    _validate_point(first)
    _validate_point(second)
    center_x = (first[0] + second[0]) / 2
    center_y = (first[1] + second[1]) / 2
    radius = hypot(first[0] - second[0], first[1] - second[1]) / 2
    return radius <= min(center_x, 1 - center_x, center_y, 1 - center_y)


def contained_probability() -> float:
    """Return the exact-derived probability that the random diameter circle stays inside."""

    return pi / 6


def off_square_probability() -> float:
    """Return the probability that some part of the random circle is outside the square."""

    return 1 - contained_probability()


def main() -> None:
    """Print the exact and decimal forms of the independently derived result."""

    print("exact answer: 1 - pi/6")
    print(f"decimal answer: {off_square_probability():.12f}")


if __name__ == "__main__":
    main()
