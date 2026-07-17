# Research Notes — Getting from a to b

## Status

Complete exact derivation and computation certificate; conservatively marked `solved`, not `verified`.

## Research log

1. The public puzzle page was read and its equation clue was identified as the mathematical object to model.
2. While attempting to retrieve the public image in the same browsing action, the official solution endpoint was also opened before a derivation had been recorded.
3. A fresh local derivation then reduced the count to divisors of \(nh\), with \(h\) the gcd of the exponents in the factorization of \(n\).
4. The target factorization \(2023=7\cdot17^2\) gives eleven possible exponent shapes. An exact reconstruction over all bounded values of \(h\) yields six structural minima; the least is checked by the formula.

## Reproducible evidence

- `solution.py` uses exact integer factorization only for small bounded structure variables and never depends on the network.
- `test_solution.py` compares the formula with direct signed-base enumeration for three small rows and regression-checks the final certificate.
- The final factorization has \(h=2\), so \(nh=2^3 3^{16}5^{16}\) and the representation count is \(7\cdot17^2\).

## Provenance limitation

The official answer was visible before the local derivation was written. The code and proof are intentionally self-contained, but this timing prevents an independent-verification claim. Do not upgrade the status without a fresh blind derivation or a separately documented independent check.

## Copyright boundary

No official image, full puzzle statement, or official solution prose is stored here. These notes retain only an original mathematical model, a search certificate, and provenance information.
