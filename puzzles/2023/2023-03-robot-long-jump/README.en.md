# Robot Long Jump — English Solution

## Metadata

- Date: 2023-03-01
- Official puzzle: https://www.janestreet.com/puzzles/robot-long-jump-index/
- Status: verified
- Verification status: verified
- Verification method: independent symmetric-equilibrium derivation; high-precision bisection and Newton roots; renewal-series check; payoff-sign checks; post-derivation comparison with the published decimal
- Topics: game theory, Nash equilibrium, optimal stopping, probability, renewal process
- Difficulty: advanced
- Implementation language: Python

## Original Problem Summary

Two identical robots repeatedly play a one-attempt long-jump contest. During an
attempt, a robot starts at zero and repeatedly adds independent uniform
increments from [0,1]. After an increment leaves its running position below
one, it may either jump or take another running increment. Jumping adds one
last uniform increment to the current position and produces that total as its
score. Passing one before jumping gives score zero. Both attempts in a round
are secret; tied rounds are discarded and replayed. The task asks for the
equilibrium probability that the very first observed attempt scores zero. This
is a concise restatement only, not the complete official wording.

## Key Observations

Let p+ and p- be the probabilities that a strategy wins or loses a single
round against a fixed opponent strategy. Replaying ties makes its eventual
match-win probability

\[
\frac{p_+}{p_+ + p_-}.
\]

It exceeds one half exactly when p+ > p-. Thus it suffices to optimize the
single-round *signed* payoff: +1 for a win, -1 for a loss, and 0 for a tie.
That turns the repeated contest into a symmetric zero-sum stopping game.

The equilibrium policy has one threshold a: jump exactly when the running
position first reaches at least a without reaching one. The non-obvious work
is proving the threshold and identifying a, rather than assuming a threshold
from the start.

## Hints

<details><summary>Hint 1</summary>

Replace the repeated tie rule by a signed one-round payoff. A profitable
deviation is precisely one with more one-round wins than losses.

</details>

<details><summary>Hint 2</summary>

If the opponent jumps at threshold a, the density of its first takeoff
position is constant on [a,1). It is not uniform with density one.

</details>

<details><summary>Hint 3</summary>

Compare jumping now with waiting one more running increment at the boundary of
the stopping region. Their equality is a one-variable equation for a.

</details>

## Solution Approach

Assume a robot uses threshold a, and later verify that this policy is its own
best response. Put

\[
q=1-a,\qquad c=e^a,\qquad m=cq.
\]

Here m will be the chance of a positive score. First obtain the score
distribution induced by the threshold. Then calculate the signed payoff J(x)
from jumping at position x and the payoff W(x) from waiting. Boundary
indifference at a determines the unique root. Finally, derivative signs show
that waiting is strictly better below a and jumping is strictly better above
it, establishing a symmetric Nash equilibrium.

## Detailed Derivation

### 1. Takeoff and zero-score probabilities

Before the first threshold crossing, every running position is below a and the
robot continues. For a prospective position t in [a,1), the renewal density
from all possible earlier running advances is

\[
1+\int_0^a e^s\,ds=e^a=c.
\]

Equivalently, a takeoff after k+1 running advances contributes
a^k/k! to that density, and summing over k≥0 gives e^a. Therefore the
positive-score probability is the density times the interval length:

\[
m=\Pr(\text{positive score})=c(1-a)=e^a(1-a).
\]

The only other outcome is crossing one while still running, so

\[
p_0=\Pr(\text{score }0)=1-e^a(1-a).
\]

### 2. Opponent score distribution

Conditioned on takeoff location t, the final jump adds a uniform number on
[0,1]. Let F be the opponent's score CDF, including its atom p0 at zero.
Convolving the constant takeoff density c on [a,1] with that final uniform
increment gives, for 0≤z≤2,

\[
F(z)=
\begin{cases}
p_0, & 0\le z<a,\\
p_0+\dfrac{c(z-a)^2}{2}, & a\le z\le1,\\
p_0+\dfrac{cq^2}{2}+cq(z-1), & 1\le z\le1+a,\\
1-\dfrac{c(2-z)^2}{2}, & 1+a\le z\le2.
\end{cases}
\]

There are no positive atoms. A score of zero has signed payoff -m: it loses
to each of the opponent's positive scores and ties the opponent's zero atom.

### 3. Payoffs from the two actions

At a current position x, an immediate jump has signed payoff

\[
J(x)=2\int_x^{x+1}F(z)\,dz-1.
\]

For a wait, the next running increment produces a future position in [x,1)
or an overshoot. If V is the optimally chosen future value, then

\[
W(x)=\int_x^1V(y)\,dy-xm.
\]

The final term is the overshoot interval's length x, multiplied by its payoff
-m. At the threshold, the candidate policy requires V(y)=J(y) for y≥a; hence
boundary indifference is

