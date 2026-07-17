# Game Night! — English Solution

## Metadata

- Date: 2023-05-01
- Official puzzle: https://www.janestreet.com/puzzles/game-night-index/
- Status: solved
- Verification status: not verified
- Verification method: a manually derived binary-decoding certificate, with a source-consultation limitation on the final extraction
- Topics: wordplay, binary encoding, Codenames, Scrabble, recursive extraction
- Difficulty: intermediate
- Implementation language: Python

## Original Problem Summary

Three 5-by-5 Codenames-style word boards come with unusually successful
category clues. Treating membership in each clue category as a binary choice
reveals an instruction. Reapply each newly found word property to every board,
then use the remaining exceptional row to obtain one final word. This summary
deliberately omits the official photograph and complete word lists.

## Key Observations

Each five-word row can be read as a five-bit binary integer, from left to
right. Interpret a selected word as `1` and an unselected word as `0`; values
1 through 26 map to `A` through `Z`, while `00000` is a separator.

For instance, the first category row has membership pattern

```text
1 0 0 1 1 = binary 19 = S.
```

The same format is deliberately reusable: the first decoded text describes a
new Boolean property of the board words, which produces a second instruction,
then a third.

## Hints

<details><summary>Hint 1</summary>

For each displayed category, mark only the natural members of that category.
Read every row as a five-bit number.

</details>

<details><summary>Hint 2</summary>

The first hidden sentence is itself a test that divides every board word into
two classes.

</details>

<details><summary>Hint 3</summary>

After the third pass, focus on the one row that remains `00000` in all passes.

</details>

## Solution Approach

The original category selections have sizes 9, 11, and 9. Their 15 binary rows
decode to `SCRABBLESUMODD`. Apply standard Scrabble tile values and mark words
whose total score is odd; this decodes to `LONGERTHANFIVE`. Marking words with
more than five letters then decodes to `MIDDLELETTEROF`.

All three passes leave exactly one row as `00000`. Its five words all have odd
length, so each has a unique middle letter. Read those five letters in order.

## Detailed Derivation

### Category pass

The three category masks produce these row values:

| Board | Five row values | Decoded text |
|---|---|---|
| clothing | `19, 3, 18, 1, 2` | `SCRAB` |
| animal | `2, 12, 5, 19, 21` | `BLESU` |
| food | `13, 15, 4, 4, 0` | `MODD␠` |

Concatenating them gives

```text
SCRABBLE SUM ODD.
```

### Odd Scrabble-score pass

Using the usual English Scrabble point values, a word is selected precisely
when its score is odd. A representative row has bit pattern `01100`, or 12,
giving `L`. Recomputing every score produces the next full mask without
publishing the board words themselves.

The 15 rows decode to

```text
LONGER THAN FIVE.
```

### Length pass and final extraction

Select words whose length is greater than five. The resulting binary values
decode to

```text
MIDDLE LETTER OF.
```

The final row is `00000` in every pass. Inspecting its five odd-length words
gives the unique middle letters

```text
S, I, E, V, E.
```

## Algorithm or Computational Method

`solution.py` stores only the three manually derived Boolean masks and
the five extracted middle letters, rather than a word-board transcription. It
converts each row to a five-bit integer, maps it through `1=A` to `26=Z`,
verifies all three instruction strings, identifies the sole all-zero residual
row, and joins the manually rechecked middle letters.

## Complexity

For (R) encoded rows, decoding takes (O(R)) time and (O(1)) auxiliary space
apart from the fixed output rows. Here (R=15).

## Implementation

From the repository root, run:

```bash
python3 puzzles/2023/2023-05-game-night/solution.py
pytest puzzles/2023/2023-05-game-night/test_solution.py
```

Expected final line:

```text
answer = SIEVE
```

## Verification

The tests check the complete text from all three binary passes, invalid input
handling, the unique residual row, and the final extraction. This is a
decoding certificate for manually derived masks, not a source-to-mask solver:
the code deliberately avoids retaining a copy of the official word lists.
Because the final residual-row observation followed consultation of the
published solution, the result is not marked independently verified.

## Final Answer

The answer is **SIEVE**.

## Assumptions and Limitations

- Bits are read left to right, with the leftmost word as the most significant
  bit.
- Standard English Scrabble tile scores are used, without board bonuses.
- `00000` is interpreted as a separator rather than a letter.
- No word-board transcription or official image is retained; only derived
  Boolean masks and extracted letters are stored.
- The first two hidden instructions were independently reconstructed before
  the official solution page was consulted. The residual row and its middle
  letters were then manually rechecked from the puzzle source after that
  consultation and compared with the published final answer.

## Official Reference

[Jane Street: Game Night!](https://www.janestreet.com/puzzles/game-night-index/)
