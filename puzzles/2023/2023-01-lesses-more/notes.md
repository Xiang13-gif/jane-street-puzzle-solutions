# Research Notes — Lesses More

## Independent route

The process was modelled as the cyclic map
`(a,b,c,d) -> (|a-b|,|b-c|,|c-d|,|d-a|)`. Translation, positive scaling,
rotation and reflection are useful symmetries. On the long-lived descending
branch, a representative `(a,b,c,0)` evolves, after a rotation and a
translation, by the integer map

`(a,b,c) -> (a-c, a-b-c, b-2c)`.

Its projective fixed ray is approximated by Tribonacci integers. Exact forward
simulation of `(8646064,3945294,1389537,0)` gives 44 squares. Solving the
integer inverse branch equation shows that its first possible one-step-longer
continuation is `(20603361,9401540,3311233,0)`, outside the cap.

## Global certificate

The final proof does not rely on that one continuation alone. A residual orbit
with at least ten squares has only two normalized long-branch gap orders.
The increasing-gap branch cannot recur, so a possible 45-square orbit must
follow either 36 decreasing branches or one increasing branch followed by 35
decreasing ones. Exact inverse matrices for both words have denominator 4096.
For the 36-step maximum scan, the terminal first coordinate is at most 29,477
under the original cap; the 35-step companion tie-break scan has the looser
bound 35,122. Modular row reduction reduces each to a finite integer scan. No
45-square candidate has the required nine-square tail. The 35-step scan leaves
the displayed answer as the least-sum 44-square start.

## Verification boundary

The official solution was opened only after this candidate, its 44-step orbit,
and the next-branch parity calculation had been obtained. Its published final
tuple agrees. The repository stores no official image, full statement, or
official explanatory prose.
