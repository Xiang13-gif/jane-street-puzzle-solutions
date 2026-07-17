# Twenty Four Seven (Four-in-One) — English Solution

## Metadata

- Date: 2023-02-01
- Official puzzle: https://www.janestreet.com/puzzles/twenty-four-seven-four-in-one-index/
- Status: verified
- Verification status: verified
- Verification method: exact finite constraint search, independent rule-by-rule board validation, empty-component calculation, and post-derivation agreement with the published final answer
- Topics: constraint satisfaction, combinatorics, logic grid, connected components
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

Four overlapping 7-by-7 number grids share cells inside one 12-by-12 layout.
In every outlined small grid, the digits 1 through 7 occur with multiplicities
1 through 7 respectively; each of its rows and columns has four filled cells
whose values total 20. Filled cells must obey the connectivity and 2-by-2
empty-cell conditions. Given digits and blue edge clues constrain the layout:
an edge clue denotes either an entire outer strip's total or the first filled
value seen from that edge. The required result is the product of the areas of
the orthogonally connected empty regions.

This is an original summary, not a replacement for the official diagram or
full statement.

## Key Observations

Every outer row or column is made from two legal 7-cell strips that overlap in
two cells. If the overlap values are (u,v), each local strip sums to 20, so
the complete 12-cell strip has total

\[
20+20-(u+v)=40-(u+v).
\]

Because (0\leq u,v\leq7), a complete-strip total lies between 26 and 40.
Thus a blue value above 7 must be a sum clue, while a blue value from 1 to 7
must be a first-visible-value clue; the intended meaning is not ambiguous.
For example, a clue of 40 forces its two shared cells to be empty, and a clue
of 33 forces their sum to be 7.

There are only finitely many legal 7-cell strips. Choose the four occupied
positions in \(\binom74=35\) ways. The ordered positive values in
\(\{1,\ldots,7\}\) that total 20 number

\[
\binom{19}{3}-4\binom{12}{3}+6\binom{5}{3}=149,
\]

by inclusion-exclusion after subtracting 1 from every value. Therefore there
are exactly \(35\cdot149=5{,}215\) legal local-line patterns: a small enough
domain for exhaustive, reproducible search.

## Hints

<details><summary>Hint 1</summary>

Treat a long blue clue as a total. The two cells shared by the two 7-cell
segments are then constrained immediately.

</details>

<details><summary>Hint 2</summary>

Generate every 7-cell pattern with four nonzero entries totaling 20, rather
than guessing individual cells.

</details>

<details><summary>Hint 3</summary>

After line patterns agree at intersections, use the required counts of each
digit in all four 7-by-7 windows and the no-full-2-by-2 condition to propagate
further.

</details>

## Solution Approach

The program represents an empty cell by 0. It creates 48 local constraints:
the left and right 7-cell sections of every one of the 12 rows, and the top
and bottom 7-cell sections of every one of the 12 columns. It filters the
5,215 patterns for each section using supplied values, first-visible clues,
and overlap sums.

For each cell, the remaining possibilities must be supported by *every*
incident horizontal or vertical section. Repeatedly removing unsupported
patterns, enforcing each small grid's digit multiplicities, and forcing an
empty cell in any nearly full 2-by-2 block leaves a small residual search. A
depth-first search branches on the cell with the fewest values, so it remains
an exact search rather than a heuristic fill.

## Detailed Derivation

Let a local line be \((x_0,\ldots,x_6)\). Its rules are

\[
\#\{i:x_i>0\}=4,\qquad \sum_{i=0}^6x_i=20,
\]

with nonzero values in \(\{1,\ldots,7\}\). The enumeration above produces
all and only the 5,215 lines satisfying these equations.

For an outer row, its left line occupies columns 0 through 6 and its right
line occupies columns 5 through 11. Hence only columns 5 and 6 are counted
twice. The same argument applies vertically to rows 5 and 6. A 40 clue at the
top of a column, for instance, yields \(u+v=40-40=0\), so both cells in that
vertical overlap are 0. A row clue of 33 yields \(u+v=7\). A small clue is
instead applied as a prefix condition: a left clue of 5 says the first
nonzero cell encountered from column 0 is 5; a right clue is handled from the
opposite end.

