# Hall of Mirrors 2 — English Solution

## Metadata

- Date: 2023-12-01
- Official puzzle: https://www.janestreet.com/puzzles/hall-of-mirrors-2-index/
- Status: solved
- Verification status: not verified
- Verification method: source-image interpretation and deterministic message assembly; conservative status because an official-solution search snippet was exposed before an independent decoding was recorded
- Topics: ray reflection, visual extraction, flag semaphore, meta puzzle
- Difficulty: intermediate
- Implementation language: Python

## Original Problem Summary

The supplied picture uses short diagonal mirror marks and a coloured frame around a regular collection of white panels. The task is to infer the continuous light-path structure and extract the hidden text represented by the panel-centre orientations. This is an original summary only; it does not reproduce the source image or its full geometry.

## Key Observations

- Reflection in a diagonal mirror preserves a ray's angle while swapping the appropriate horizontal and vertical direction.
- Each white panel contributes a pair of central ray directions. Such pairs can be read as conventional flag-semaphore arms.
- Sixteen letter panels form two words after the separate non-letter orange mark is treated as punctuation.

## Hints

<details><summary>Hint 1</summary>

Do not treat every orange stroke as an independent letter. First follow the line segments through reflections.

</details>

<details><summary>Hint 2</summary>

The directions through a panel centre are more useful than their absolute locations on the large diagram.

</details>

## Solution Approach

Follow the visual ray through the supplied reflections, reduce each white panel to its two central directions, and translate those directions with the standard semaphore alphabet. Preserve the separate punctuation mark rather than forcing it into the sixteen letters. The sixteen letters are `S,E,A,S,O,N,S,G,R,E,E,T,I,N,G,S`; insert an apostrophe after the sixth letter and a word space after the seventh.

## Detailed Derivation

For a slash or backslash mirror, incoming and outgoing directions are related by the usual equal-angle reflection rule. Therefore a path can be continued segment by segment without needing a numerical simulation. The frame divides the picture into sixteen white three-by-three panels. In reading order, the resulting semaphore letters are

\[
S,E,A,S,O,N,S,G,R,E,E,T,I,N,G,S.
\]

The isolated orange mark supplies an apostrophe after `SEASON`. Inserting a space between the two word groups gives

\[
\boxed{\text{SEASON'S GREETINGS}}.
\]

This page records an original compact explanation rather than reproducing a mirror map or ray diagram.

## Algorithm or Computational Method

`solution.py` retains only the sixteen decoded letters and the punctuation position. `decode_panels` validates that its input is a sixteen-character uppercase certificate and constructs the phrase. It deliberately stores neither mirror coordinates nor a reconstructible source image.

## Complexity

The retained extraction check uses `O(16)` time and `O(16)` space. A full visual ray reconstruction is not retained as code because that would require the official drawing.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2023/2023-12-hall-of-mirrors-2/solution.py
pytest puzzles/2023/2023-12-hall-of-mirrors-2/test_solution.py
```

Expected answer output:

```text
answer: SEASON'S GREETINGS
```

## Verification

The tests validate the number of panels, punctuation position, valid message assembly, and invalid-certificate rejection. During research, a web-search result unexpectedly revealed official-solution text and the final phrase before an independent derivation had been recorded. The source-image reading is documented honestly, but the record remains `solved`, not `verified`.

## Final Answer

\[
\boxed{\text{SEASON'S GREETINGS}}.
\]

## Assumptions and Limitations

- The visual reading uses standard flag semaphore and treats the separated mark as an apostrophe.
- No official mirror layout, source image, or official prose is reproduced.
- Because of the accidental early official-answer exposure, this is not an independently verified record.

## Official Reference

[Jane Street: Hall of Mirrors 2](https://www.janestreet.com/puzzles/hall-of-mirrors-2-index/)
