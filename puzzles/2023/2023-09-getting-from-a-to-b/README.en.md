# Getting from a to b — English Solution

## Metadata

- Date: 2023-09-01
- Official puzzle: https://www.janestreet.com/puzzles/getting-from-a-to-b-index/
- Status: solved
- Verification status: not verified
- Verification method: Exact divisor-count proof, exhaustive structural search over bounded exponent-gcd cases, and direct enumeration for n = 2, 3, and 4; not independently verified because the official solution was consulted when it was opened before this derivation was recorded.
- Topics: number theory; divisor functions; integer exponents; exhaustive search
- Difficulty: hard
- Implementation language: Python

## Original Problem Summary

The puzzle disguises a number-theory question as a tower. Its textual clue points to the equation \(n^n=a^b\). For each positive row label \(n\), count the ordered signed, nonzero integer pairs \((a,b)\) satisfying that equation, then find the first row whose count is 2023. This summary intentionally leaves out the original wording and artwork.

## Key Observations

- Write \(n=\prod_p p^{e_p}\), and let \(h=\gcd_p e_p\). A positive exponent \(b\) works for a positive base exactly when \(b\mid nh\).
- A negative base gives the positive number \(n^n\) exactly when the same divisibility condition holds and \(b\) is even.
- Negative exponents cannot contribute when \(n>1\): a nonzero integer raised to a negative integer power has absolute value at most one.
- Thus the task is a divisor count. If \(nh=2^\alpha\prod_{p\text{ odd}}p^{f_p}\), the answer for row \(n\) is
  \[
  (2\alpha+1)\prod_{p\text{ odd}}(f_p+1).
  \]

## Hints

<details><summary>Hint 1 — count exponents, not bases</summary>

Factor \(n^n\). For a fixed positive \(b\), an integer \(b\)-th root exists precisely when every prime exponent is divisible by \(b\).

</details>

<details><summary>Hint 2 — account for signs separately</summary>

Every eligible \(b\) gives one positive base. It gives one negative base only if \(b\) is even.

</details>

<details><summary>Hint 3 — factor 2023</summary>

Use \(2023=7\cdot17^2\) in the displayed divisor formula. There are only finitely many possible exponent patterns.

</details>

## Solution Approach

First derive the representation count from the prime exponents of \(n\). Next factor 2023 and list every possible factorization of the count formula. For each pattern, reconstruct all possible gcds \(h\) of the exponents of \(n\). There are only boundedly many such \(h\); within a fixed structure, assigning larger exponents to smaller available primes minimizes \(n\). The code performs precisely this finite certificate search with exact integers.

## Detailed Derivation

Let
\[
n=\prod_p p^{e_p},\qquad h=\gcd\{e_p:e_p>0\}.
\]
Then
\[
n^n=\prod_p p^{ne_p}.
\]

For \(b>0\) and \(a>0\), the equality \(a^b=n^n\) holds if and only if \(b\) divides every \(ne_p\). Their gcd is \(nh\), so the positive-base pairs are in one-to-one correspondence with the divisors of \(nh\). Conversely, if \(b\mid nh\), all \(ne_p/b\) are integers and they define the required positive base.

For \(a<0\), its power is positive exactly when \(b\) is even. The absolute value obeys the same root condition, hence the negative-base pairs correspond exactly to the even divisors of \(nh\). A negative \(b\) cannot give \(n^n>1\), because \(|a^b|\leq1\) for every nonzero integer \(a\) and every negative integer \(b\).

Now factor
\[
nh=2^\alpha\prod_{p\text{ odd}}p^{f_p}.
\]
There are \((\alpha+1)\prod(f_p+1)\) divisors in total and \(\alpha\prod(f_p+1)\) even divisors. Therefore
\[
R(n)=(2\alpha+1)\prod_{p\text{ odd}}(f_p+1). \tag{1}
\]

Since \(2023=7\cdot17^2\), the factor \(2\alpha+1\) in (1) and the remaining multiplicative partitions give this complete table. Each listed entry is the multiset of positive odd-prime exponents \(f_p\); it is obtained by subtracting one from a factor in a multiplicative partition of the remaining quotient.

| \(\alpha\) | \(2\alpha+1\) | possible multisets of odd \(f_p\) |
| ---: | ---: | --- |
| 0 | 1 | \(\{2022\},\{118,16\},\{288,6\},\{16,16,6\}\) |
| 3 | 7 | \(\{288\},\{16,16\}\) |
| 8 | 17 | \(\{118\},\{16,6\}\) |
| 59 | 119 | \(\{16\}\) |
| 144 | 289 | \(\{6\}\) |
| 1011 | 2023 | \(\varnothing\) |

