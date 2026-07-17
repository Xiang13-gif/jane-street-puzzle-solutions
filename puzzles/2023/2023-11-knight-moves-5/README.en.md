# Knight Moves 5 — English Solution

## Metadata

- Date: 2023-11-01
- Official puzzle: https://www.janestreet.com/puzzles/knight-moves-5-index/
- Status: researching
- Verification status: not verified
- Verification method: local 3-D move and stationary-sink rules are implemented and tested; no global longest-tour certificate exists yet
- Topics: 3-D knight graph, dynamic state space, exact rational arithmetic, optimization
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

An altitude-labelled square board is treated as a three-dimensional landscape. A traveller starts at one marked corner and must reach the opposite corner by 3-D knight moves. Waiting changes a whole equal-altitude class and its diametric counterpart, so later moves depend on the full history. The aim is to maximize legal waiting time subject to visit and necessary-wait rules. This is an original concise summary; the official page has the complete input.

## Key Observations

- A legal jump has absolute coordinate differences that are a permutation of `(0,1,2)`.
- Planar `(1,2)`, `(0,2)`, and `(0,1)` displacements require altitude differences `0`, `1`, and `2`, respectively.
- A wait changes an equality class rather than one cell, while a diametric opposite point can change in the other direction.
- The visit cap makes the path finite, but does not by itself discretize every possible wait. An optimizer must derive and exhaust all event times.

## Hints

<details><summary>Hint 1</summary>

Separate the planar displacement from the altitude difference before modelling any sinking.

</details>

<details><summary>Hint 2</summary>

Use exact rational values: binary floating point can falsely split an equal-altitude class.

</details>

## Solution Approach

This record deliberately stops before claiming a maximum. It formalizes local jump and wait transitions so a future search can operate on exact states. The full source altitude board is not copied here. The missing step is a globally exhaustive search that also certifies the necessary-wait condition.

## Detailed Derivation

Let a current point have altitude `A`, let `S` be the current same-altitude class, and let `o` be its diametric opposite. If `o` has altitude `A`, it is excluded from the moving class. With `n=|S|` and a wait of `t` minutes,

\[
H_i'=H_i-\frac{t}{n}\quad(i\in S),
\]

and, when `o` was not in that class,

\[
H_o'=H_o+\frac{t}{n}.
\]

All other heights remain fixed during the wait. Requiring the sorted absolute 3-D differences to be `(0,1,2)` yields

\[
\begin{array}{c|c}
\{|dx|,|dy|\} & |\Delta z|\\ \hline
\{1,2\} & 0\\
\{0,2\} & 1\\
\{0,1\} & 2
\end{array}
\]

Equating a changed altitude difference to one of these targets generates candidate event times. It is not yet a proof that a selected sequence has maximum total waiting time.

## Algorithm or Computational Method

`solution.py` supplies exact local operations only:

- `is_three_dimensional_knight_move` checks the `(0,1,2)` condition;
- `required_altitude_difference` maps planar displacement to vertical need;
- `sink_while_waiting` applies one rational stationary update.

It intentionally retains neither the official altitude board nor a claimed optimal tour.

## Complexity

The local predicates use `O(1)` time. A sink update takes `O(m)` for `m` stored points because it identifies the equality class. No global complexity is claimed because the optimization algorithm is unfinished.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2023/2023-11-knight-moves-5/solution.py
pytest puzzles/2023/2023-11-knight-moves-5/test_solution.py
```

The program reports research status rather than inventing a tour.

## Verification

Tests cover the three planar/vertical cases, legal and illegal 3-D knight moves, a shared-altitude sinking group, and the same-height opposite exception. They validate local rules only, not a longest tour.

## Final Answer

Not yet determined. No maximum tour length or tour is claimed.

## Assumptions and Limitations

- The waiting update follows the recorded equal-altitude and opposite-point interpretation; a complete solver must re-check all wording edge cases.
- The full altitude board and submitted tours are omitted to avoid redistributing a reconstructible official input.
- This record remains `researching` until an independently checked global optimality certificate exists.

## Official Reference

[Jane Street: Knight Moves 5](https://www.janestreet.com/puzzles/knight-moves-5-index/)
