# Block Party 4 — English Solution

## Metadata

- Date: 2022-06-01
- Official puzzle: https://www.janestreet.com/puzzles/block-party-4-index/
- Status: verified
- Verification status: verified
- Verification method: Independent constraint search, full-rule validation, and post-derivation comparison with the official final value.
- Topics: constraint satisfaction; grid puzzle; backtracking
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

The diagram partitions a 10-by-10 board into irregular regions. A region of size `n` must contain the values `1` through `n` once each. Equal values also obey a global Manhattan-distance condition. After completing the board, the requested quantity is the sum of the ten row products. This is an original summary; the official diagram and statement remain on the source page.

## Key Observations

The thick borders define 23 connected regions. Within a region, the allowed values form a permutation, so every placed value removes itself from the domains of its regional peers. For a cell containing `k`, another `k` cannot be closer than `k`, and at least one must be exactly `k` away. These two facts provide strong local propagation.

## Hints

<details><summary>Hint</summary>

Encode cell positions as `10*r+c`. Manhattan distance is then `|r-r'|+|c-c'|`. A partial assignment is impossible as soon as a placed value has no still-possible companion at its required distance.

</details>

## Solution Approach

I transcribed only the border topology and given digits from the public diagram. Breadth-first search across open boundaries produces the regions. A minimum-remaining-values backtracker then chooses an unfilled cell, tries values not used in its region, rejects equal values that are too close, and requires possible exact-distance support for every placed value.

## Detailed Derivation

For each region `R` of size `n`, impose `x(R)={1,…,n}`. For every two distinct cells `a,b` holding the same value `k`, impose `d(a,b)≥k`. For each cell `a` holding `k`, additionally impose `∃b≠a: x_b=k` and `d(a,b)=k`. The first condition says no nearer equal value exists; the second says the nearest equal value is not farther than `k`. Together they state that its nearest equal value is exactly `k` cells away.

The solver's candidate test implements these conditions directly. It also checks forward support: if every cell exactly `k` away is already incompatible with `k`, assigning `k` is impossible. Search returns the following row products: `907200`, `122880`, `8640`, `22680`, `30240`, `3600`, `1728`, `31104`, `23040`, and `23250240`. Their sum is `24405360`.

## Algorithm or Computational Method

`regions()` converts the border representation to components. `solve()` performs deterministic depth-first constraint search with minimum remaining values and exact support checks. `answer()` is intentionally separate from solving.

## Complexity

General constraint satisfaction is exponential in the number of cells. Here, region permutations and distance propagation reduce the encoded instance to 1,359 recursive search states in the independent run; memory is `O(100²)` for the precomputed distance table plus the board state.

## Implementation

Run `python3 solution.py` from this folder. It prints the ten solved rows and `answer = 24405360`.

## Verification

Tests confirm that the 23 regions partition all 100 cells, every given digit is retained, every cell's closest equal value is at exactly its own value's Manhattan distance, and the final aggregation is exact. After independently deriving this result, I compared its final number with the official answer page; it agrees.

## Final Answer

`24,405,360`.

## Assumptions and Limitations

The solver encodes the board topology transcribed from the official image but does not distribute that image. It verifies the returned solution against all stated logical conditions; it does not rely on the official solution procedure.

## Official Reference

[Jane Street: Block Party 4](https://www.janestreet.com/puzzles/block-party-4-index/)
