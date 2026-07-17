# Hooks 10 — English Solution

## Metadata

- Date: 2024-03-01
- Official puzzle: https://www.janestreet.com/puzzles/hooks-10-index/
- Status: researching
- Verification status: not verified
- Verification method: exact local hook geometry and connectivity tests; no certified global reconstruction
- Topics: L hooks, constraint satisfaction, grid logic, exact cover
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

An illustrated square grid must be decomposed into L-shaped hook domains of decreasing sizes. Selected cells receive repeated numbers, while displayed clues constrain sums of orthogonally adjacent selected values. The selected cells must be connected and cannot fill an entire 2-by-2 block. The requested result depends on the empty components. This is a concise original summary and omits the grid and clue layout.

## Key Observations

- A one-cell-wide hook with arm length `s` contains `2s-1` cells.
- Each hook has four orientations, so a reconstruction is naturally an exact-cover problem over candidate placements.
- The numerical clues, connectedness rule, and 2-by-2 restriction are global constraints; satisfying local clue sums alone is not enough.

## Hints

<details><summary>Hint 1</summary>

Represent a hook by its elbow and the signs of its horizontal and vertical arms.

</details>

<details><summary>Hint 2</summary>

Keep the hook partition variables separate from the variables deciding which cells receive the repeated number.

</details>

## Solution Approach

No final reconstruction is claimed. The work so far formalizes source-independent L-hook geometry and prepares an exact-cover formulation. A temporary model using a direct initial reading of the visual data was infeasible; that is evidence that a convention needs review, not evidence that the puzzle has no solution.

## Detailed Derivation

For a hook of size `s`, the horizontal arm has `s` cells and the vertical arm has `s` cells, sharing the elbow. Hence

\[
s+s-1=2s-1.
\]

The local program represents an elbow at `(0,0)` by

\[
\{(\varepsilon_v i,0):0\le i<s\}
\cup
\{(0,\varepsilon_h j):0\le j<s\},
\]

where each sign `\varepsilon_v,\varepsilon_h` is `-1` or `1`. This establishes the four orientations and their connectedness. A full solver must additionally choose non-overlapping translated hooks, assign the repeated values under the intended convention, enforce every visual clue, test filled-cell connectedness, and reject full 2-by-2 filled blocks. That source-specific system is not yet certified.

## Algorithm or Computational Method

`solution.py` provides hook cell counts, orientations, orthogonal connectedness, and a 2-by-2 detector. Temporary research used exact Boolean constraints over candidate translated hooks, but the image-derived input is deliberately not committed because it would reproduce the official puzzle grid.

## Complexity

The local hook construction is `O(s)` for arm length `s`; connectedness is `O(k)` for `k` supplied cells. A complete exact-cover search is unfinished and may be exponential in the number of placement choices.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2024/2024-03-hooks-10/solution.py
pytest puzzles/2024/2024-03-hooks-10/test_solution.py
```

The program reports research status rather than inventing a completed grid.

## Verification

Tests verify hook counts, orientations, invalid parameters, connectedness, and the 2-by-2 predicate. They verify only the reusable local model. The official solution has not been opened.

## Final Answer

Not yet determined. No completed grid, empty-component product, or final answer is claimed.

## Assumptions and Limitations

- The temporary model's direct graphical interpretation is under review.
- The official grid, clues, and any reconstructed solution grid are intentionally not retained.
- This record remains `researching` until an independently checked global reconstruction exists.

## Official Reference

[Jane Street: Hooks 10](https://www.janestreet.com/puzzles/hooks-10-index/)
