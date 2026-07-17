# Arc-edge Acreage — English Solution

## Metadata

- Date: 2023-04-01
- Official puzzle: https://www.janestreet.com/puzzles/arc-edge-acreage-index/
- Status: solved
- Verification status: not verified
- Verification method: exact diagonal-lattice enumeration and cycle/binomial checks, with a source-informed modeling limitation
- Topics: geometry, quarter circles, planar graph, combinatorics, exhaustive enumeration
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

Inside a 7-by-7 square grid, draw one non-self-intersecting closed curve using
only unit quarter-circle arcs between diagonal corners of cells. Count the
curves enclosing area exactly 32. The official page gives a smaller-area count
as calibration; this repository does not reproduce its figure.

## Key Observations

Replace every quarter-circle arc temporarily by its diagonal chord. The result
is a simple diagonal-grid boundary. Its interior is a union of diamond faces,
each of area 2. The diamonds use one of two checkerboard parities of interior
grid points; each parity contains exactly 18 diamonds.

Changing a chord into an inward or outward quarter circle changes area by the
same magnitude

\[
\delta=\frac{\pi}{4}-\frac12,
\]

with opposite signs. Since 32 is rational, the irrational \(\pi\)-terms must
cancel. Thus the number of outward and inward arcs must be equal.

## Hints

<details><summary>Hint 1</summary>

Forget curvature briefly: replace each arc by the diagonal joining its two
endpoints.

</details>

<details><summary>Hint 2</summary>

The diagonal faces are diamonds of area 2, centered on one of two alternating
sets of grid points.

</details>

<details><summary>Hint 3</summary>

For a boundary with \(p\) arcs, exact rational area requires choosing exactly
\(p/2\) arcs of one bulge direction.

</details>

## Solution Approach

Area 32 requires sixteen area-two diamonds. Starting from all 18 diamonds of
one parity, remove two. For every pair of removed diamonds, build the boundary
as the edges used by exactly one retained diamond. Retain it only when every
boundary vertex has degree two and the boundary is one connected cycle.

This finite enumeration gives the number of valid straightened boundaries for
each perimeter. A perimeter of \(p\) has \(\binom{p}{p/2}\) balanced ways to
choose its outward arcs. Sum over all perimeters and both checkerboard
parities.

## Detailed Derivation

### 1. Straightened regions

An arc joins opposite corners of a unit cell. Its chord is a diagonal edge of
the diagonal lattice. The bounded faces of a fixed endpoint parity are diamonds
with vertices one grid step north, east, south, and west of an interior center.
Each diamond has diagonals 2 and 2, hence area 2.

There are six interior rows and six interior columns. Splitting their 36
centers by parity gives 18 diamonds in each lattice. If \(N\) diamonds lie
inside the straightened curve, its chordal area is \(2N\).

For one boundary chord, swapping the chord for a quarter arc contributes the
difference between a quarter-disk sector and a right isosceles triangle:

\[
\delta=\frac{\pi}{4}-\frac12.
\]

If \(q\) of the \(p\) arcs bulge outward, the curvy area is

\[
2N+(2q-p)\delta.
\]

To equal the rational value 32, irrationality of \(\pi\) forces
\(2q-p=0\), and then \(2N=32\). Therefore \(N=16\), so exactly two of the
18 diamonds are omitted and \(q=p/2\).

### 2. Enumerate valid two-diamond omissions

For each parity and each of its \(\binom{18}{2}\) omitted pairs, the program
forms the symmetric-difference boundary of the remaining 16 diamonds. It
accepts a candidate precisely when the boundary is a single cycle. The exact
combined distribution is:

| Perimeter \(p\) | Valid straightened boundaries |
|---:|---:|
| 18 | 2 |
| 20 | 36 |
| 22 | 56 |
| 24 | 16 |

The counts already include both diagonal checkerboard parities.

### 3. Restore the quarter circles

For each simple straight boundary of perimeter \(p\), choose which \(p/2\)
arcs bulge outward. The remaining arcs bulge inward, so all \(\delta\) terms
cancel. The desired count is consequently

\[
\begin{aligned}
&2\binom{18}{9}
+36\binom{20}{10}
+56\binom{22}{11}
+16\binom{24}{12}\\
={}&97{,}240+6{,}651{,}216+39{,}504{,}192+43{,}266{,}496\\
={}&89{,}519{,}144.
\end{aligned}
\]

## Algorithm or Computational Method

`solution.py` represents every diamond by its integer center and its four
diagonal edges. For each omission pair it counts edge multiplicities; edges
with multiplicity one form the candidate boundary. A breadth-first traversal
and degree check decide whether that boundary is one simple cycle. The program
then applies exact integer binomial coefficients for the balanced arc choices.

## Complexity

Each parity considers \(\binom{18}{2}=153\) omissions. Every candidate has at
most 64 diamond edges, so this fixed instance runs in effectively constant
time. In symbolic terms, it uses \(O(\binom{18}{2}\cdot18)\) time and
\(O(18)\) auxiliary space per parity.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2023/2023-04-arc-edge-acreage/solution.py
pytest puzzles/2023/2023-04-arc-edge-acreage/test_solution.py
```

Expected output:

```text
base perimeter distribution = {18: 2, 20: 36, 22: 56, 24: 16}
answer = 89519144
```

## Verification

Tests verify both 18-diamond parity lattices, the 22-edge full boundary, the
complete perimeter distribution, individual balanced-binomial values, invalid
perimeter handling, and the final total. The cycle test is independent of the
area calculation: it directly checks degree two at every boundary vertex and
one connected component. These are strong reproducibility checks, but they do
not convert a source-informed model choice into an independent verification.

## Final Answer

\[
\boxed{89{,}519{,}144}
\]

## Assumptions and Limitations

- A curve is counted geometrically, not with a chosen traversal direction.
- A simple diagonal boundary is required to have one connected degree-two
  boundary graph; this excludes disconnected boundaries and holes.
- Each balanced inward/outward assignment is counted once.
- The official image is not redistributed; the implementation uses only the
  grid size and exact lattice geometry.
- An early direct arc-path search was abandoned as too broad. The published
  solution page was consulted during the subsequent modeling; the complete
  diagonal-lattice enumeration and binomial verification were then rebuilt in
  this repository rather than copied.

## Official Reference

[Jane Street: Arc-edge Acreage](https://www.janestreet.com/puzzles/arc-edge-acreage-index/)
