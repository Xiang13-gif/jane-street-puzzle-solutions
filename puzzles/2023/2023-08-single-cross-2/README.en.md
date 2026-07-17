# Single-Cross 2 — English Solution

## Metadata

- Date: 2023-08-01
- Official puzzle: https://www.janestreet.com/puzzles/single-cross-2-index/
- Status: verified
- Verification status: verified
- Verification method: exact spherical-moment optimization for `D <= 1`; a first-octant change-of-variables bound proving `P(D) <= 3/(2*pi*D)` for every `D >= 1`; deterministic Gauss--Legendre corroboration; post-derivation comparison with the published final pair
- Topics: geometric probability, spherical integration, lattice crossings, optimization
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

Place a segment of a chosen fixed length at a uniformly random location and
with a uniformly random three-dimensional direction in a unit cubic lattice.
We seek the length that makes the endpoint cells share a face most often. The
description here is deliberately concise and original; the official page has
the complete wording.

## Key Observations

Translation invariance lets the initial point be taken uniformly from one
unit cube. For a fixed direction, its three fractional starting coordinates
are independent. If a nonnegative displacement is `t` in one coordinate,
then

\[
z(t)=(1-t)_+
\]

is the chance to cross no grid plane, while

\[
c(t)=\bigl(1-|t-1|\bigr)_+
\]

is the chance to cross exactly one. The latter is triangular: it rises until
`t=1` and then falls to zero at `t=2`.

Write the absolute coordinates of a random unit direction as `(a,b,c)`. The
conditional desired probability is therefore

\[
c(Da)z(Db)z(Dc)+c(Db)z(Da)z(Dc)+c(Dc)z(Da)z(Db).
\]

For `D <= 1`, every directional coordinate displacement is at most one, so
the formula becomes a cubic after averaging. That exact regime contains the
candidate optimum.

## Hints

<details><summary>Hint 1</summary>

Solve the one-dimensional fractional-coordinate problem first: how much of a
unit interval produces zero, one, or two crossed integer points after a shift?

</details>

<details><summary>Hint 2</summary>

When `D <= 1`, use symmetry to average one selected crossing axis and multiply
by three.

</details>

<details><summary>Hint 3</summary>

The absolute coordinates of a uniform spherical direction have simple mixed
moments; only three are needed.

</details>

## Solution Approach

First obtain an exact expression for all short segments, differentiate it,
and retain the stationary point in `[0,1]`. Then use a first-octant
change of variables to bound every longer segment, rather than sampling a
finite set of lengths. A successful segment joining face-adjacent cubes also
has coordinate differences less than `(2,1,1)` in some order, so its length
is below `sqrt(6)`; the numerical scan of that compact range is only a
reproducible cross-check of the analytic argument.

## Detailed Derivation

### Fixed-direction probability

For a positive displacement `t<1`, a uniformly chosen fractional coordinate
crosses its next integer plane on a proportion `t` of starting positions; it
otherwise crosses none. For `1<t<2`, exactly one crossing occurs only when
the start is sufficiently near the trailing side, a proportion `2-t`. These
two cases are exactly `c(t)`. The event that the endpoint cells are face
adjacent has one coordinate with one crossing and the other two with none,
which gives the three-term expression above.

### Exact average for `D <= 1`

In this range, `c(Da)=Da` and `z(Db)=1-Db` for every direction. Symmetry gives

\[
P(D)=3\,\mathbb E\left[Da(1-Db)(1-Dc)\right].
\]

The needed spherical moments are

\[
\mathbb E[a]=\frac12,\qquad
\mathbb E[ab]=\frac{2}{3\pi},\qquad
\mathbb E[abc]=\frac1{4\pi}.
\]

For example, they follow by integrating the first-octant surface element, or
from the Dirichlet distribution of `(a^2,b^2,c^2)`. Expanding the product now
gives

\[
P(D)=\frac{3D}{2}-\frac{4D^2}{\pi}+\frac{3D^3}{4\pi}
=\frac{D(6\pi-16D+3D^2)}{4\pi}.
\]

Its derivative is

\[
P'(D)=\frac32-\frac{8D}{\pi}+\frac{9D^2}{4\pi}.
\]

Solving `P'(D)=0` produces two roots. Only the smaller one belongs to the
short-length interval:

