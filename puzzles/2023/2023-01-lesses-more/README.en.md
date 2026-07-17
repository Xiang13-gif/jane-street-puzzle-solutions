# Lesses More — English Solution

## Metadata

- Date: 2023-01-01
- Official puzzle: https://www.janestreet.com/puzzles/lesses-more-index/
- Status: verified
- Verification status: verified
- Verification method: exact integer orbit replay; an ordered-branch and parity certificate; post-derivation comparison with the official final answer
- Topics: Ducci sequence, absolute differences, linear dynamics, Tribonacci sequence
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

Place four non-negative integers around a square. Repeatedly replace each
corner by the absolute difference of the two old corner values on the
corresponding side, thereby moving to the inscribed square. Count both the
initial square and the final all-zero square. Under a coordinate cap of
10,000,000, the task is to make this count as large as possible and then use
the least possible starting sum. This is an original summary rather than a
copy of the full puzzle text.

## Key Observations

Write one step as

\[
D(a,b,c,d)=(|a-b|,|b-c|,|c-d|,|d-a|).
\]

Adding the same constant to all four starting values does not affect the next
square. Positive integer scaling preserves the sequence shape and its length.
Rotations and reflections preserve both the rules and the starting sum.
Therefore an optimizer can be represented with one zero coordinate.

There is also a useful parity fact. Modulo 2, an absolute difference equals an
ordinary difference. If \(S\) is cyclic shift, the difference operator is
\(I+S\) over \(\mathbb F_2\), and

\[
(I+S)^4=I+S^4=0.
\]

Hence every coordinate of \(D^4(v)\) is even; by repetition, every coordinate
of \(D^{4r}(v)\) is divisible by \(2^r\). This gives a quick, independent
sanity bound on very long runs.

## Hints

<details><summary>Hint 1</summary>

The process is unchanged after translating all four starting values by the
same amount. Put a minimum corner at zero.

</details>

<details><summary>Hint 2</summary>

For a long-lived ordered representative \((a,b,c,0)\), rotate the next square
so its largest entry is first, then translate its minimum to zero.

</details>

<details><summary>Hint 3</summary>

The resulting linear branch has a projective fixed direction. Integer points
near that direction are governed by a three-term recurrence.

</details>

## Solution Approach

The long-lived branch has an exact linear description. Assume the edge gaps
are in the descending order relevant to the candidate and write the current
representative as \((a,b,c,0)\). One difference step gives

\[
(a-b,\ b-c,\ c,\ a).
\]

Rotate it to start with \(a\), then subtract its last entry \(c\). The
equivalent representative is

\[
L(a,b,c)=(a-c,\ a-b-c,\ b-2c).
\]

After projective normalization, this map has a unique fixed direction in the
relevant ordered region. Its close integer approximants are Tribonacci-based.
The first one within the coordinate cap that lasts 44 squares is then replayed
exactly. A parity calculation for the next inverse branch gives a 45-square
continuation only above the cap.

## Detailed Derivation

Let \(x=b/a\) and \(y=c/a\). Dividing \(L(a,b,c)\) by its first component
turns the branch into

\[
F(x,y)=\left(\frac{1-x-y}{1-y},\frac{x-2y}{1-y}\right).
\]

At a fixed direction, \(F(x,y)=(x,y)\). The first equality gives

\[
y=\frac{1-2x}{1-x}.
\]

Substitution into the second equality yields

\[
x^3-4x^2+6x-2=0.
\]

Its root in the required ordered region is approximately

\[
x\approx0.456311,\qquad y\approx0.160713.
\]

This is not itself an integral starting square, but it identifies the narrow
survival direction. Define the Tribonacci sequence by

\[
T_0=T_1=0,\quad T_2=1,\quad T_n=T_{n-1}+T_{n-2}+T_{n-3}.
\]

The needed terms are

\[
T_{26}=1{,}389{,}537,\quad T_{28}=4{,}700{,}770,
\quad T_{29}=8{,}646{,}064.
\]

The integer representative nearest the usable fixed direction is

\[
(a,b,c,0)=
(T_{29},T_{29}-T_{28},T_{26},0)
= (8{,}646{,}064,3{,}945{,}294,1{,}389{,}537,0).
\]

For example, its normalized branch successor is

\[
L(a,b,c)=(7{,}256{,}527,3{,}311{,}233,1{,}166{,}220),
\]

which is the corresponding 43-square representative. Exact replay of the
un-normalized four-corner map reaches zero after 43 steps, so the count that
includes both endpoints is \(44\).

The inverse of \(L\) is also a useful boundary check. To solve
\(L(A,B,C)=m(a,b,c)\), one obtains

\[
C=\frac{m(a-b-c)}2,\quad A=ma+C,\quad B=mc+2C.
\]

For the 44-square triple, \(m=1\) fails the parity condition. The least
integral multiplier is \(m=2\), producing

