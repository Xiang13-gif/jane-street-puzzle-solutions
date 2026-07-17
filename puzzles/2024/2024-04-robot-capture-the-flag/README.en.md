# Robot Capture-the-Flag — English Solution

## Metadata

- Date: 2024-04-01
- Official puzzle: https://www.janestreet.com/puzzles/robot-capture-the-flag-index/
- Status: verified
- Verification status: verified
- Verification method: independent conditional-angle optimization, closed-form integration, bisection, midpoint quadrature, and post-derivation agreement with the official rounded result
- Topics: game theory, geometric probability, minimax optimization, calculus
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

A uniformly random point is hidden in the unit disk. One robot learns only its radius; the other learns only its direction and follows that ray by one fixed distance. They move simultaneously without observing each other. Determine the first robot's best possible winning probability when the fixed-distance robot chooses optimally. This is an original summary.

## Key Observations

- Fix Erin's radial move distance as `e` and the flag radius as `r`.
- Aaron has no angular information, so only his chosen radial length `a` affects the fraction of possible flag angles he beats.
- The disk's radial density is `2r`, which turns the game into a one-dimensional minimax calculation.

## Hints

<details><summary>Hint 1</summary>

Compare squared distances to avoid a square root when deriving Aaron's angular winning interval.

</details>

<details><summary>Hint 2</summary>

For `r>e/2`, choose `a` to minimize a threshold of the form `a/(2r)+B/(2ar)`.

</details>

## Solution Approach

For a fixed `r` and `e`, Aaron may point in any fixed direction because the hidden angle is uniform. His distance to the flag has square

\[
a^2+r^2-2ar\cos\theta,
\]

while Erin's is `|r-e|`. Optimize the angular measure for Aaron over `a`, integrate that conditional probability over `r`, then minimize the resulting expression over `e`.

## Detailed Derivation

Aaron wins exactly when

\[
\cos\theta>
\frac{a^2+2re-e^2}{2ar}.
\]

If `r<e/2`, Aaron stays at the centre and wins surely. Otherwise let `B=e(2r-e)>0`. The threshold is

\[
\frac a{2r}+\frac B{2ar},
\]

which is minimized at

\[
a=\sqrt{e(2r-e)}.
\]

Thus the conditional angular probability is

\[
p_r(e)=\frac1\pi\arccos\!\left(\frac{\sqrt{e(2r-e)}}r\right)
\quad(r>e/2).
\]

Integrating against the radial density `2r` and simplifying yields

\[
P(e)=\frac{e^2}{8}+\frac1\pi\left[
\arcsin(1-e)+\frac{4e^2}{3}
-\frac{(1+e)\sqrt{e(2-e)}}3
\right].
\]

Its unique interior stationary point satisfies

\[
(32+3\pi)e\sqrt{e(2-e)}=8(2-e)(1+e),
\]

or, after squaring,

\[
(32+3\pi)^2e^3=64(2-e)(1+e)^2.
\]

The relevant root is

\[
e\approx0.501306994212753.
\]

Substitution gives

\[
P(e)\approx0.166186486474009.
\]

## Algorithm or Computational Method

`solution.py` evaluates the closed form, finds the monotone stationary-equation root by bisection, and separately integrates the conditional formula with midpoint quadrature. No random simulation is needed.

## Complexity

Bisection uses `O(k)` time and `O(1)` space for `k` iterations. The independent midpoint check uses `O(n)` time and `O(1)` space for `n` radial intervals.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2024/2024-04-robot-capture-the-flag/solution.py
pytest puzzles/2024/2024-04-robot-capture-the-flag/test_solution.py
```

Expected output includes:

```text
Aaron win probability: 0.1661864865
```

## Verification

Tests cover the conditional regimes, the best-response radius, the stationary root, the final probability, and agreement between closed form and midpoint quadrature. The derivation and code came first; the official solution was opened only afterward and agreed to the requested ten decimal places.

## Final Answer

\[
\boxed{0.1661864865}.
\]

## Assumptions and Limitations

- Ties and the boundary `r=e/2` have measure zero; the implementation uses the limiting conditional value there.
- Erin's fixed radial distance is optimized before the hidden flag is drawn.
- No official solution prose is reproduced.

## Official Reference

[Jane Street: Robot Capture-the-Flag](https://www.janestreet.com/puzzles/robot-capture-the-flag-index/)
