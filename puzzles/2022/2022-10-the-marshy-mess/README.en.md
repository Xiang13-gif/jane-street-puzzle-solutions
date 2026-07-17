# The Marshy Mess — English Solution

## Metadata

- Date: 2022-10-01
- Official puzzle: https://www.janestreet.com/puzzles/the-marshy-mess-index/
- Status: verified
- Verification status: verified
- Verification method: exhaustive single-clue repair of all four Hashi fields, doubled-bridge extraction, and two exact probability calculations
- Topics: Hashiwokakero, constraint satisfaction, bridge, conditional probability, combinatorics
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

Four Hashiwokakero (Hashi, or Bridges) fields are shown. In every field exactly
one island displays an incorrect required number of bridges. The solver must
repair and solve all four fields, inspect the completed spans for a hidden
instruction, and submit a rational number. The narrative also contains
deliberate references to playing cards and four-player bridge. This summary
does not reproduce the diagrams or the full official text.

## Key Observations

A normal Hashi solution obeys four constraints:

1. bridges join only horizontally or vertically visible neighboring islands;
2. a neighbor pair receives zero, one, or two bridges;
3. bridges do not cross; and
4. the total incident bridges at each island equals its clue, while all islands
   belong to one connected component.

Because one clue per field is wrong, we can test each island as the possible
error, substitute every feasible different degree, and solve the resulting
ordinary Hashi instance. Only one repair survives in each field.

The corrected values are `5, 4, 3, 1`. They sum to 13 and therefore look like
the four suit lengths of a bridge hand. Meanwhile, the double bridges form
block-letter words that read:

```text
PROB / NO ACES / GIVEN / SHAPE
```

Thus the requested number is the probability of holding no aces, conditional
on a bridge hand having suit shape 5-4-3-1.

## Hints

<details><summary>Hint 1</summary>

Treat every island in turn as the one bad clue. A candidate repair must permit
a connected, noncrossing standard Hashi solution.

</details>

<details><summary>Hint 2</summary>

After solving, temporarily ignore all single bridges and islands. Read the
double bridges as thick strokes.

</details>

<details><summary>Hint 3</summary>

The four repaired numbers add to the number of cards in a bridge hand. The
hidden words specify a conditional event, not the probability of that shape
itself.

</details>

## Solution Approach

Transcribe each island as `(row, column, displayed clue)`, without retaining
the official artwork. Generate one candidate edge from each island to its
nearest visible neighbor to the right and below. For every possible wrong
island and replacement clue, use backtracking to assign every edge a
multiplicity in `{0,1,2}` while enforcing degree bounds and crossing
restrictions. At a completed assignment, test connectivity.

The unique solutions identify the repaired numbers. Rendering only
multiplicity-two edges reveals the probability instruction. Finally compute
the conditional probability exactly with `Fraction` and verify it by a second
counting formula.

## Detailed Derivation

### 1. Unique repairs

The program uses zero-based coordinates in its text transcription:

| Field | Wrong island | Displayed | Correct | Double-bridge text |
|---|---:|---:|---:|---|
| 1 | `(4, 2)` | 2 | 5 | `PROB` |
| 2 | `(6, 12)` | 1 | 4 | `NO ACES` |
| 3 | `(6, 4)` | 5 | 3 | `GIVEN` |
| 4 | `(10, 10)` | 4 | 1 | `SHAPE` |

For every row, no alternative island or replacement value admits a valid
Hashi completion. The valid repaired instance also has one bridge layout, so
the doubled-span lettering does not rely on choosing among multiple solutions.

The corrected clues in diagram order give

```text
(5, 4, 3, 1).
```

### 2. Interpret the extraction

Four people play contract bridge with a 52-card deck, and each receives 13
cards. A hand's *shape* is its four suit counts, conventionally written in
descending order. Hence `5-4-3-1` means one suit contributes five cards, one
four, one three, and one one.

The doubled spans say “probability no aces given shape”. We must therefore
calculate

