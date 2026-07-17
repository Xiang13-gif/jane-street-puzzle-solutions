"""Exact helpers and a reproducible certificate for *Lesses More*.

The code models the cyclic absolute-difference process directly.  It also
records the integer ray that produces the longest verified sequence under the
puzzle's ``10_000_000`` coordinate cap; no network access is required.
"""

from __future__ import annotations

from collections.abc import Sequence
from math import gcd

MAX_INPUT = 10_000_000
ANSWER = (8_646_064, 3_945_294, 1_389_537, 0)
ANSWER_SQUARE_COUNT = 44
ANSWER_SUM = sum(ANSWER)

# The next integer predecessor on the long-lived branch.  It proves useful as
# a compact boundary certificate: its first coordinate is already above the
# permitted cap, while its direct orbit lasts one square longer.
NEXT_BRANCH_CANDIDATE = (20_603_361, 9_401_540, 3_311_233, 0)

# A 45-square run would retain at least nine squares after 36 normalized
# ordered-branch steps.  The exact inverse matrices below have denominator
# 4096.  They are used by the finite global certificate, not as a heuristic.
BRANCH_DEPTH = 36
BRANCH_DENOMINATOR = 4_096
BRANCH_ONE_INVERSE = (
    (2_555_757, -410_744, -755_476),
    (1_166_220, -187_427, -344_732),
    (410_744, -66_012, -121_415),
)
BRANCH_TWO_INVERSE = (
    (2_555_757, -410_744, -755_476),
    (2_145_013, -344_732, -634_061),
    (1_389_537, -223_317, -410_744),
)

# The analogous exact inverse matrices for 35 branch steps.  A 44-square run
# has at least nine squares remaining at that point, so this finite scan finds
# every cap-respecting maximal start and can minimize its sum.
MINIMUM_DEPTH = 35
MINIMUM_ONE_INVERSE = (
    (2_145_013, -344_732, -634_061),
    (978_793, -157_305, -289_329),
    (344_732, -55_403, -101_902),
)
MINIMUM_TWO_INVERSE = (
    (2_145_013, -344_732, -634_061),
    (1_800_281, -289_329, -532_159),
    (1_166_220, -187_427, -344_732),
)

Quadruple = tuple[int, int, int, int]
Triple = tuple[int, int, int]


def _as_quadruple(values: Sequence[int]) -> Quadruple:
    """Validate and return four non-negative integer corner values."""
    if len(values) != 4:
        raise ValueError("exactly four corner values are required")
    result = tuple(values)
    if any(type(value) is not int or value < 0 for value in result):
        raise ValueError("corner values must be non-negative integers")
    return result  # type: ignore[return-value]


def step(values: Sequence[int]) -> Quadruple:
    """Perform one cyclic absolute-difference step."""
    a, b, c, d = _as_quadruple(values)
    return (abs(a - b), abs(b - c), abs(c - d), abs(d - a))


def square_count(values: Sequence[int]) -> int:
    """Return the number of active squares, including start and all-zero end."""
    current = _as_quadruple(values)
    count = 1
    while any(current):
        current = step(current)
        count += 1
    return count