\[
(A,B,C,0)=(20{,}603{,}361,9{,}401{,}540,3{,}311{,}233,0).
\]

Direct replay gives 45 squares for that tuple, but its first coordinate is
larger than 10,000,000. The ordered-branch case split therefore supplies the
sharp boundary around the candidate; translations would only increase the
sum. The other dihedral copies have the same sum.

### Global branch certificate

The preceding inverse calculation by itself is only a local observation, so
the implementation also checks the global alternatives. For a descending
state, put

\[
p=a-b,\qquad q=b-c,\qquad r=c.
\]

Whenever at least ten squares remain, the finite order case split leaves only
two possible long branches: \(p>q>r\), which is \(L\), and \(p<q<r\), which
is

\[
K(a,b,c)=(b,\ b+c-a,\ 2b-a-c).
\]

The other four orders are short tails. After either \(L\) or \(K\), the two
tests deciding whether the *next* branch is \(K\) have positive sum. Thus an
increasing-gap branch cannot recur in a long path. A hypothetical 45-square
orbit consequently has one of just two 36-step words:

\[
L^{36}\quad\hbox{or}\quad K L^{35},
\]

followed by a tail with at least nine squares.

For each word, the exact inverse matrix has denominator \(4096\). For a
36-step word, if its terminal is \((A,B,C)\) with \(A>B>C>0\), the first
source coordinate is at least

\[
\frac{1{,}389{,}537}{4096}A.
\]

So a source under the cap forces \(A\le29{,}477\). The program row-reduces
the inverse matrices modulo \(4096\), enumerates every integral terminal in
that finite range, replays every branch inequality, and tests the nine-square
tail exactly. `no_45_square_start_under_cap()` finds none. For the companion
35-step tie-break scan, the corresponding safe coefficient is
\(1{,}166{,}220\), giving \(A\le35{,}122\). That scan finds precisely the
cap-respecting maximal classes; `minimum_sum_maximal_start()` compares their
exact sums and returns the displayed tuple. This supplies the global maximum
and the requested minimum-sum tie-break, rather than inferring either from a
single ray.

## Algorithm or Computational Method

`solution.py` deliberately uses exact Python integers. It provides:

1. `step`, the four absolute differences;
2. `square_count`, which replays until the all-zero square;
3. `tribonacci` and `answer_from_tribonacci`, which construct the candidate;
4. `normalized_branch_step` and `branch_predecessor`, which check the linear
   branch and its parity obstruction; and
5. `no_45_square_start_under_cap`, an exact modular enumeration of both
   global long-branch words; and
6. `minimum_sum_maximal_start`, the corresponding exact tie-break scan.

This is a reproducible certificate, not a brute-force traversal of
\(10{,}000{,}001^4\) starts.

## Complexity

For a starting tuple whose orbit has \(s\) squares, direct replay costs
\(O(s)\) time and \(O(1)\) auxiliary space. The Tribonacci construction and
branch predecessor use \(O(1)\) extra space for the fixed indices used here.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2023/2023-01-lesses-more/solution.py
pytest puzzles/2023/2023-01-lesses-more/test_solution.py
```

The program prints the semicolon-separated tuple, its count of 44 squares,
its sum, and the first 45-square branch continuation outside the cap.

## Verification

The result was checked in complementary ways:

1. exact integer replay verifies that the candidate has 44 squares and stays
   within the stated starting bound;
2. the Tribonacci construction exactly reproduces the candidate rather than
   relying on rounded floating-point ratios;
3. the branch inverse proves that its nearest one-step longer continuation
   requires an even multiplier and begins at 20,603,361;
4. the finite two-branch certificate proves no 45-square start fits the cap
   and independently minimizes the sum among the 44-square starts;
5. the parity lemma gives an independent structural check on the eventual
   collapse; and
6. only after completing the above derivation, the final tuple was compared
   with Jane Street's published final answer and agreed.

The tests cover a small hand-checkable orbit, invalid inputs, the Tribonacci
identity, the parity obstruction, the 44-square answer, and the 45-square
out-of-range continuation.

## Final Answer

One minimum-sum valid orientation is

\[
\boxed{8{,}646{,}064;3{,}945{,}294;1{,}389{,}537;0}.
\]

It has \(44\) squares and starting sum \(13{,}980{,}895\). Rotations or
reflections give equivalent minimum-sum orientations.

## Assumptions and Limitations

- The linear recurrence is used only in its explicitly checked ordered branch;
  the direct absolute-difference replay, not the normalized model alone,
  certifies the displayed orbit length.
- The global proof is a finite order-branch reduction and modular lattice
  enumeration, not a brute-force traversal of the full four-dimensional
  cube. Its scope and the two branch words are explicit in the implementation.
- The official final answer was used solely as a post-derivation cross-check.

## Official Reference

[Jane Street: Lesses More](https://www.janestreet.com/puzzles/lesses-more-index/)
