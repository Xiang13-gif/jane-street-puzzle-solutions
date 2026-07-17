# Research Notes — A Weird Tour

## Independent research record

- Read the official puzzle page on 2026-07-17 for the title, date, route structure, and clue prompts. The official “Show Solution” page was not opened or consulted.
- Independently noticed that the title contains each standard vowel once and that the ten travel descriptions collectively realize all ten unordered pairs of `A, E, I, O, U`.
- Modelled a region by the order in which those five vowels occur. The count \(5!=120\) and the route transpositions then followed directly.
- Resolved the natural clue answers under their forced vowel signatures. The indexed letters yielded `GROUP ELEMENT`, which identifies the missing fifth name as `PERMUTATION`.

## Reproducible evidence

`solution.py` enumerates all 120 states, checks the complete swap schedule, verifies every answer signature, and reproduces the meta extraction. `test_solution.py` also covers malformed regional orders, repeated-vowel swaps, invalid indices, and a truncated itinerary.

## Copyright boundary

This directory contains independently written reasoning and a compact mathematical certificate. It does not contain the complete official statement, official solution text, or official images.