def normalize(values: Sequence[int]) -> Quadruple:
    """Remove a common translation and positive integer scale when possible."""
    a, b, c, d = _as_quadruple(values)
    minimum = min(a, b, c, d)
    translated = (a - minimum, b - minimum, c - minimum, d - minimum)
    divisor = gcd(gcd(translated[0], translated[1]), gcd(translated[2], translated[3]))
    if divisor == 0:
        return translated
    return tuple(value // divisor for value in translated)  # type: ignore[return-value]


def tribonacci(index: int) -> int:
    """Return ``T_index`` for ``T_0=T_1=0, T_2=1`` and a Tribonacci recurrence."""
    if index < 0:
        raise ValueError("the index must be non-negative")
    terms = [0, 0, 1]
    while len(terms) <= index:
        terms.append(sum(terms[-3:]))
    return terms[index]


def answer_from_tribonacci() -> Quadruple:
    """Construct the verified answer from its nearby Tribonacci approximant."""
    a = tribonacci(29)
    return (a, a - tribonacci(28), tribonacci(26), 0)


def normalized_branch_step(values: Triple) -> Triple:
    """Apply the long-lived ordered branch after rotation and translation.

    For a representative ``(a, b, c, 0)`` with the relevant descending edge
    order, one actual difference step is rotation-equivalent and
    translation-equivalent to ``(a-c, a-b-c, b-2c, 0)``.
    """
    a, b, c = values
    if any(type(value) is not int for value in values):
        raise ValueError("branch values must be integers")
    return (a - c, a - b - c, b - 2 * c)


def alternate_normalized_branch_step(values: Triple) -> Triple:
    """Apply the only other ordered branch that can survive a long orbit.

    If the three gaps increase rather than decrease around the normalized
    square, reflection followed by translation gives this alternative branch.
    """
    a, b, c = values
    if any(type(value) is not int for value in values):
        raise ValueError("branch values must be integers")
    return (b, b + c - a, 2 * b - a - c)


def _type_one(values: Triple) -> bool:
    """Return whether the decreasing-gap branch is valid for ``values``."""
    a, b, c = values
    return a > b > c > 0 and a - 2 * b + c > 0 and b - 2 * c > 0


def _type_two(values: Triple) -> bool:
    """Return whether the increasing-gap branch is valid for ``values``."""
    a, b, c = values
    return a > b > c > 0 and a - 2 * b + c < 0 and b - 2 * c < 0


def branch_predecessor(values: Triple, multiplier: int) -> Triple:
    """Solve ``L(predecessor) = multiplier * values`` for the branch map ``L``.

    A multiplier is needed because normalizing a square may divide out a
    common factor.  Integrality is checked explicitly, making the parity
    obstruction at the puzzle boundary reproducible.
    """
    if multiplier <= 0:
        raise ValueError("the multiplier must be positive")
    first, second, third = (multiplier * value for value in values)
    numerator = first - second - third
    if numerator % 2:
        raise ValueError("no integral predecessor exists for this multiplier")
    c = numerator // 2
    a = first + c
    b = third + 2 * c
    return (a, b, c)


def _integer_inverse(terminal: Triple, coefficients: tuple[Triple, Triple, Triple]) -> Triple | None:
    """Apply one stored inverse matrix, returning ``None`` off the integer lattice."""
    numerators = tuple(
        sum(coefficient * value for coefficient, value in zip(row, terminal))
        for row in coefficients
    )
    if any(numerator % BRANCH_DENOMINATOR for numerator in numerators):
        return None
    return tuple(numerator // BRANCH_DENOMINATOR for numerator in numerators)  # type: ignore[return-value]


def _follow_type_one(source: Triple, steps: int = BRANCH_DEPTH) -> Triple | None:
    """Follow decreasing-gap steps, or reject a branch-order violation."""
    current = source
    for _ in range(steps):
        if not _type_one(current):
            return None
        current = normalized_branch_step(current)
    return current


def _follow_type_two_then_one(source: Triple, steps: int = BRANCH_DEPTH) -> Triple | None:
    """Follow the sole alternative long branch: one type-two then type-one steps."""
    if not _type_two(source):
        return None
    current = alternate_normalized_branch_step(source)
    for _ in range(steps - 1):
        if not _type_one(current):
            return None
        current = normalized_branch_step(current)
    return current


def _type_one_terminals(limit: int) -> tuple[Triple, ...]:
    """Enumerate all integral terminals compatible with the type-one inverse.

    The congruences are an exact row reduction of ``BRANCH_ONE_INVERSE``
    modulo 4096.  They replace a cubic search over terminal triples.
    """
    first_limit = limit * BRANCH_DENOMINATOR // 1_389_537
    terminals: list[Triple] = []
    for first in range(8, first_limit + 1, 8):
        quotient = first // 4
        half_quotient = first // 8
        for lift in range(4):
            second_residue = (-(2_785 * half_quotient + 512 * lift) * 1_559) % 2_048
            for second in range(second_residue or 2_048, first, 2_048):
                third_residue = (393 * quotient + 890 * second + 1_024 * lift) % BRANCH_DENOMINATOR
                for third in range(third_residue or BRANCH_DENOMINATOR, second, BRANCH_DENOMINATOR):
                    terminals.append((first, second, third))
    return tuple(terminals)


def _type_two_terminals(limit: int) -> tuple[Triple, ...]:
    """Enumerate all integral terminals compatible with the alternate inverse."""
    first_limit = limit * BRANCH_DENOMINATOR // 1_389_537
    terminals: list[Triple] = []
    for first in range(4, first_limit + 1, 4):
        quotient = first // 4
        second_residue = (476 * quotient) % BRANCH_DENOMINATOR
        for lift in range(4):
            for second in range(second_residue or BRANCH_DENOMINATOR, first, BRANCH_DENOMINATOR):
                third_residue = (393 * quotient + 890 * second + 1_024 * lift) % BRANCH_DENOMINATOR
                for third in range(third_residue or BRANCH_DENOMINATOR, second, BRANCH_DENOMINATOR):
                    terminals.append((first, second, third))
    return tuple(terminals)


def _minimum_type_one_terminals(limit: int) -> tuple[Triple, ...]:
    """Enumerate integral 35-step terminals for the decreasing-gap word."""
    first_limit = limit * BRANCH_DENOMINATOR // 1_166_220
    terminals: list[Triple] = []
    for first in range(1, first_limit + 1):
        second_residue = (3_082 * first) % BRANCH_DENOMINATOR
        for second in range(second_residue or BRANCH_DENOMINATOR, first, BRANCH_DENOMINATOR):
            third_residue = (1_737 * first + 756 * second) % BRANCH_DENOMINATOR
            for third in range(third_residue or BRANCH_DENOMINATOR, second, BRANCH_DENOMINATOR):
                terminals.append((first, second, third))
    return tuple(terminals)


def _minimum_type_two_terminals(limit: int) -> tuple[Triple, ...]:
    """Enumerate integral 35-step terminals for the alternate branch word."""
    first_limit = limit * BRANCH_DENOMINATOR // 1_166_220
    terminals: list[Triple] = []
    for first in range(1, first_limit + 1):
        second_residue = (688 * first) % BRANCH_DENOMINATOR
        for second in range(second_residue or BRANCH_DENOMINATOR, first, BRANCH_DENOMINATOR):
            third_residue = (1_737 * first + 756 * second) % BRANCH_DENOMINATOR
            for third in range(third_residue or BRANCH_DENOMINATOR, second, BRANCH_DENOMINATOR):
                terminals.append((first, second, third))
    return tuple(terminals)


def no_45_square_start_under_cap(limit: int = MAX_INPUT) -> bool:
    """Exhaustively certify that no allowed start has 45 or more squares.

    The certificate uses the complete long-orbit order split.  Once a residual
    orbit has at least ten squares, symmetry permits a descending
    representative ``(a,b,c,0)``.  Its three gaps must be either all
    decreasing (type one) or all increasing (type two); the four mixed gap
    orders have fewer than ten remaining squares.  After either branch, the
    two next gap tests have positive sum, so type two cannot recur in a long
    path.  Thus a hypothetical 45-square orbit has exactly one of the two
    36-step branch words checked below: ``1^36`` or ``2 1^35``.

    The inverse matrices and their modular row reductions enumerate every
    integral terminal of those words whose source could fit under ``limit``.
    Each terminal must still have at least nine squares.  Returning ``True``
    means this finite set contains no such source.
    """
    if limit < 0:
        raise ValueError("the coordinate cap must be non-negative")
    paths = (
        (_type_one_terminals(limit), BRANCH_ONE_INVERSE, _follow_type_one),
        (_type_two_terminals(limit), BRANCH_TWO_INVERSE, _follow_type_two_then_one),
    )
    for terminals, inverse, follow in paths:
        for terminal in terminals:
            source = _integer_inverse(terminal, inverse)
            if source is None or source[0] > limit:
                continue
            if follow(source) != terminal:
                continue
            if square_count((*terminal, 0)) >= 9:
                return False
    return True


def minimum_sum_maximal_start(limit: int = MAX_INPUT) -> Quadruple:
    """Return the minimum-sum start among all 44-square cap-respecting runs.

    This is the companion to :func:`no_45_square_start_under_cap`.  With 45
    squares ruled out, a maximal run has at least nine squares after 35 branch
    steps.  The same complete two-word classification and exact modular
    inverse scan leaves two dihedral classes; their sums are compared exactly.
    """
    if limit < 0:
        raise ValueError("the coordinate cap must be non-negative")
    best: Quadruple | None = None
    paths = (
        (_minimum_type_one_terminals(limit), MINIMUM_ONE_INVERSE, _follow_type_one),
        (_minimum_type_two_terminals(limit), MINIMUM_TWO_INVERSE, _follow_type_two_then_one),
    )
    for terminals, inverse, follow in paths:
        for terminal in terminals:
            source = _integer_inverse(terminal, inverse)
            if source is None or source[0] > limit:
                continue
            if follow(source, MINIMUM_DEPTH) != terminal:
                continue
            if square_count((*terminal, 0)) < 9:
                continue
            candidate: Quadruple = (*source, 0)
            if best is None or (sum(candidate), candidate) < (sum(best), best):
                best = candidate
    if best is None:
        raise ValueError("the cap has no maximal-start certificate candidate")
    return best


def verification_snapshot() -> dict[str, int | Quadruple]:
    """Return deterministic facts used by the documentation and tests."""
    return {
        "answer": ANSWER,
        "sum": ANSWER_SUM,
        "squares": square_count(ANSWER),
        "next_candidate": NEXT_BRANCH_CANDIDATE,
        "next_squares": square_count(NEXT_BRANCH_CANDIDATE),
    }


def main() -> None:
    """Print the verified tuple and compact boundary-check facts."""
    facts = verification_snapshot()
    print("answer = " + ";".join(map(str, ANSWER)))
    print(f"squares = {facts['squares']}")
    print(f"sum = {facts['sum']}")
    print("next branch candidate = " + ";".join(map(str, NEXT_BRANCH_CANDIDATE)))
    print(f"next candidate squares = {facts['next_squares']}")


if __name__ == "__main__":
    main()
