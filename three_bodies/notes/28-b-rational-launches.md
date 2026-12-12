# 28. Many rational launches make long trips

**Proposed result.** On one fixed launch curve of
[note 24](24-b-steering.md), for every sufficiently large integer Q
there are at least c Q^(6/5) distinct rational launch parameters
of denominator at most Q giving the following motion. After the
setup trip there is a return from radius at least c Q^(4/5). It
takes at least c Q^(6/5) time. Then the far body escapes with
positive speed. No two bodies ever come within 1/1000.

All these launches have the same rational masses, positions,
negative energy and angular momentum. The initial velocity
denominators are at most C Q². Constants are existential.

I read the relevant parts of notes 24, [25](25-b-unbounded-returns.md)
and [27](27-b-return-codes.md), the code in
[b_launch_denominators](../b_launch_denominators.py) and its
[tests](../../tests/test_b_launch_denominators.py). No outside
source is used. The dynamics and the interval bounds from note 27
are hand joins. The code requires interval data as input. It does
not certify that any particular physical orbit follows an itinerary.

## 1. The family of intervals

Use the setup graph of note 27 and one further symbol n. Put D = 4^n.
Take the permanent escape option immediately after the return for
this symbol. Sections 2 and 3 of that note give disjoint open intervals
in the original launch parameter t with the following bounds.

    count N ≥ c₁ D^(3/2)
    length of each interval ≥ 2w,     w = c₂ D^(-5/2)
    span of the centres ≤ L,          L = C₁/D

Indeed the setup change of coordinate has derivative bounded above
and away from zero. The maximum binding a is between 3β/(5D) and
4β/(5D), with |dt/da| bounded. This gives the span. The other
bounds come from the integer count and the length of the exit
interval on each distinct branch.

All these trajectories have a maximum M between DR₀ and 2DR₀.
The bound p' ≥ −2K/R² integrated from the turn gives p² ≤ 4K/R
on both exterior legs. Crossing from M/2 to M alone takes at least
c D^(3/2) time. The subsequent escape and distance floor follow
from the close passage and exterior estimates in notes 23 and 24.

## 2. The simplest fraction inside an interval

For rational 0 ≤ x < y, `simplest_inside(x, y)` returns a fraction
of least denominator strictly between them. Maintain

    a/b ≤ x < y ≤ c/d,     cb−ad = 1,

starting with 0/1 and 1/0, where 1/0 represents positive infinity.
If the mediant (a+c)/(b+d) is at or below x, add the upper vector
(c,d) to the lower vector (a,b) as many times as possible without
passing x. For x = p/q this count is floor((pb−qa)/(qc−pd)).
The opposite update when the mediant is at or above y follows by
reversing the inequality. These updates preserve the determinant
and the bracket.

For any fraction u/v strictly between the neighbours, ub−av
and cv−ud are positive integers. Hence

    v = d(ub−av) + b(cv−ud) ≥ d+b.

The mediant realizes that lower bound when it lies in (x,y).
To see termination, fix any rational inside (x,y). Its denominator
bounds b+d throughout. After at most one update with d = 0 the
upper denominator must become positive unless the search ends,
since repetitions of the lower update were exhausted. Then b+d
strictly increases at each update.

## 3. Counting intervals hit by small denominators

For any centre x, consider the fractional parts of 0,x,…,Qx
in Q half-open bins of length 1/Q. Two lie in the same bin.
Subtract to obtain integers p,q with

    1 ≤ q ≤ Q,        |x−p/q| ≤ 1/(qQ).

If the interval contains no fraction of denominator at most Q,
this distance is at least w. Thus q ≤ k = floor(1/(wQ)).
If k = 0 every interval is hit.

For each q ≤ k at most Lq+3 numerators have fractions within
1/(qQ) of the span of centres. For each numerator at most
1+1/(qQw) centres are that close, since centres are separated
by at least 2w. The number missed is at most

    Σ_(q=1)^k (Lq+3)(1+1/(qQw))
      = Lk(k+1)/2 + 3k + (Lk + 3H_k)/(Qw),

where H_k = Σ_(q=1)^k 1/q. Grouping denominators in dyadic
blocks gives H_k ≤ bit_length(k). The function `guaranteed_hits`
uses this upper bound, rounding down the missed count since it
is integral. The bound decreases weakly with Q, so
`denominator_for_majority` can use doubling and binary search.

## 4. The denominator scale

Take Q = ceil(A D^(5/4)) for a large fixed A. Then
k ≤ D^(5/4)/(c₂ A). Both Lk² and Lk/(Qw) are at most
C₁ D^(3/2)/(c₂ A)². The remaining terms are
O(D^(5/4) log D), which is o(D^(3/2)). Take A sufficiently
large and then D large. At least half of the N intervals are hit.

For each sufficiently large integer Q take the largest power
of four D with A D^(5/4) ≤ Q. Thus D is comparable to Q^(4/5).
A hit in each of at least c Q^(6/5) disjoint intervals gives
that many distinct fractions. Section 1 gives the size, time
and escape statements. For the velocities write t = p/q on the
fixed compact band, so |p| ≤ Cq. Both variable velocity components
in note 24 section 1 have common denominator q² + ρp² up to fixed
rational factors. Clearing the fixed denominators and taking
the linear change to Cartesian velocities costs only a constant.

The count has the right order for this band of maxima on this
graph. All relevant parameters lie in a span of length C/D.
Two distinct fractions of denominator at most Q differ by at
least 1/Q², giving at most 1 + C Q²/D possibilities. In particular
these large finite excursions do not require finding a fraction
in an infinite intersection. Their eventual escape is guaranteed
by the choice of intervals. [Note 29](29-b-threshold.md) studies
the individual launches nearest the transition to escape.
