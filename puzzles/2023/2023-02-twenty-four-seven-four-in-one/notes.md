# Research Notes — Twenty Four Seven (Four-in-One)

## Independent modelling record

1. Read the official puzzle page and transcribed only the supplied numerical
   clues and their positions; no official image is retained in this repository.
2. Modelled an empty square as `0`. Each outer line consists of overlapping
   7-cell line segments, so a sum clue (S) fixes its overlap total to
   (40-S).
3. Enumerated every 7-cell line with four positive values in `1..7` totaling
   20. There are 5,215 patterns.
4. Applied all 48 horizontal/vertical local-line domains, four digit-count
   profiles, shared-cell agreement, the 2-by-2 condition, and connectivity.
5. The deterministic search independently produced one valid board and empty
   component areas `(1, 1, 1, 1, 1, 2, 3, 3, 4, 4, 4, 5, 5, 6, 6, 8, 9)`.
   Its product is `74649600`.
6. Only after this result was obtained was it compared with the published final
   result; the values agree.

## Interpretation choices

- A blue clue no greater than 7 cannot be a full outer-line sum because the
  sum is at least (40-7-7=26); it is therefore a first-visible-value clue.
- A blue clue greater than 7 cannot be a first visible value and is therefore
  a full-line sum clue.
- The validator checks connectivity inside each 7-by-7 outline and in the
  complete outer board. The final board satisfies both.

## Copyright boundary

This file records independent modelling and verification only. Do not paste
the official statement, diagram, image, or official solution here.
