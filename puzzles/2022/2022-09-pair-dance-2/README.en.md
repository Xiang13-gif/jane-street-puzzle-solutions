# Pair Dance 2 — English Solution

## Metadata

- Date: 2022-09-01
- Official puzzle: https://www.janestreet.com/puzzles/pair-dance-2-index/
- Status: verified
- Verification status: verified
- Verification method: all 12 answers are checked against their tuples, the marked-letter extraction is reproduced, and the final tuple is recomputed
- Topics: wordplay, letter pairs, distance tuples, anagram
- Difficulty: intermediate
- Implementation language: Python

## Original Problem Summary

The puzzle supplies twelve short wordplay clues. Each clue is accompanied by a
tuple, with one tuple member visually emphasized. Solvers must infer what the
numbers measure, solve the clues, use the marked values for a second
extraction, and finally return a tuple representing an English word. No full
official clue list is reproduced here.

## Key Observations

Every intended answer has a special property: each distinct letter occurs
exactly twice. List the letters in the order in which they first appear. For
each letter, subtract the position of its first occurrence from the position of
its second occurrence. The resulting distances are precisely the printed
tuple.

For example, `APPALL` has pairs

```text
A: positions 1 and 4 → 3
P: positions 2 and 3 → 1
L: positions 5 and 6 → 1
```

and therefore has signature `(3, 1, 1)`. This explains both “Pair” in the title
and why a tuple can identify the structure of a clue answer.

## Hints

<details><summary>Hint 1</summary>

The tuple length is half the answer length. Look for answers in which every
letter has a partner.

</details>

<details><summary>Hint 2</summary>

Order letter pairs by their first occurrence and measure the index difference
inside each pair.

</details>

<details><summary>Hint 3</summary>

The emphasized tuple member selects the letter belonging to that pair. The
last sentence hints how to reorder the extracted letters.

</details>

## Solution Approach

Solve each clue subject to two simultaneous constraints: its ordinary meaning
and its distance signature. Recover the letter associated with the emphasized
distance. The twelve selected letters form an anagram. The wording about
something happening “by chance” points to the compound word made from
`HAPPEN` and `CHANCE`. We then apply the original pair-distance rule one last
time to that word.

## Detailed Derivation

Use one-based positions for readability; subtracting two positions gives the
same distance as the zero-based implementation. The twelve rows are:

| Paraphrased clue sense | Answer | Letter pairs in first-seen order | Signature | Marked letter |
|---|---|---|---|---|
| fill with revulsion | `APPALL` | A(1,4), P(2,3), L(5,6) | `(3,1,1)` | P |
| placates | `APPEASES` | A(1,5), P(2,3), E(4,7), S(6,8) | `(4,1,3,2)` | A |
| summons to answer a charge | `ARRAIGNING` | A(1,4), R(2,3), I(5,8), G(6,10), N(7,9) | `(3,1,3,4,2)` | N |
| a preserved relish | `CHOWCHOW` | C(1,5), H(2,6), O(3,7), W(4,8) | `(4,4,4,4)` | C |
| a tiny-grained staple | `COUSCOUS` | C(1,5), O(2,6), U(3,7), S(4,8) | `(4,4,4,4)` | C |
| a person fitting shoes to a horse | `HORSESHOER` | H(1,7), O(2,8), R(3,10), S(4,6), E(5,9) | `(6,6,7,2,4)` | H |
| title of a 1990s spoof when spaced | `HOTSHOTS` | H(1,5), O(2,6), T(3,7), S(4,8) | `(4,4,4,4)` | H |
| digestive organs | `INTESTINES` | I(1,7), N(2,8), T(3,6), E(4,9), S(5,10) | `(6,6,3,5,5)` | E |
| ordinary property of mathematical sets | `NONORDERED` | N(1,3), O(2,4), R(5,8), D(6,10), E(7,9) | `(2,2,3,4,2)` | N |
| exercise made easier by swinging | `PULLUP` | P(1,6), U(2,5), L(3,4) | `(5,3,1)` | P |
| become visible once more | `REAPPEAR` | R(1,8), E(2,6), A(3,7), P(4,5) | `(7,4,4,1)` | E |
| a fellow player, perhaps the next batter | `TEAMMATE` | T(1,7), E(2,8), A(3,6), M(4,5) | `(6,6,3,1)` | A |

Reading the marked letters gives

```text
P A N C C H H E N P E A
```

Their multiplicities are

```text
A×2, C×2, E×2, H×2, N×2, P×2.
```

Thus the final result must itself obey the “each letter twice” rule. The last
instruction's language about chance and occurrence suggests

```text
HAPPEN + CHANCE = HAPPENCHANCE,
```

which uses exactly that multiset. Its pairs are

```text
H(1,8), A(2,9), P(3,4), E(5,12), N(6,10), C(7,11).
```

Taking the six differences in first-seen order yields

```text
(8−1, 9−2, 4−3, 12−5, 10−6, 11−7)
= (7, 7, 1, 7, 4, 4).
```

## Algorithm or Computational Method

`solution.py` normalizes each word, records every letter's two indices in
insertion order, and rejects a word unless every multiplicity equals two. It
then:

1. recomputes all twelve printed signatures;
2. maps each emphasized tuple index back to its letter;
3. checks that the extracted multiset equals the multiset of `HAPPENCHANCE`;
4. computes the final signature rather than storing the requested tuple as an
   unexplained constant.

## Complexity

For a word of length \(n\), building its position table and signature takes
\(O(n)\) time and \(O(u)\) space, where \(u\) is the number of distinct
letters. Processing all clue answers is linear in their total length.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2022/2022-09-pair-dance-2/solution.py
pytest puzzles/2022/2022-09-pair-dance-2/test_solution.py
```

Expected final lines:

```text
word = HAPPENCHANCE
answer = (7, 7, 1, 7, 4, 4)
```

## Verification

The automated verifier proves that every proposed clue answer has exactly
paired letters and exactly the advertised signature. It independently checks
the twelve marked letters, their anagram multiset, and all six distances in the
final word. Invalid inputs containing unpaired letters are also tested. The
result agrees with Jane Street's published final result, but that agreement is
not used by the program.

## Final Answer

The English word is **HAPPENCHANCE**, represented by
**`(7, 7, 1, 7, 4, 4)`**.

## Assumptions and Limitations

- A tuple distance is the difference between the two letter positions, not the
  number of intervening characters.
- Letter pairs are ordered by first occurrence.
- Punctuation and spaces are ignored.
- The visually emphasized tuple positions were transcribed from the official
  HTML.
- A search-result snippet exposed the published final word during research.
  The derivation and all mechanical checks above were nevertheless rebuilt
  from the puzzle data; no official solution prose was used.

## Official Reference

[Jane Street: Pair Dance 2](https://www.janestreet.com/puzzles/pair-dance-2-index/)