\[
D_* = \frac{16-\sqrt{256-54\pi}}9
 =0.7452572090880793085\ldots.
\]

The derivative changes from positive to negative there, so it is the unique
maximum of the exact cubic on `[0,1]`. Substitution gives

\[
P(D_*)=0.5095346021430078461\ldots.
\]

### Longer lengths

If the endpoint cubes share a face, the displacement in the crossing
coordinate is less than two and in each remaining coordinate is less than
one. Therefore `D<sqrt(6)` is necessary. For `D>1`, the simple cubic no
longer applies because some directions can have a coordinate displacement
above one. The following bound instead handles every `D >= 1` at once.

By symmetry, select the term in which the `a` coordinate supplies the one
crossing. In the first octant put

\[
x=Db,\qquad y=Dc,\qquad w=Da=\sqrt{D^2-x^2-y^2}.
\]

For the unit sphere, parameterizing its surface by `(b,c)` gives
`dS=db\,dc/a=dx\,dy/(Dw)`. The absolute-direction density on the first
octant is `2/pi`. Hence, for its physical domain `Omega_D`, the three
symmetric crossing terms obey

\[
P(D)=\frac{6}{\pi D}\int_{\Omega_D}
 \frac{c(w)}{w}(1-x)_+(1-y)_+\,dx\,dy.
\]

The measure-zero case `w=0` may be omitted. For positive `w`, the triangular
law gives `c(w)/w <= 1`: it equals one for `0<w<=1`, and is `(2-w)/w` for
`1<w<=2`. The two zero-crossing factors vanish outside the unit square.
Enlarging `Omega_D` to that square therefore proves

\[
P(D)\le\frac{6}{\pi D}\int_0^1\int_0^1(1-x)(1-y)\,dx\,dy
=\frac{3}{2\pi D}\le\frac3{2\pi}
=0.477464829275686\ldots < P(D_*).
\]

Thus no long length can beat the short-range stationary point. As a separate
reproducibility check, `solution.py` evaluates the original three-term law on
a product Gauss--Legendre rule. A 72-point scan with a 96-by-96 directional
rule has its sampled maximum at `D=1`, approximately `0.465492869903`.

## Algorithm or Computational Method

The exact part uses `Decimal` arithmetic. Pi is recomputed through Machin's
arctangent identity; the quadratic stationary-point formula, cubic, and the
rigorous `3/(2*pi*D)` long-length bound are evaluated at configurable
precision.

The independent tail checker constructs Gauss--Legendre nodes by Newton
iteration, maps them to polar and azimuthal angles in the first octant, and
weights each conditional probability by spherical surface area. It contains no
network call or puzzle image.

## Complexity

The exact formula uses `O(1)` arithmetic operations, apart from the requested
precision. A tail scan with `s` lengths and quadrature order `n` uses
`O(sn^2)` time and `O(n^2)` cached direction storage.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2023/2023-08-single-cross-2/solution.py
pytest puzzles/2023/2023-08-single-cross-2/test_solution.py
```

The first line is:

```text
answer = 0.7452572091,0.5095346021
```

## Verification

The tests check the exact endpoint value, the stationary equation at high
precision, the one-dimensional triangular crossing law, both even- and
odd-order Gauss--Legendre construction, normalization of the spherical rule,
and agreement between quadrature and the exact cubic at a short length. They
also assert the exact long-length upper bound and run a smaller independent
tail scan.

I derived the fixed-direction law, moments, cubic, long-length bound, and
rounded pair before opening the published solution page. The subsequent
final-pair comparison agreed. The exact bound excludes all `D >= 1`, and the
separate deterministic scan corroborates it, so the record is `verified`.

## Final Answer

To 10 significant places, the optimizing pair `(D, P(D))` is

\[
\boxed{0.7452572091,\;0.5095346021}.
\]

## Assumptions and Limitations

- Grid-plane coincidences have probability zero and do not affect the result.
- “Adjacent” is interpreted as face adjacency, so exactly one coordinate has
  one crossed plane and the other two have none.
- The short-range derivation and the all-long-length upper bound are exact;
  the deterministic spherical scan is supplementary rather than a proof step.
- No official image, full statement, or official derivation is reproduced.

## Official Reference

[Jane Street: Single-Cross 2](https://www.janestreet.com/puzzles/single-cross-2-index/)
