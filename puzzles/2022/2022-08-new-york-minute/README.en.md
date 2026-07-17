# New York Minute — English Solution

## Metadata

- Date: 2022-08-01
- Official puzzle: https://www.janestreet.com/puzzles/new-york-minute-index/
- Status: verified
- Verification status: verified
- Verification method: deterministic word-search reconstruction, unique-placement checks, answer extraction, and comparison with the official final location after the independent derivation
- Topics: word search, metric prefixes, substitution cipher, extraction
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

The puzzle presents a square of unusual-looking text and asks the solver to
finish a set of New York errands and determine the final meeting place. The
entries run in straight lines through the grid, as in a word search, but their
letters must first be transformed. Every intended errand has at least four
letters. This summary intentionally omits the full official instructions and
artwork.

## Key Observations

The Greek letter `μ` is the symbol for the SI prefix *micro*. Together with the
title's emphasis on something small, it points to the ordered prefix symbols

```text
d, c, m, μ, n, p, f, a, z, y
```

for deci, centi, milli, micro, nano, pico, femto, atto, zepto, and yocto.
Moving each lower-case prefix symbol one position toward the smaller end gives

```text
d→c, c→m, m→μ, μ→n, n→p, p→f, f→a, a→z, z→y.
```

All other characters remain unchanged. This explains the otherwise improbable
mix of ordinary letters and `μ`. Capital `Y` is distinct from lower-case `y`
and is not transformed.

## Hints

<details><summary>Hint 1</summary>

Interpret `μ` as a unit-prefix symbol and arrange it with the other one-letter
metric prefixes.

</details>

<details><summary>Hint 2</summary>

Encode a plausible New York destination by advancing each lower-case prefix
symbol one rung toward a smaller unit, then search in all eight straight-line
directions.

</details>

<details><summary>Hint 3</summary>

After crossing all legitimate entries, use the stated four-letter minimum to
identify one short word that should also be crossed out.

</details>

## Solution Approach

First infer the prefix substitution, then propose New York destinations or
errands and encode their names. A candidate is accepted only if its encoded
form occurs exactly once in one of the eight word-search directions. Crossing
the resulting 23 entries leaves 13 cells in row-major order. Two of those cells
belong to a three-letter `BUS`, which is excluded by the minimum-length rule.
Removing them and applying the inverse substitution reveals the final place.

## Detailed Derivation

Let \(E\) be the one-step encoding above. Spaces are removed and letters are
converted to lower case before applying \(E\). For example,

```text
centralpark → meptrzlfzrk
bronxzoo    → bropxyoo
```

The location normally written “New Museum” appears as the rebus `newμseum`,
where `μ` supplies the initial “mu” sound of “museum”. It therefore encodes as
`pewnseuμ`.

Searching the 15-by-15 transcription produces exactly one placement for each
of these 23 reconstructed errands:

| Entry | Encoded grid text |
|---|---|
| Bronx Zoo | `bropxyoo` |
| Brooklyn Bridge | `brooklypbricge` |
| Central Park | `meptrzlfzrk` |
| Chinatown | `mhipztowp` |
| Cloisters | `mloisters` |
| Coney Island | `mopeyislzpc` |
| Duane Reade | `cuzperezce` |
| Grand Central | `grzpcmeptrzl` |
| High Line | `highlipe` |
| Holland Tunnel | `hollzpctuppel` |
| Koreatown | `koreztowp` |
| La Guardia | `lzguzrciz` |
| Lincoln Center | `lipmolpmepter` |
| Madison Square | `μzcisopsquzre` |
| New Museum (`newμseum`) | `pewnseuμ` |
| Radio City | `rzciomity` |
| Statue of Liberty | `stztueoaliberty` |
| Stone Street | `stopestreet` |
| subway | `subwzy` |
| taxi | `tzxi` |
| Wall Street | `wzllstreet` |
| Yankee Stadium | `yzpkeestzciuμ` |
| Zabars | `yzbzrs` |

The union of their cells covers 212 of the 225 cells. Reading the other 13
cells from top to bottom and left to right, then reversing the prefix
substitution, gives

```text
L I T T L E U I S T A L Y
```

The apparent extra `U` and `S` sit on the diagonal word `BUS`; its `B` is
already covered by `BRONX ZOO`. There is one other `BUS` in the grid, but it is
entirely contained in the already crossed `SUBWAY`. The explicit rule that an
errand has at least four letters tells us to cross the former short decoy.
Deleting its `U` and `S` leaves

```text
L I T T L E I T A L Y
```

so the meeting place is unambiguous.

## Algorithm or Computational Method

`solution.py` stores only a textual grid transcription. It:

1. implements the prefix map and its inverse;
2. searches every start cell in all eight directions;
3. requires exactly one placement for every reconstructed task;
4. unions the occupied cells;
5. tries both occurrences of `BUS`; and
6. accepts the unique removal whose decoded residue is `littleitaly`.

The code does not download or redistribute the official image.

## Complexity

For a grid with \(R\) rows and \(C\) columns and task lengths
\(L_1,\ldots,L_k\), direct search costs
\(O(RC\sum_i L_i)\) time and \(O(\max_i L_i + RC)\) auxiliary space,
including the covered-cell set. Here \(R=C=15\) and \(k=23\).

## Implementation

From the repository root, run:

```bash
python3 puzzles/2022/2022-08-new-york-minute/solution.py
pytest puzzles/2022/2022-08-new-york-minute/test_solution.py
```

The program prints each task, its encoded form and endpoints, followed by
`answer = Little Italy`.

## Verification

The derivation was checked in four separate ways:

1. all 23 encoded task strings have exactly one straight-line placement;
2. their occupied cells leave the predicted 13-cell residue;
3. only one of the two `BUS` occurrences removes the extraneous residue and
   yields `littleitaly`;
4. after completing this reconstruction independently, the final location was
   compared with Jane Street's published final answer and agreed.

The automated tests cover the substitution, placement uniqueness, both `BUS`
occurrences, and the final extraction.

## Final Answer

The final meeting place is **Little Italy**.

## Assumptions and Limitations

- Grid coordinates and the task list were reconstructed from the official
  puzzle image; the image itself is not included here.
- Searches are case-insensitive except that an intentional capital `Y` is
  preserved when reversing the prefix substitution.
- `newμseum` is interpreted as the rebus “New Museum”.
- The official final answer was consulted only after the independent
  derivation was complete.

## Official Reference

[Jane Street: New York Minute](https://www.janestreet.com/puzzles/new-york-minute-index/)
