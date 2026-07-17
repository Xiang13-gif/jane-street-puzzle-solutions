# Hooks 9 — English Solution

## Metadata

- Date: 2023-06-01
- Official puzzle: https://www.janestreet.com/puzzles/hooks-9-index/
- Status: partial
- Verification status: not verified
- Verification method: exact reconstruction and rule checking for a documented candidate partition; no independent all-partition uniqueness search
- Topics: constraint satisfaction, GCDs, digit runs, nested hooks, exhaustive search
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

The puzzle uses a 9-by-9 square divided into nested L-shaped hooks. Each hook
is assigned one repeated digit, and exactly that many copies of the digit are
chosen within its hook. The GCD clues outside the board constrain the decimal
numbers made by maximal horizontal and vertical runs of chosen squares.
Chosen squares must stay connected and may not fill a 2-by-2 block. The goal
is to multiply the areas of all connected empty regions. This is an original
summary only; the official page has the complete puzzle materials.

## Key Observations

A side-\(s\) hook has \(2s-1\) cells: one boundary row and one perpendicular
boundary column share their corner. Removing it leaves a square of side
\(s-1\). Thus a complete nested partition is encoded by eight corner choices
for hooks 9 through 2.

The digit is not forced to equal the hook size. If hook \(s\) gets digit
\(d\), it needs \(d\) selected cells, so feasibility requires
\(d \leq 2s-1\). Applying this capacity condition to all digit permutations
leaves 2,880 candidates.

For a line, split selected cells at every empty square. If its resulting
decimal run values are \(n_1,\ldots,n_t\), its clue is

\[
\gcd(n_1,\ldots,n_t).
\]

For example, two separated runs `55` and `55` have clue 55. Treating the
whole line as one number would be a different, incorrect constraint.

## Hints

<details><summary>Hint 1</summary>

Model a hook as a boundary L of a shrinking square, not as an arbitrary
polyomino.

</details>

<details><summary>Hint 2</summary>

The number of copies of a digit constrains which hook can carry it before any
GCD arithmetic is performed.

</details>

<details><summary>Hint 3</summary>

For every prospective row mask, form each maximal digit run separately and
compare the GCD with the clue.

</details>

## Solution Approach

The documented candidate partition is encoded by the boundary orientations

```text
9→2: NW, SE, SE, NW, SW, NW, NW, SE.
```

For that partition, the program enumerates every one of the 2,880
capacity-compatible hook-to-digit permutations. It rejects a permutation as
soon as any row or column has no possible 9-bit selection mask with the
required GCD. Two assignments survive that line-only stage. A row-by-row
exact search then enforces digit quotas, compatible column prefixes, the
no-full-2-by-2 rule, and connectivity. Only one filling survives for this
partition.

## Detailed Derivation

### Nested-hook representation

At each stage, let the remaining square have side \(s\). Choosing `NW`, for
example, assigns its top boundary and left boundary to hook \(s\), then
continues in the southeast \((s-1)\)-square. The other three corner choices
are analogous. This proves both the hook area \(2s-1\) and the recursive
representation used by `hook_layout`.

For the candidate orientation sequence above, the capacity rule gives the
finite digit-assignment search space. The line-GCD screen reduces its 2,880
members to the following two candidates, written as digits assigned to hooks
1 through 9:

```text
1, 2, 3, 4, 6, 7, 9, 8, 5
1, 2, 3, 4, 6, 9, 7, 8, 5
```

The first has compatible individual lines but cannot satisfy all cross-line
quotas and geometry simultaneously. The second admits exactly one filling in
the row search. In particular, the search maintains for every column the
prefix of selected bits already placed. That prefix must occur in at least
one complete mask whose GCD equals the column clue, so no potentially valid
suffix is discarded.

### Geometric checks

Each selected digit \(d\) is counted against its required total \(d\).
When two adjacent rows are chosen, their bitwise intersection cannot contain
adjacent columns; this is exactly the prohibition on a filled 2-by-2 square.
After the last row, breadth-first search verifies that all selected cells form
one orthogonally connected component.

The empty cells split into components with sorted areas

```text
1, 1, 1, 1, 1, 2, 3, 3, 3, 6, 6, 8.
```

Their product is

\[
1^5 \cdot 2 \cdot 3^3 \cdot 6^2 \cdot 8 = 15{,}552.
\]

## Algorithm or Computational Method

`solution.py` contains a standard-library exact checker/searcher. It builds
the nested hook labels, enumerates capacity-feasible digit assignments, and
enumerates all 512 masks for each row or column when evaluating a GCD clue.
During the final row search it keeps digit counts, column-prefix feasibility,
and the previous row mask. The final candidate is checked again by
`valid_filling`, which recomputes every clue, quota, geometric condition, and
empty-region product.

## Complexity

For the documented partition there are 2,880 capacity-compatible assignments.
A line check examines at most \(2^9\) masks, each in \(O(9)\) time. The final
row search is exponential in the number of surviving row masks, but its
prefix and quota constraints make this fixed instance small. The cached line
mask tables use space proportional to the distinct digit lines examined.

This is not an exhaustive \(4^8\)-partition search; the complexity statement
does not claim otherwise.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2023/2023-06-hooks-9/solution.py
pytest puzzles/2023/2023-06-hooks-9/test_solution.py
```

The program reports one reconstructed filling for the documented partition,
its empty-component sizes, and a final line of `answer: 15552`.

## Verification

The deterministic tests check hook areas, GCD run handling, all 2,880
capacity-compatible digit assignments for the documented partition, the
unique resulting filling for that partition, every clue, digit totals,
connectivity, the 2-by-2 condition, and the component product.

This is a strong certificate that the recorded filling is valid. It is not an
independent proof that no different hook partition among all \(4^8\) nested
partitions can produce another solution or product. The official solution
page was consulted after an initial independent model attempt; its final
answer and diagram supplied the candidate partition used here. Accordingly,
the record is deliberately `partial`, not `verified`: it records a fully
checked candidate but not an independently derived partition.

## Final Answer

The requested product is **15,552**.

## Assumptions and Limitations

- A hook is interpreted as a boundary L of the current shrinking square, as
  illustrated by the puzzle's own example.
- A clue is the GCD of maximal nonempty runs; an all-empty line has no
  positive GCD and is invalid.
- The program searches all capacity-compatible digit assignments and all
  fillings for the documented partition, but not all possible partitions.
- The candidate orientation sequence was checked against the official
  solution image after independent modelling, so global uniqueness is not
  claimed as an independent result.
- No official image, full puzzle transcription, or official explanatory text
  is stored in this repository.

## Official Reference

[Jane Street: Hooks 9](https://www.janestreet.com/puzzles/hooks-9-index/)
