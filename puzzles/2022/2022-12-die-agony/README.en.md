# Die Agony — English Solution

## Metadata

- Date: 2022-12-01
- Official puzzle: https://www.janestreet.com/puzzles/die-agony-index/
- Status: verified
- Verification status: verified
- Verification method: exhaustive exact-arithmetic orientation search, unique path and labeling, deterministic score replay, and independent unvisited-cell sum
- Topics: constraint search, die orientation, pathfinding, exact arithmetic
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

An unlabeled physical six-sided die starts in one corner of a numbered 6-by-6
grid with score zero. On move \(n\), the die tips into an orthogonally adjacent
cell and adds \(n\) times its new top-face value to the score. A move is legal
only if the resulting score equals the destination cell. The die eventually
reaches the opposite corner; the requested answer is the sum of all grid cells
never visited. This summary omits the official image and full wording.

## Key Observations

After every successful move, the current score is already the number in the
current cell. If a proposed move \(n\) goes from cell \(x\) to cell \(y\), the
required value on the newly exposed top face is forced:

\[
v_{\text{top}}=\frac{G(y)-G(x)}{n}.
\]

The same *physical face* returns to the top in different orientations, so every
later forced value for that face must agree with its first one. This is a much
stronger constraint than merely finding neighboring numbers with convenient
differences.

There is no need to guess the six labels in advance. Give the physical faces
abstract identities `(top, bottom, north, south, east, west)`, roll those
identities exactly, and assign a value to a face when it first becomes top.

## Hints

<details><summary>Hint 1</summary>

Subtract the current cell from a neighboring cell and divide by the move
number. That quotient is not a choice; it must be the next top face.

</details>

<details><summary>Hint 2</summary>

Track six face identities separately from their unknown values. Opposite and
adjacent relationships are preserved automatically by the roll operation.

</details>

<details><summary>Hint 3</summary>

Do not forbid revisiting a cell. Several revisits are necessary, but the score
and orientation constraints make the search tree very small.

</details>

## Solution Approach

Transcribe the grid as integers and label the initial physical faces
`0,...,5`. A search state contains the move number, grid position, ordered die
orientation, and six optional exact rational face values. For each of at most
four adjacent cells:

1. tip the orientation in that direction;
2. compute the forced top value with the formula above;
3. assign it if that physical face is still unknown, or require equality if it
   is already known; and
4. recurse.

The search allows repeated cells and makes no assumption that face labels are
positive, distinct, or even integral. On this instance every inconsistent
branch ends naturally; the complete tree has only 136 states and exactly one
arrival at the target.

## Detailed Derivation

### 1. Unique die labeling

Using the initial orientation order

```text
(top, bottom, north, south, east, west),
```

the unique successful assignment is

```text
(9, 7, -9, 5, -3, 9).
```

Thus the multiset of values on the die is

```text
{-9, -3, 5, 7, 9, 9}.
```

Repeated values are permitted: two different physical faces both carry `9`.

### 2. Unique 32-move journey

Coordinates below are zero-based `(row,column)`, with row zero at the top. The
path is:

```text
(5,0) → (4,0) → (4,1) → (4,2) → (5,2) → (5,1)
→ (4,1) → (3,1) → (2,1) → (1,1) → (0,1) → (0,2)
→ (1,2) → (1,1) → (1,0) → (2,0) → (2,1) → (2,2)
→ (3,2) → (3,3) → (4,3) → (5,3) → (5,4) → (5,5)
→ (4,5) → (3,5) → (3,4) → (3,3) → (2,3) → (1,3)
→ (1,4) → (1,5) → (0,5).
```

The following compact replay lists the top value and resulting score on every
move:

| Moves | Top values | Resulting scores |
|---|---|---|
| 1–8 | `5, 9, -9, 9, 9, -9, -3, 5` | `5, 23, -4, 32, 77, 23, 2, 42` |
| 9–16 | `9, -9, 9, 9, -9, -3, 7, -9` | `123, 33, 132, 240, 123, 81, 186, 42` |
| 17–24 | `9, 9, 5, 7, -9, -3, 5, 7` | `195, 357, 452, 592, 403, 337, 452, 620` |
| 25–32 | `-9, -3, 5, 9, -9, -3, 5, 7` | `395, 317, 452, 704, 443, 353, 508, 732` |

For instance, move 3 goes from score `23` to `-4`, so the new top must be

\[
\frac{-4-23}{3}=-9.
\]

Move 32 ends at the target:

\[
508+32\cdot7=732.
\]

### 3. Sum the unvisited cells

The 33 path positions contain 29 distinct cells. The seven unvisited cells,
listed in row-major order, have values

```text
57, 268, 492, 452, 228, -7, 445.
```

Therefore

\[
57+268+492+452+228-7+445=1935.
\]

## Algorithm or Computational Method

`solution.py` represents an orientation as six face identities. Each compass
roll is a fixed permutation of those identities. Unknown labels are stored as
`None`; first appearances are assigned a `Fraction`, and all later
appearances require exact equality. Reaching the target records a candidate
journey, while every other state explores every in-grid direction.

A separate replay starts again from score zero and the initial orientation,
then checks all 32 score equations. The final answer is calculated from the set
of path positions rather than stored as a constant.

## Complexity

For a maximum explored journey length \(m\), unconstrained depth-first search
has worst-case time \(O(4^m)\) and recursion space \(O(m)\). Orientation and
arithmetic checks are constant time per edge. In the actual exhaustive tree,
forced face values reduce the search to 136 states with maximum depth 32.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2022/2022-12-die-agony/solution.py
pytest puzzles/2022/2022-12-die-agony/test_solution.py
```

Expected summary:

```text
states explored = 136
moves = 32
distinct cells visited = 29
answer = 1935
```

## Verification

The result is checked at several independent levels:

1. die-roll inverse and four-roll-cycle tests verify orientation updates;
2. exact transition tests verify positive, negative, and fractional candidate
   values;
3. exhaustive search finds exactly one target journey and one labeling;
4. deterministic replay checks all 32 score equations;
5. the explicit seven-cell complement sums independently to `1935`; and
6. after the independent search, the labeling, unique route, and final sum were
   compared with Jane Street's published result and matched.

## Final Answer

\[
\boxed{1935}
\]

## Assumptions and Limitations

- The die may revisit cells; “unvisited” refers to cells absent from the set of
  all path positions.
- Face values may be negative or repeated. The search also permits rational
  candidates, although the unique solution is integral.
- Only physical tipping moves are allowed; no in-place rotation is introduced.
- The journey stops on its first arrival at the target.
- Grid values are transcribed as text; the official image is not redistributed.

## Official Reference

[Jane Street: Die Agony](https://www.janestreet.com/puzzles/die-agony-index/)
