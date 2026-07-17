# Some F Squares — English Solution

## Metadata

- Date: 2024-01-01
- Official puzzle: https://www.janestreet.com/puzzles/some-f-squares-index/
- Status: verified
- Verification status: verified
- Verification method: independent exact placement enumeration over all feasible F-pentomino symmetries and scales; infeasibility checks for every other bounded common-region sum; blocked-certificate uniqueness check; post-derivation agreement with the official final number
- Topics: exact cover, integer programming, pentominoes, connected components, combinatorics
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

Place non-overlapping F-shaped pentominoes on an outlined square grid. A scaled copy writes its scale into each occupied cell. The row, column, and outlined-region totals constrain the placement; after solving it, multiply the areas of the orthogonally connected empty components. This is an original summary and omits the official grid and clue list.

## Key Observations

- A scale-`s` F occupies `5s^2` cells and contributes total value `5s^3`.
- The board has twenty outlined regions with one common unknown sum `K`.
- The visible row clues already sum to `441`. The one missing row has at most `17*5` because an F's three-cell bounding-box dimension limits its scale to five. Hence `K` is only `23`, `24`, `25`, or `26`.
- A scale-five F alone would contribute `625`, while the whole board total is at most `20*26=520`; the exact search therefore needs only scales one through four.

## Hints

<details><summary>Hint 1</summary>

Treat every rotation and reflection of the F as a separate placement pattern before considering the numerical sums.

</details>

<details><summary>Hint 2</summary>

Use the equal outlined-region sum to bound the entire board before enumerating tile locations.

</details>

## Solution Approach

For each candidate `K`, enumerate every in-bounds F placement at scales `1` through `4`. Give each placement a binary variable. Constrain each cell to be used at most once, then impose every row total, column total, and outlined-region total. Run an exact feasibility search for each possible `K`; after finding a model, block its complete tile set and solve again to test uniqueness.

## Detailed Derivation

For scale `s`, the five unit squares inflate to five `s`-by-`s` blocks. Therefore

\[
\operatorname{area}(s)=5s^2,
\qquad
\operatorname{value}(s)=s\cdot5s^2=5s^3.
\]

Let the common outlined-region sum be `K`. There are twenty regions. The known row total is `441`; the remaining 17-cell row can add at most `85`, so

\[
441\le20K\le526,
\]

which gives

\[
K\in\{23,24,25,26\}.
\]

The temporary exact model used all eight F symmetries, all in-bounds placements of scales `1` through `4`, binary non-overlap constraints, and the source-image row, column, and region equations. It found `K=23`, `25`, and `26` infeasible. For `K=24`, it found one placement with ten scale-one, four scale-two, and two scale-three F's; blocking that entire selected set made the model infeasible.

Its value balance is independently checkable without the source grid:

\[
10\cdot5+4\cdot40+2\cdot135=480=20\cdot24.
\]

The occupied area is

\[
10\cdot5+4\cdot20+2\cdot45=220,
\]

leaving 69 empty cells. The empty component areas are

\[
1,1,1,1,1,\underbrace{2,\ldots,2}_{9},3,3,4,6,7,7,8,8.
\]

Their product is

\[
1^5\,2^9\,3^2\,4\,6\,7^2\,8^2
=\boxed{346816512}.
\]

## Algorithm or Computational Method

The independent research model used a temporary binary exact-placement solver and the official image only during analysis; it is not committed because its region map would recreate the puzzle input. The checked repository implementation retains only the aggregate certificate: scale counts, common sum, occupied area, empty-component sizes, and their product.

## Complexity

The temporary placement problem is a finite binary integer program and is exponential in the worst case. The retained arithmetic certificate uses `O(1)` time and space because all aggregates are fixed-size.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2024/2024-01-some-f-squares/solution.py
pytest puzzles/2024/2024-01-some-f-squares/test_solution.py
```

Expected output includes:

```text
common outlined-region sum: 24
answer: 346816512
```

## Verification

The temporary exact model independently checked all four bounded values of `K`, found the `K=24` model, and found no second model after blocking its tile set. The repository tests separately check scale arithmetic, the `K` bound, total value, occupied/empty area balance, and the component product. Only after these steps was the official final number consulted; it matched.

## Final Answer

\[
\boxed{346816512}.
\]

## Assumptions and Limitations

- Orthogonal adjacency is used for the empty-component definition.
- The exact source grid, its outlined-region map, and official image are intentionally not retained.
- The verified claim concerns the independently executed exact model and its documented compact certificate; no official solution derivation is reproduced.

## Official Reference

[Jane Street: Some F Squares](https://www.janestreet.com/puzzles/some-f-squares-index/)