The code begins with 20,245 local candidate lines after these direct filters.
It intersects candidate supports at shared cells, then applies the following
exact implications inside each 7-by-7 window for every digit \(d\):

- if exactly \(d\) cells can still be \(d\), all of them are \(d\);
- if \(d\) cells are already forced to \(d\), remove \(d\) from every other
  cell in that window.

It also rejects a 2-by-2 square with no possible zero, or fixes the only cell
that can still be zero. Propagation fixes 113 of the 144 cells. Exhaustively
branching on the remaining domains produces one board satisfying every rule:

```text
. 5 . 6 . 3 6 . . . 7 4
. 7 7 1 . . 5 . 4 6 5 .
. . . 7 5 3 5 . 6 . 6 .
6 4 3 . . 7 . 5 7 1 . .
7 . . . 2 7 4 2 . . . 7
2 . 6 6 6 . . 6 3 7 . 4
5 4 4 . 7 . . 7 . 6 2 5
7 . . . 1 5 7 1 . . 7 .
. 5 3 7 . 5 . . 5 . 4 6
6 5 . . . 7 2 . 6 . . 5
. 6 7 3 . . 4 6 6 4 . .
. . . 4 6 3 7 . . 3 7 .
```

Here dots are empty cells. The validator independently rechecks all four
digit-count profiles, every local row and column, all edge clues, all 2-by-2
blocks, and connectivity. The empty-component areas, including the irrelevant
area-one components, are

\[
(1,1,1,1,1,2,3,3,4,4,4,5,5,6,6,8,9).
\]

Consequently the requested product is

\[
2\cdot3^2\cdot4^3\cdot5^2\cdot6^2\cdot8\cdot9
=74{,}649{,}600.
\]

## Algorithm or Computational Method

`solution.py` implements the derivation without network access or third-party
packages.

1. It enumerates legal 7-cell lines.
2. It filters the 48 local line domains from the transcription of the givens
   and edge clues.
3. It propagates shared-cell supports, digit counts, and 2-by-2 emptiness.
4. It exhaustively resolves any residual domains with a minimum-remaining-
   values branch order.
5. It validates the completed board independently, flood-fills empty cells,
   and multiplies their component areas.

The official image is neither downloaded by the program nor included in this
repository.

## Complexity

There are 5,215 possible local lines and 48 local constraints. One propagation
pass is \(O(48\cdot5{,}215\cdot7)\) in the loose worst-case bound, plus small
window and 2-by-2 scans. The residual depth-first phase is exponential in the
number of unresolved cells in principle, bounded by \(O(8^U)\), but the
instance's propagation leaves a tiny deterministic search. Space is
\(O(48\cdot5{,}215+12^2)\) before pruning.

## Implementation

From the repository root:

```bash
python3 puzzles/2023/2023-02-twenty-four-seven-four-in-one/solution.py
pytest puzzles/2023/2023-02-twenty-four-seven-four-in-one/test_solution.py
```

The program prints the completed 12-by-12 board, its empty-component sizes,
and `answer: 74649600`.

## Verification

Verification has four independent layers:

1. The candidate generator contains every legal local line by direct finite
   enumeration; its 5,215 count is also checked in tests.
2. The solver explores every remaining cell branch deterministically and finds
   exactly one board after all numerical, local, connectivity, and 2-by-2
   checks.
3. A separate validator recomputes every rule from the finished board and a
   flood fill recomputes the empty-region product.
4. Only after this independent derivation was complete, its final product was
   compared with Jane Street's published final result; they agree.

## Final Answer

The product of the empty-region areas is **74,649,600**.

## Assumptions and Limitations

- The given digits and edge-clue positions were transcribed manually from the
  official puzzle image; the image is not redistributed here.
- `0` in code and `.` in the displayed board mean an empty cell.
- The solver checks connectivity within each outlined 7-by-7 grid and also
  confirms that the completed outer layout is connected; the final board meets
  both checks.
- The official solution was consulted only after the independent finite search
  yielded the product above.

## Official Reference

[Jane Street: Twenty Four Seven (Four-in-One)](https://www.janestreet.com/puzzles/twenty-four-seven-four-in-one-index/)
