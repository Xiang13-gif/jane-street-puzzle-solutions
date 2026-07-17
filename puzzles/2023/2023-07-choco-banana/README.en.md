# Choco Banana — English Solution

## Metadata

- Date: 2023-07-01
- Official puzzle: https://www.janestreet.com/puzzles/choco-banana-index/
- Status: solved
- Verification status: not verified
- Verification method: a local, uncommitted Z3 finite Boolean-region model found the grid and returned unsatisfiable when that 240-cell grid was blocked; a separate standard-library certificate checker recomputes component shapes, row counts, and the product. The official coordinate-and-number map is not retained, so the search tool is not reproducible from this repository and this remains solved rather than verified.
- Topics: grid puzzle, connected components, constraint satisfaction, polyominoes, Boolean modelling
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

Choose one of two states for every cell of a numbered rectangular grid. Cells
of the same state are grouped by orthogonal connectivity. A number records the
area of its own group. One state is allowed only in rectangular groups, while
the other state is allowed only in nonrectangular groups. After finding a
legal colouring, multiply the number of cells in the latter state in each
row. This is a concise original description; the official page supplies the
complete puzzle material.

## Key Observations

For a clue cell $c$ with number $n$, its entire monochromatic component
has exactly $n$ cells. Thus two clues in one component must have the same
number, and a component containing a clue of a different number is impossible.

For a Boolean search, let $x_v$ say whether cell $v$ is shaded. Starting
from a clue $c$, define reachable cells by

\[
R_0=\{c\},\qquad
R_{t+1}=R_t\cup\{v:x_v=x_c\text{ and }v\text{ is adjacent to some }u\in R_t\}.
\]

If the component has $n$ cells, every one of its cells is reached by step
$n-1$, so the exact condition is $|R_{n-1}|=n$. This avoids guessing a
component's shape in advance.

The checked-in certificate checker does not trust any component-shape shortcut:
it extracts every component by breadth-first search and tests whether its
bounding box is full. Its generic API can also test caller-supplied clue maps,
but the official coordinate-and-number map is not redistributed here.

## Hints

<details><summary>Hint 1</summary>

Treat each number as a constraint on a whole connected component, not only on
the cells immediately surrounding the number.

</details>

<details><summary>Hint 2</summary>

A component of area $n$ has graph diameter at most $n-1$, which makes the
finite reachability recurrence sufficient.

</details>

<details><summary>Hint 3</summary>

Check the final diagram at component level. Checking only individual 2-by-2
patterns does not by itself document all clue areas.

</details>

## Solution Approach

During private research, I entered the 48 numerical positions into a local
Boolean constraint model without using a solved diagram. The coordinate map is
not stored in this repository because it is source puzzle material. The local
Z3 model enforced each clue's finite reachability cardinality, excluded shaded
concave corners, and excluded every possible unshaded rectangular component.
It found the candidate, then returned unsatisfiable after that complete
240-cell candidate was blocked. The candidate is separately checked by the
non-source-data certificate checker in `solution.py`.

The checker obtains the following unshaded-cell counts, from top row to bottom
row:

```text
15, 6, 12, 9, 11, 12, 11, 7, 8, 16, 8, 8
```

## Detailed Derivation

### Encoding a clue component

The recurrence for $R_t$ above is an exact breadth-first expansion through
cells whose state matches the clue cell. A path in a component with $n$
vertices can be made simple, so it has at most $n-1$ edges. Therefore all
cells of a valid clue component occur in $R_{n-1}$; conversely, the recurrence
includes only cells connected to the clue through the same state. Requiring

\[
|R_{n-1}|=n
\]

is consequently equivalent to the clue-area rule.

### Rectangle constraints

For shaded cells, a connected nonrectangle has a concave grid corner (a hole
also has such a corner). The four cells surrounding that corner form a 2-by-2
block with exactly three shaded cells. Hence the model forbids every such
three-shaded 2-by-2 block. The final checker gives the stronger direct test:
for a component $C$, it compares $|C|$ with the area of its smallest
axis-aligned bounding box.

For every board rectangle $Q$, let $N(Q)$ be the orthogonal neighbours
outside it. An unshaded component is exactly $Q$ precisely when every cell
of $Q$ is unshaded and every cell of $N(Q)$ is shaded. Excluding this
finite condition for every $Q$ enforces the nonrectangle rule for unshaded
components.

### Independent certificate and extraction

The returned grid has 14 unshaded components, with sorted areas

```text
3, 5, 6, 7, 8, 8, 8, 9, 9, 10, 11, 12, 12, 15.
```

Each is nonrectangular. The checker also finds that every shaded component is
rectangular. The local model, rather than the checked-in source-material-free
certificate, checked all 48 clue areas. Finally, the requested extraction is

\[
15\cdot6\cdot12\cdot9\cdot11\cdot12\cdot11\cdot7\cdot8\cdot16\cdot8\cdot8
=809{,}321{,}103{,}360.
\]

## Algorithm or Computational Method

The local development search used 240 Boolean cell variables. For every clue
of value $n$, it introduced only reachability variables within Manhattan
distance $n-1$, then imposed the recurrence and the cardinality equation. It
used finite rectangle exclusions for unshaded components. The Z3 model was
rerun after blocking all 240 assignments of the returned grid and was
unsatisfiable. This is an exact constraint formulation, not a simulation.

The checked-in Python program is deliberately dependency-free. It stores the
independently found grid as a certificate and recomputes component geometry
and the answer using breadth-first search. It accepts an optional generic clue
map for reusable area tests, but does not retain the original map. The Z3
research model is intentionally not committed or made a repository dependency;
this separates the local source-data search from the published certificate.

## Complexity

For a board with $R$ rows, $C$ columns, and $K$ clues, the certificate
checker uses $O(RC)$ space and $O(RC+Kq)$ time, where $q$ is the number
of monochromatic components. The development constraint search is exponential
in the worst case, as expected for a finite two-state grid puzzle; limiting
each clue expansion to radius $n-1$ substantially reduces its fixed-instance
model.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2023/2023-07-choco-banana/solution.py
pytest puzzles/2023/2023-07-choco-banana/test_solution.py
```

The program prints the row counts above and `answer = 809321103360`.

## Verification

The candidate was produced from an independent finite Z3 region model and is
then checked by a separate implementation that does not use reachability
variables. Blocking the complete candidate in the exact local model returned
unsatisfiable, so the privately entered instance has no second model. The
deterministic tests cover the exact row-count product, both rectangle rules,
malformed grids, a deliberately damaged grid, and a synthetic caller-supplied
clue map.

The Z3 model was a local, uncommitted research tool rather than a checked-in
dependency-free repository solver. The repository retains a complete answer
certificate but not the search tool itself, so the record remains `solved`,
not `verified`.

## Final Answer

The requested product is **809,321,103,360**.

## Assumptions and Limitations

- Components use orthogonal, not diagonal, adjacency.
- The 48 official coordinate-and-number entries were used only in the local
  research model and are not stored here; no official image, complete clue
  map, or solution text is redistributed.
- A local exact search found no second model, but its Z3 implementation is not
  retained as a repository dependency. The checked-in standard-library code
  verifies the answer certificate only; that is why the status is `solved`
  rather than `verified`.

## Official Reference

[Jane Street: Choco Banana](https://www.janestreet.com/puzzles/choco-banana-index/)
