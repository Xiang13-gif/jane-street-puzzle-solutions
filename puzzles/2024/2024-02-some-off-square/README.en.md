# Some Off Square — English Solution

## Metadata

- Date: 2024-02-01
- Official puzzle: https://www.janestreet.com/puzzles/some-off-square-index/
- Status: verified
- Verification status: verified
- Verification method: independent center/displacement derivation, direct geometry tests, and post-derivation agreement with the official final expression
- Topics: geometric probability, change of variables, exact integration
- Difficulty: intermediate
- Implementation language: Python

## Original Problem Summary

Two independently uniform points in a unit square are used as the endpoints of a circle's diameter. Determine the chance that the resulting circle is not wholly contained in the square. This is an original summary, not the full official wording.

## Key Observations

- Write the two sampled points as `C+H` and `C-H`, where `C` is the circle centre and `H` is the half-diameter vector.
- For a fixed centre, the possible `H` vectors form a rectangle. The containment event is a disk that fits inside that rectangle.
- The remaining integral depends only on the smaller distance from the centre to a pair of opposite sides.

## Hints

<details><summary>Hint 1</summary>

Changing from the two endpoints to a centre and a half-displacement makes the circular condition simple.

</details>

<details><summary>Hint 2</summary>

If `T` is the smaller of the centre's two nearest-side distances, calculate `E[T^2]` from its survival function.

</details>

## Solution Approach

Use coordinates in `[0,1]^2`. Let the sampled endpoints be `X=C+H` and `Y=C-H`. The transformation from `(C,H)` to `(X,Y)` has absolute Jacobian `4`. For a fixed centre `C=(c_x,c_y)`, set

\[
m_x=\min(c_x,1-c_x),\qquad m_y=\min(c_y,1-c_y),\qquad T=\min(m_x,m_y).
\]

The endpoint condition permits `H` in `[-m_x,m_x]\times[-m_y,m_y]`. The circle fits precisely when `\lVert H\rVert\le T`; that disk has area `\pi T^2` and lies entirely in the permitted rectangle.

## Detailed Derivation

Therefore the probability of containment is

\[
4\int_{[0,1]^2}\pi T^2\,dC=4\pi\,\mathbb E[T^2].
\]

For one uniform coordinate, its nearest-side distance is at least `t` with probability `1-2t`, for `0\le t\le1/2`. The two coordinates are independent, so

\[
\Pr(T\ge t)=(1-2t)^2.
\]

Using the tail identity for a nonnegative random variable gives

\[
\mathbb E[T^2]
=\int_0^{1/2}2t\Pr(T\ge t)\,dt
=\int_0^{1/2}2t(1-2t)^2\,dt
=\frac1{24}.
\]

Thus containment has probability

\[
4\pi\cdot\frac1{24}=\frac\pi6.
\]

The requested event is the complement.

## Algorithm or Computational Method

`solution.py` implements the exact closed-form probability and a direct geometric predicate that checks whether a diameter circle fits in the unit square. It does not simulate the answer.

## Complexity

The closed-form calculation and a single containment predicate both use `O(1)` time and space.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2024/2024-02-some-off-square/solution.py
pytest puzzles/2024/2024-02-some-off-square/test_solution.py
```

The program prints the exact form and a decimal approximation.

## Verification

The tests check contained, degenerate, and escaping diameter examples plus the probability complement. The change-of-variables proof was completed before opening the official solution page; the independently obtained expression agreed afterwards.

## Final Answer

\[
\boxed{1-\frac\pi6}.
\]

## Assumptions and Limitations

- Boundary contact counts as contained; it has probability zero under continuous sampling.
- The calculation uses a closed unit square, equivalent to an open-square interpretation for this probability.
- No official diagram or official solution prose is reproduced.

## Official Reference

[Jane Street: Some Off Square](https://www.janestreet.com/puzzles/some-off-square-index/)