\[
J(a)=\int_a^1J(y)\,dy-am. \tag{1}
\]

Writing q=1-a, direct integration of the displayed CDF gives

\[
J(a)=1-c\left(q+q^2-\frac{q^3}{3}\right)
\]

and

\[
\int_a^1J(y)\,dy=qJ(a)+c\left(q^3-\frac{q^4}{3}\right).
\]

Substitution into (1), followed by cancellation, gives the threshold equation

\[
a=\frac{e^a(1-a)^2(2+a)}{3}.
\tag{2}
\]

The right-hand side of (2) is strictly decreasing on (0,1), while the left
side is increasing. Its values bracket a root between zero and one, so the
root is unique:

\[
a=0.41619535485823622345\ldots
\]

### 4. Why this threshold is actually optimal

Let D(x)=J(x)-W(x). The sign of D decides the action. At a, equation (1)
gives D(a)=0.

For 0≤x≤a, differentiation of the CDF formula yields

\[
J'(x)=c(q^2+2qx)>0.
\]

In the continuation region, W'=-W-m, so

\[
W(x)=-m+(J(a)+m)e^{a-x}.
\]

Consequently D'(x)=J'(x)+W(x)+m>0; since D(a)=0, every x<a has D(x)<0,
and waiting is strictly preferred.

For a≤x≤1, the candidate jumps immediately, and

\[
J'(x)=c\left(2q-(x-a)^2-(1-x)^2\right)>0.
\]

The counterfactual wait value satisfies W'=-J-m, hence
D'(x)=J'(x)+J(x)+m>0. This positivity is exact, not numerical: the preceding
formula for J(a) gives

\[
J(a)+m=1-e^a q^2\left(1-\frac q3\right)=1-a=q>0,
\]

where the threshold equation (2) is used in the middle equality. Since J
increases on this interval, D(x)>0 for x>a. Thus jumping is strictly preferred
above the threshold. The policy is a best response to itself; by symmetry it
is a Nash equilibrium for the original repeated contest.

### 5. Requested probability

Using the unique root in the zero-score expression,

\[
\begin{aligned}
p_0
 &=1-e^a(1-a)\\
 &=0.11484588598134077975\ldots
\end{aligned}
\]

and rounding to nine digits after the decimal point gives 0.114845886.

## Algorithm or Computational Method

The Python implementation solves (2) twice: monotone Decimal bisection is the
primary solver and Newton iteration is an independent numerical check. It
evaluates the piecewise CDF and its integral directly, so it can calculate J,
W, and the jump advantage without sampling. A separate truncated renewal
series

\[
(1-a)\sum_{k=0}^{N-1}\frac{a^k}{k!}
\]

approaches the positive-score probability from below. This supplies a second
calculation of m that does not use the closed form e^a(1-a) directly.

## Complexity

With P requested decimal digits, bisection uses O(P) constant-cost Decimal
evaluations (the implementation uses 4P iterations). Newton's fixed check is
O(1) for the selected iteration count. The renewal verification is O(N) time
and O(1) auxiliary space for N terms; the payoff mesh is O(N) time and O(1)
extra space apart from its reported values.

## Implementation

From the repository root:

~~~bash
python3 puzzles/2023/2023-03-robot-long-jump/solution.py
python3 -m pytest puzzles/2023/2023-03-robot-long-jump/test_solution.py
~~~

The program prints the threshold, the positive and zero-score probabilities,
the boundary residual, and:

~~~text
answer = 0.114845886
~~~

## Verification

Verification uses five reproducible checks:

1. Decimal bisection and Newton iteration agree to more than 55 decimal
   places and satisfy (2).
2. A 24-term renewal sum agrees with the closed positive-score probability to
   within 1e-30.
3. The CDF tests preserve the zero atom, monotonicity, and both support
   endpoints.
4. A fixed 200-point mesh has negative jump advantage below the threshold and
   positive advantage above it, while the boundary advantage is zero to the
   configured precision.
5. Only after this derivation and these checks, the rounded result and threshold
   were compared with Jane Street's published result; they agree.

## Final Answer

\[
\boxed{0.114845886}
\]

The equilibrium probability that the first observed attempt scores zero is
0.114845886 when rounded to nine digits after the decimal point.

## Assumptions and Limitations

- The continuous uniform draws make exact positive-score ties probability zero;
  the only tie atom that matters is score zero.
- The analysis uses stationary strategies determined by current position. The
  best-response inequalities prove the displayed threshold policy is stable
  within the full stopping decision at every reachable position.
- Decimal arithmetic supplies numerical roots, not a symbolic closed form; the
  bracketed monotone equation and cross-checks document the required
  precision.
- The official puzzle text and solution have not been reproduced. The final
  published decimal was consulted only after the independent derivation.

## Official Reference

[Jane Street: Robot Long Jump](https://www.janestreet.com/puzzles/robot-long-jump-index/)
