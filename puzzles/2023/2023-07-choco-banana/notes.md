# Research Notes — Choco Banana

## Independent work completed

- Entered the 12-by-20 clue coordinates transiently into a local research
  model, without retaining the image or the coordinate-and-number map.
- Built a finite Boolean model: each clue uses a bounded same-colour
  reachability expansion and an exact component-size constraint.
- Modelled the two shape rules by excluding shaded concave 2-by-2 patterns and
  finite unshaded-rectangle components.
- Obtained a candidate grid with row counts
  `15, 6, 12, 9, 11, 12, 11, 7, 8, 16, 8, 8` and product
  `809321103360`.
- Used a local Z3 finite Boolean model to block that complete 240-cell grid;
  the resulting exact model was unsatisfiable, so no second model exists for
  the transcribed instance.
- Wrote a separate standard-library component checker which validates the
  candidate's component shapes and extraction. Its generic optional clue-map
  interface is tested with synthetic data, not the original map.

## Status boundary

The candidate is a complete answer certificate, so the record is `solved`.
The local Z3 uniqueness model is intentionally neither committed nor made a
repository dependency. The checked-in code is a dependency-free certificate
checker, not an exhaustive uniqueness enumerator, so this record must not be
described as `verified` until reproducible search evidence is retained in the
repository.

## Copyright boundary

Do not add the official diagram, a full statement, official solution prose,
or the complete coordinate-and-number map. The generated certificate is
independently written; the original clue input remains only in the transient
local research environment.
