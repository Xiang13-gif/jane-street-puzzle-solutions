# Number Cross 4 — English Solution

## Metadata

- Date: 2024-05-01
- Official puzzle: https://www.janestreet.com/puzzles/number-cross-4-index/
- Status: researching
- Verification status: not verified
- Verification method: tested sparse-shading, row-run, and local region-adjacency rules; no certified global grid or final sum
- Topics: constraint satisfaction, graph coloring, number theory, grid logic
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

An illustrated grid is partitioned into labelled regions. Some cells may be blackened without orthogonal black neighbours; the remaining cells receive digits. Region connectivity, cross-region adjacency, and a different number-theoretic condition for each row constrain the result. The final quantity is based on the row numbers. This is an original concise summary and omits the official grid and row-clue list.

## Key Observations

- Shading affects both the connected pieces that must share a digit and the adjacency graph that must use different digits.
- Every maximal unshaded row group is a decimal number, so a one-cell group and a leading zero are both invalid.
- A sound global solver needs Boolean shade variables, finite digit variables, dynamic region connectivity, and row-language constraints simultaneously.

## Hints

<details><summary>Hint 1</summary>

Treat a shaded cell as a separator before applying a row's numerical condition.

</details>

<details><summary>Hint 2</summary>

The same-region rule is local across each unshaded shared edge; a shaded cell can therefore split a previously connected region.

</details>

## Solution Approach

This record deliberately does not claim a completed grid. It models the reusable local rules and records the boundary of the current exact-search attempt. The temporary source-specific model combines image-derived region boundaries with shade, digit, adjacency, and row-property constraints, but its broad enumeration of candidate long numbers is not yet a compact reproducible global method.

## Detailed Derivation

Let `s_{r,c}` indicate shading and let `d_{r,c}` be a digit for an unshaded cell. Sparsity requires

\[
s_{r,c}+s_{r+1,c}\le1,
\qquad
s_{r,c}+s_{r,c+1}\le1.
\]

For an edge inside one original region, two unshaded endpoints must satisfy

\[
d_u=d_v.
\]

For an edge crossing original regions, two unshaded endpoints require

\[
d_u\ne d_v.
\]

Thus a shaded cell removes an equality or inequality edge and can alter the digit components. In a row, `None`/black cells split the digit sequence into runs. Each run must have length at least two and a nonzero first digit before its row-specific predicate can be checked. These local facts are implemented and tested; they do not yet establish the full grid or the requested sum.

## Algorithm or Computational Method

`solution.py` provides source-independent helpers for sparse shading, run extraction, decimal formation, and local region-edge consistency. Temporary research encoded the full visual grid as a Boolean/integer constraint system. That temporary input and solver are deliberately not committed because they would reproduce the official puzzle material.

## Complexity

The local helpers are `O(k)` for `k` cells in their input. A complete exact search must manage exponentially many shading patterns together with long number predicates; reducing those predicates to compact automata is unfinished.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2024/2024-05-number-cross-4/solution.py
pytest puzzles/2024/2024-05-number-cross-4/test_solution.py
```

The program reports research status rather than inventing a completed grid.

## Verification

Tests cover sparse and non-sparse shading, row segmentation, malformed number groups, decimal conversion, and the local equal/different adjacency rule. The official solution has not been opened.

## Final Answer

Not yet determined. No completed grid or final sum is claimed.

## Assumptions and Limitations

- The temporary image interpretation is not stored or treated as a validated solution certificate.
- No official grid, region map, or row-clue transcription is retained in the repository.
- This record remains `researching` until an independently reproducible global model is solved and checked.

## Official Reference

[Jane Street: Number Cross 4](https://www.janestreet.com/puzzles/number-cross-4-index/)
