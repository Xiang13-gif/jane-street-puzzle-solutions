"""Source-independent local rules for researching Number Cross 4."""

from __future__ import annotations

from collections.abc import Iterable, Sequence


Cell = tuple[int, int]


def is_sparse(shaded: Iterable[Cell]) -> bool:
    """Return whether no two supplied shaded cells share an edge."""

    occupied = set(shaded)
    return all(
        (row + delta_row, column + delta_column) not in occupied
        for row, column in occupied
        for delta_row, delta_column in ((1, 0), (0, 1))
    )


def unshaded_runs(row: Sequence[int | None]) -> tuple[tuple[int, ...], ...]:
    """Split a row into consecutive digit runs, using ``None`` for shading."""

    runs: list[tuple[int, ...]] = []
    current: list[int] = []
    for entry in (*row, None):
        if entry is None:
            if current:
                runs.append(tuple(current))
                current = []
        elif 0 <= entry <= 9:
            current.append(entry)
        else:
            raise ValueError("unshaded entries must be decimal digits or None")
    return tuple(runs)


def row_runs_are_well_formed(row: Sequence[int | None]) -> bool:
    """Return whether every unshaded number run has at least two digits and no leading zero."""

    return all(len(run) >= 2 and run[0] != 0 for run in unshaded_runs(row))


def digits_to_number(digits: Sequence[int]) -> int:
    """Return the base-ten number encoded by a nonempty non-leading-zero digit run."""

    if not digits or digits[0] == 0 or any(digit < 0 or digit > 9 for digit in digits):
        raise ValueError("digits must be nonempty decimal digits without a leading zero")
    return int("".join(str(digit) for digit in digits))


def adjacent_digits_are_consistent(
    same_region: bool, left: int | None, right: int | None
) -> bool:
    """Check the local equal/different rule for two horizontally adjacent cells."""

    if left is None or right is None:
        return True
    if not 0 <= left <= 9 or not 0 <= right <= 9:
        raise ValueError("unshaded entries must be decimal digits")
    return left == right if same_region else left != right

def main() -> None:
    """Report the conservative research status without retaining the source grid."""

    print("Researching: local shading and digit rules are modeled; no completed Number Cross 4 grid is claimed.")


if __name__ == "__main__":
    main()