\[
\Pr(\text{no aces}\mid\text{suit counts }5,4,3,1),
\]

not \(\Pr(\text{shape }5,4,3,1)\).

### 3. Suit-by-suit probability

Condition on a particular suit contributing \(k\) cards. Its chosen ranks form
a uniformly random \(k\)-subset of that suit's 13 cards. Twelve cards are
non-aces, so

\[
\Pr(\text{no ace from that suit}\mid k)
 = \frac{\binom{12}{k}}{\binom{13}{k}}
 = \frac{13-k}{13}.
\]

Apply this to \(k=5,4,3,1\):

\[
\begin{aligned}
\Pr(\text{no aces}\mid5,4,3,1)
&=\frac{8}{13}\frac{9}{13}\frac{10}{13}\frac{12}{13}\\
&=\frac{8640}{28561}\\
&\approx 0.3025104.
\end{aligned}
\]

The four suit lengths are distinct, but their assignment to named suits does
not affect this product. Therefore the same value holds when conditioning only
on the unordered shape.

### 4. Independent exact count

For any fixed assignment of the four lengths to the four suits, the number of
compatible hands is

\[
\prod_{k\in\{5,4,3,1\}}\binom{13}{k}.
\]

The ace-free compatible hands number

\[
\prod_{k\in\{5,4,3,1\}}\binom{12}{k}.
\]

Their ratio reduces to the same fraction \(8640/28561\). Since the denominator
is \(13^4\) and the numerator is not divisible by 13, the displayed fraction is
in lowest terms.

## Algorithm or Computational Method

The Hashi engine builds a visibility graph and precomputes crossing edge pairs.
During backtracking, a partial assignment is rejected whenever a remaining
island degree falls outside the interval attainable by its unassigned edges.
An edge forced to cross a positive edge has domain `{0}`. Completed assignments
are accepted only if their positive edges connect every island.

For repair discovery, the engine tries every feasible replacement at every
island and retains solutions only when the replacement differs from the
displayed clue. The solver then rasterizes double bridges as `#` strokes for
human-readable extraction. The probability module implements both the
per-suit product and the binomial-count ratio using exact rational arithmetic.

## Complexity

If a field has \(N\) islands and \(E\) visibility edges, exhaustive bridge
assignment has worst-case time \(O(N\,3^E)\) over all repair candidates; degree
and crossing propagation make these instances much smaller in practice.
Search space is \(O(N+E)\) along one recursion path, excluding stored solutions.
The final probability calculation is constant time for four suits.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2022/2022-10-the-marshy-mess/solution.py
pytest puzzles/2022/2022-10-the-marshy-mess/test_solution.py
```

The program prints the four repairs, ASCII renderings of the double bridges,
the shape, and:

```text
answer = 8640/28561 = 0.3025104
```

## Verification

Verification has five layers:

1. a manually checkable three-island reduced case tests the Hashi engine;
2. exhaustive repair search finds exactly one correction and one solution per
   field;
3. the solver's doubled spans visibly reproduce all four instruction fragments;
4. two exact probability derivations agree on `8640/28561`; and
5. after the independent reconstruction, the result was compared with Jane
   Street's published answer and matched.

Tests also reject malformed bridge shapes.

## Final Answer

\[
\boxed{\frac{8640}{28561}\approx 0.3025104}
\]

This is the probability that a bridge hand has no aces **given** that its shape
is 5-4-3-1.

## Assumptions and Limitations

- Standard Hashi rules are used, including global connectivity and at most two
  bridges between a visible pair.
- Exactly one displayed clue per field is allowed to change.
- Diagram coordinates were manually transcribed; the official image is not
  redistributed.
- Reading the doubled bridges as block letters is a visual step documented by
  deterministic ASCII output.
- The four suit lengths may be assigned to suits in any order; the conditional
  probability is permutation-invariant.

## Official Reference

[Jane Street: The Marshy Mess](https://www.janestreet.com/puzzles/the-marshy-mess-index/)
