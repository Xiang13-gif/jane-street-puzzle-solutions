# Research Notes — Hooks 9

## Independent work completed

- Modelled a hook as an L on the boundary of a recursively shrinking square.
- Derived the area formula `2s - 1` and the capacity condition that a hook of
  side `s` can carry only digits at most `2s - 1`.
- Reconstructed the intended meaning of a GCD clue from the puzzle example:
  split at empty squares, concatenate each maximal selected run, then take the
  GCD of those run values.
- Implemented exact row/column-mask checks, digit quotas, column-prefix
  feasibility, connectivity, no-full-2-by-2 checks, and empty-region
  components using only the Python standard library.

## Source consultation and status boundary

An initial model incorrectly tied every digit to the same-sized hook. Reading
the puzzle example corrected that interpretation: hooks and digits are matched
by a permutation. After this independent modelling attempt, the official
solution page was opened. Its published answer and solved diagram supplied the
candidate orientation sequence used by this record.

For that fixed candidate partition, the program tries all 2,880
capacity-compatible digit assignments. Two survive individual line checks and
only one yields a full valid filling; its empty-component product is 15,552.
This verifies the candidate certificate, but not global uniqueness across all
`4^8` nested partitions. Because the partition itself came from a
post-modelling source consultation, the metadata remains `partial` with
`verified: false`.

## Copyright boundary

Do not add the official puzzle or solution images, a complete statement, or
official explanatory prose. The implementation stores a recursive orientation
certificate and independently computed masks/tests, not an image copy.