This table is already a finite search certificate. To reconstruct \(n\), fix a table row and a candidate \(h\). Every base exponent is at most the corresponding exponent of \(nh\), so \(h\leq\max(\alpha,f_p)\leq2022\). The program checks every such \(h\). If a prime \(q\) divides \(h\), its exponent in \(nh\) is \(e_q+v_q(h)\); the program assigns it one required \(f_q\), subtracts \(v_q(h)\), and retains it only if the resulting \(e_q\) is a positive multiple of \(h\). It applies the analogous rule at \(q=2\). All remaining \(f_p\) must themselves be multiples of \(h\).

Finally, for a fixed valid exponent structure, replacing an unforced odd base prime by a smaller unused odd prime preserves all exponent conditions and can only reduce \(n\). The rearrangement inequality likewise assigns the larger remaining exponent to the smaller available prime. Thus one minimum representative per structure is enough. The exact search finds six structural minima; the first two are

| \(h\) | factorization of candidate \(n\) | comparison |
| ---: | --- | --- |
| 2 | \(2^2 3^{16}5^{16}\) | smallest |
| 1 | \(2^3 3^{16}5^{16}\) | exactly twice the smallest |
| 8 | \(2^{56}3^{16}\) | larger |
| 2 | \(2^{58}3^{16}\) | larger |
| 1 | \(2^{59}3^{16}\) | larger |
| 2 | \(2^2 3^{288}\) | larger |

For the first row of that table, \(h=2\) and
\[
nh=2^3 3^{16}5^{16}.
\]
Equation (1) then gives
\[
R(n)=(2\cdot3+1)(16+1)(16+1)=7\cdot17\cdot17=2023.
\]
The complete structural enumeration proves that no smaller compatible \(n\) was skipped.

## Algorithm or Computational Method

`solution.py` uses no third-party packages.

1. It constructs all multiplicative partitions required by (1).
2. For every admissible \(h\leq2022\), it factors \(h\), assigns the forced prime slots, and checks divisibility plus the exact gcd condition.
3. It canonicalizes every remaining prime choice to the smallest available odd primes, so each retained record is the least member of its structure.
4. It recomputes (1) from the reconstructed factorization before accepting a record and returns the least of the six records.

All arithmetic is integer arithmetic. The program does not factor the 20-digit final answer; it carries its known prime-exponent representation instead.

## Complexity

For this fixed target, the largest exponent bound is 2022. The search considers the 11 factor-pattern rows above, tries \(h\) only up to that row's largest exponent, and has at most three odd-prime slots and therefore at most six slot permutations. Factoring each \(h\) by trial division costs \(O(\sqrt h)\); memory use is \(O(1)\) apart from the six retained candidates. This is tiny in practice.

## Implementation

From the repository root, run:

```bash
python3 puzzles/2023/2023-09-getting-from-a-to-b/solution.py
python3 -m pytest -q puzzles/2023/2023-09-getting-from-a-to-b/test_solution.py
```

The program prints the least \(n\), its factorization, \(h\), the factorization of \(nh\), the count 2023, and the number of structural minima checked.

## Verification

Three checks are recorded:

1. The divisor argument proves the signed-pair formula (1), including the even-exponent rule for negative bases.
2. The code exhausts the bounded structural cases and independently recomputes the count from every retained factorization. It finds exactly six minima, with the stated candidate first.
3. Tests directly enumerate signed bases for \(n=2,3,4\), agreeing with the formula, and regression-test the final factorization and count.

Important provenance limitation: while obtaining the public puzzle material, a browsing request also opened and thereby consulted the official solution before this derivation was recorded. The derivation and code above were then written as an exact local certificate, but that timing means this result is marked `solved`, not `verified`; no claim of blind independent confirmation is made.

## Final Answer

The first row is **26,273,633,422,851,562,500**, i.e. \(2^2\times3^{16}\times5^{16}\). Its count is exactly 2023.

## Assumptions and Limitations

- “Positive or negative integers” is interpreted as nonzero signed integers; ordered pairs \((a,b)\) are counted.
- The argument concerns \(n>1\), which includes the least candidate. Zero bases and zero exponents are not within this interpretation.
- The finite search proves minimality under that interpretation using exact arithmetic, not floating-point estimates.
- The official solution was consulted before the derivation was recorded. This provenance issue is why the complete result remains `solved` rather than `verified`.

## Official Reference

[Jane Street: Getting from a to b](https://www.janestreet.com/puzzles/getting-from-a-to-b-index/)
