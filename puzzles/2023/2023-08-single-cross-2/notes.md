# Research Notes — Single-Cross 2

## Independent work completed

- Reduced a fixed direction to three one-dimensional fractional-coordinate
  events: exactly one crossing in one coordinate and no crossing in the
  other two.
- Derived the exact cubic probability for every `0 <= D <= 1` from spherical
  absolute-coordinate moments.
- Differentiated that cubic and obtained the smaller stationary point
  `D = (16 - sqrt(256 - 54*pi)) / 9`.
- Derived a first-octant change-of-variables bound: for all `D >= 1`,
  `P(D) <= 3/(2*pi*D) <= 3/(2*pi)`, which is strictly below the short-range
  optimum.
- Independently implemented a first-octant Gauss--Legendre directional
  quadrature and scanned the compact remaining range `1 <= D < sqrt(6)` as a
  numerical corroboration. Its largest sampled value occurs at `D = 1`.
- Only after these steps, compared the rounded pair with the published final
  result; it agreed. The official derivation is not reproduced here.

## Status boundary

The exact short-range optimization together with the analytic all-long-length
bound gives a global proof. The independent quadrature scan is supplementary,
and the record is `verified`.

## Copyright boundary

Do not paste the official statement, images, or official solution here. Record
original observations, assumptions, and reproducible checks only.
