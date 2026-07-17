# Research Notes — Robot Long Jump

## Status

The puzzle was first reduced independently to a symmetric signed-payoff
optimal-stopping game. The candidate threshold was derived from boundary
indifference, then checked against both action regions before the published
solution page was opened. The resulting threshold is the unique root in
(0, 1) of

\[
a=\frac{e^a(1-a)^2(2+a)}{3}.
\]

The program uses Decimal bisection, a Newton cross-check, direct payoff signs,
and an independent renewal-series calculation of the nonzero-score chance.
The published threshold and rounded final decimal agree with the independently
derived values.

## Interpretation choices

- Ties are represented by zero signed payoff in the one-round comparison;
  replaying them preserves the ordering of match-win probabilities.
- A position exactly equal to one has probability zero under continuous draws;
  it is treated with the overshoot/zero-score outcome and does not affect any
  integral.
- A threshold policy means jump on the first running position in [a,1).

## Copyright boundary

No official artwork, complete statement, or official solution text is stored.
This folder contains an original concise summary, derivation, code, and tests.
