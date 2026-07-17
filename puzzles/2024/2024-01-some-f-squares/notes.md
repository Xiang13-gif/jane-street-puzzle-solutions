# Research Notes — Some F Squares

## Independent work completed

- Read the official puzzle page and used its image only in a temporary local
  model; the image and reconstructible grid are not retained in this repo.
- Recovered the outlined-region connectivity solely for the temporary model,
  enumerated all rotations, reflections, and feasible scales of the F shape,
  and imposed non-overlap plus row, column, and equal-region-sum constraints.
- Proved the common region sum must be one of `23,24,25,26`; exact MIP runs
  rejected `23`, `25`, and `26`, and gave a unique placement for `24`.
- Independently computed the empty-component product, then opened the official
  solution page only to compare the final number; it agreed.

## Status boundary

The placement is `verified` by the temporary exact enumeration, a blocked-
certificate uniqueness check, independent aggregate arithmetic, and the
post-derivation final-number comparison. The repository retains only a compact
non-reconstructive certificate, not the source grid.

## Copyright boundary

Do not paste the official statement, images, or official solution here. Record original observations, assumptions, and reproducible checks only.
