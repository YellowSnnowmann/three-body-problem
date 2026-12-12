# 31. Counting rational starts through many returns

[Note 29](29-b-threshold.md) leaves one possible exceptional
fraction on each fixed branch. After many trips the number of
branches matters. Even a single trip has infinitely many ways
to return. Here we bound the whole tree for a specified region
of the section. We include phases that the construction of
[note 27](27-b-return-codes.md) discards.

**Proposed result.** Fix a suitable rational system of
[note 24](24-b-steering.md) and use its full launch interval
β ≤ b ≤ 2β. At every outward section R = S require

    |b| ≤ 2β,      |z| ≤ 13/2.                                      (1)

One step is a complete exterior trip and the following close
passage back to the outward section. Count all launches that
continue to satisfy (1), with the same Jacobi pair. There are
constants C and s < 1 such that among the distinct reduced
fractions t of denominator at most Q,

* at most C Q^(2s) make C(1+log Q) such steps,
* the same bound includes those escaping at zero speed before
  then with every earlier step satisfying (1).

The initial interval has order Q² fractions. Thus this exceptional
proportion tends to zero by a power of Q. Even over real parameters
the set staying in (1) indefinitely has upper box dimension below
one. This is compatible with dimension arbitrarily close to one
across different systems as in note 24.

Leaving (1) can mean entering a **more tightly bound** regime.
A change of eccentricity can also cause exit. This count alone
gives no answer about staying together after either event.
[Note 32](32-b-escape-law.md) estimates the actual escape share
with a different order of limits.

I read the relevant parts of notes [23](23-b-long-flight.md),
24, [25](25-b-unbounded-returns.md), [26](26-b-uniform-twist.md),
27 and 29. No outside source is used. This argument is by hand,
including the force formulas, limits, full coverage by graphs
and dimension bound. [b_work_zeros](../b_work_zeros.py) checks
limiting integral signs. [b_survivor_cover](../b_survivor_cover.py)
evaluates the finite counting bound given constants. No numerical
mass threshold or physical branch constants are certified here.

## 1. A necessary condition on every phase

Write M for the work function in note 24. We use the fact that
all its zeros on the phase circle are simple. The interval
calculation is described below. Thus there are finitely many
disjoint fixed closed phase windows centred at its zeros, with
|M'| ≥ γ > 0 on them. Their endpoint values have opposite signs.
Off the window interiors |M| has a fixed positive lower bound.
All these choices precede β. Phase windows are taken modulo 2π.

At an outgoing point satisfying (1), follow any returning trip
to the next incoming section. If a is its binding at the maximum
and b₁ the incoming binding, note 25 section 1 gives

    |a−b| + |b₁−a| ≤ C/S³.

Through the next close passage note 24 gives
b₂ = b₁ − M(ψ) + o(1), with ψ the incoming longitude shifted
by T_S. Take S large, λ small and ε small after β so that the
combined error is below β. If |b₂| ≤ 2β then |M(ψ)| ≤ 5β.
Choose β small enough that this forces ψ into the interior of
one of the windows, well away from its endpoints. Also require
all endpoint magnitudes to exceed 20β. No phase is prescribed
by the steering rule in this argument.

## 2. Extending the graphs

Use graphs z,φ over the **larger** band −3β ≤ b ≤ 3β with
|z| ≤ 27/4 and slopes bounded by a fixed constant D. Take
D ≥ 100 and D > 20/γ. The launch curve on [β,2β] has slopes
tending to zero and z tending to zero. Extend these two functions
linearly by their endpoint tangents to the rest of the band.
Use the section chart at the same E,L to make this extended
graph. The extension only helps with interval endpoints. We
count t on the actual launch interval. In the normalized variable
x = (b+3β)/(6β), the function t(x) on that interval is Lipschitz
with constant at most one by reducing ε, since dt/db = O(√ε)
for fixed S,λ,β. Extend it constantly outside if needed for
measuring lengths.

We spell out the uniform estimates used on these graphs. All
applications of note 26 can take the binding collar there with
β replaced by a fixed larger positive constant, for instance
one, and even the smaller graphs still use the same S,λ,ε.
For a bounded slope D, choose the error in its (1) smaller
than 1/(10(1+2D)). On the returning component a is strictly
increasing with 1/2 ≤ da/db ≤ 2. The return component argument
in note 26 section 4 and the nonreturn argument in note 29
section 1 work verbatim with this slope bound and the endpoints
±3β, since the absolute binding error is smaller than β/10.
Thus the return interval starts at the unique zero-speed
threshold b*. There

    (b−b*)/2 ≤ a ≤ 2(b−b*)        on the returning side.

For the backward half use the larger fixed chart of note 26
for the inverse at fixed a,Z,φ. The targets have |Z| ≤ 7 by
the absolute flight bounds. The constants in the bound on its
fixed-a,Z phase derivative can be taken independent of β,S,λ,ε
in the stated order. Indeed the factors after dividing the
crossing densities by their common mass factor are bounded
above and below on the fixed compact inner chart. The section
Jacobian divided by nf is 1 + O(S⁻²) + o(1) by note 23 section 5.
The two normal factors divided by ε are bounded above and away
from zero by the maximum calculation of note 26 section 4 and
the formula for |p p_b| at S. The slow block determinant stays
near one. All other small errors can be required below fixed
tolerances after choosing β. In particular the constants below
multiplying the winding count and inverse derivatives can be
fixed **before** shrinking β.

## 3. The full set of returning branches

Separate the actual maximum bindings a into shells

    u/2 ≤ a ≤ u,       u = 3β · 2^(−n),         n ≥ 0.

They cover every return from (1), since a ≤ 2β + β/10.
Let ψ(b) be the shifted incoming phase with a continuous lift
on the return interval. By matching the two half maps as in
note 27 section 2 we have

    c ε^(−3/2) a^(−5/2) ≤ |dψ/db| ≤ C ε^(−3/2) a^(−5/2).           (2)

In detail differentiate the phase equality at the maximum along
the graph. On the incoming side first differentiate at fixed
incoming phase in the target a,Z. The target derivatives are
bounded and the inverse slow block is bounded. The two leading
terms in (2) of note 26 have opposite signs, with the same
factor P'(m) da/db, bounded away from zero since m is near one.
The scale ν d^(3/2) there is comparable to ε^(3/2) a^(5/2).
Divide their difference by the incoming fixed-a,Z derivative.
The lift is consequently strictly monotone even for arbitrarily
small a. Shell n meets at most

    C (εu)^(−3/2)

translates of all phase windows combined. Indeed the b length
is at most 2u and the bound comes from integrating (2) and
allowing two partial turns at the ends.

For each window translate meeting a point satisfying (1) both
before and after the step, **continue to the full window** on
the parent graph. This does not require it to fit in the original
shell. To justify the continuation start from that point and
allow a to range between a_start/2 and 2a_start within the
parent. To hit either of these limits would require b to move
at least a_start/4. To hit the upper end of the padded parent
would require a move of at least β. The lower boundary of
return is at a = 0. But (2) bounds the movement across one
window by C ε^(3/2) u^(5/2), less than all the positive
distances just stated for small ε. Smoothness at finite
transverse crossings gives continuation until the window ends.
Counting a translate in two shells only increases the bound.

On the full window, note 26 gives b₁ = a + O(S⁻³),
db₁/dψ = O(S⁻²) + o(1) and dz₁/dψ = O(ε) as in note 27.
Here the target variation is O(ε^(3/2) u^(5/2)) by (2).
By note 24 section 2,

    |db₂/dψ| ≥ γ/2,        |dφ₂/dψ| ≤ 2,        |dz₂/dψ| = O(ε).

These are uniform absolute bounds on a compact passage.
The endpoint work inequalities and |b₁| ≤ 4β imply strict
overshoot at both ends of the padded b₂ band. Restrict to that
whole band. The new slopes are below D. Since |z₂| ≤ 13/2
at one retained point and the z₂ variation is O(ε), the
whole child has |z₂| ≤ 27/4. Hence the same estimates apply
again. This constructs covering graphs even for a return at
a shell boundary or at equality in (1).

## 4. From countably many shells to a finite count

In normalized coordinates every such child in shell n has
inverse Lipschitz constant at most C ε^(3/2) u^(5/2) by (2).
All children starting in shells n ≥ N, including any extensions
just made, are within C β 2^(−N) in b of b*. Indeed their
a values are at most 6β 2^(−N) and da/db ≥ 1/2. Include b*
itself in this cluster to count possible zero-speed escapes.
In the normalized coordinate we may therefore use

    N_n = A · 2^ceil(3n/2)            as a child count,
    r_n = r · 2^(−floor(5n/2))        as an inverse Lipschitz bound,
    B · 2^(−N)                        as a single tail interval length.

Here A,B can be positive integers and r a positive rational.
We can take A ≤ C (εβ)^(−3/2) and r ≤ C ε^(3/2) β^(5/2),
allowing factors of two for rounding. Thus 8Ar < 1 by choosing
β small enough. The argument choosing the constants in section 2
is needed here. Small ε alone would cancel out of Ar.

Let p bound the Lipschitz constant from the current unit band
back to launch t, initially one. Put X = p Q². For X ≤ 1 a
closed image interval of length at most p contains at most two
fractions of denominator at most Q, by cross multiplication.
Otherwise choose the least N ≥ 0 with X r_N ≤ 1. Count the
entire tail together and recurse on n < N. This gives the
following upper count, computed by b_survivor_cover.

    F(X) = 2                                                    for X ≤ 1,
    F(X) = 1 + floor(B X 2^(−N)) + Σ_(n<N) N_n F(X r_n)         otherwise.

The tail cost follows from the same spacing bound. The tree
has depth at most 1 + ceil(log(Q²)/log(1/r)), counting the
final tail as one step. Thus the bound already holds for that
many steps, or for an earlier zero-speed escape with the preceding
steps in the band. This uses only the multiplicities and length
bounds, without any separation or statistical assumptions on
child positions.

Since Σ N_n r_n ≤ 8Ar < 1, choose 3/5 < s < 1 with
θ = Σ N_n r_n^s < 1. This follows by continuity, using
geometric convergence locally above 3/5. For X > 1 the tail
cost is at most C X^(3/5) since X r ≤ 2^(5N/2).
Every recursively called argument exceeds one by minimality
of N. Induct on the remaining depth with a constant C' ≥ 2
and C'(1−θ) ≥ C. We obtain F(X) ≤ C' X^s for X ≥ 1.
At the root this is the asserted power saving.

The same tree covers the real set by intervals of length Q⁻².
A tail of length at most Bp 2^(−N) needs no more than its
displayed count in such intervals. For arbitrary small mesh δ,
take Q = ceil(1/√δ). The bound O(δ^(−s)) proves the upper
box dimension claim. The trajectory constants and hence s
can depend on the fixed system.

## 5. Checking every phase

Use u for the parabolic anomaly in this section only. Put
q = (i,j) on the unit inner circle with phase s+ψ in the
notation of note 24. Set

    D = |Y−q|,    A = Y·q,     A_ψ = Y·Jq,
    T = j−ui,     T_ψ = i+uj,  F = uR−T,    Δ = R⁻³−D⁻³.

The two integrands in du for M and M' respectively are

    H² [F Δ + 3u A/R⁴],
    H² [−T_ψ Δ + (3u/R⁴ − 3F/D⁵) A_ψ].

Indeed (ds/du)V = H²(−u,1), with (−u,1)·Y = uR.
Insert the expression for W₁ in note 24 section 2 into the
work integral. Differentiating D² = R²+1−2A gives
∂_ψ D⁻³ = 3A_ψ/D⁵. This yields the second line.

By note 24 section 3 the tails |u| ≥ 6 cost at most
256/(6 · 6⁶) in each integral. On the positive half the cell
counts on [0,1], [1,2], [2,4], [4,6] are respectively
300, 150, 100 and 60. Reflect the cells for negative u.
Bound sine and cosine at the midpoint of the time interval
with chemlean, enlarging by its half width. Do the same for
each ψ interval and combine by angle addition. Use outward
rounding in units of 2⁻⁶⁴ and interval sums including both tails.

The phase partition in thousandths of a radian starts at
0, 50, 100, 200, 350, 550, 750, then uses steps of 100
to 3050, then ends at 3142. The checks give the following
strict bounds over unions of closed cells.

| Phase in thousandths | Bound | Enclosure of the indicated quantity, rounded out |
| --- | --- | --- |
| 0 to 50 | M' > 20 | [20.590, 115.494] |
| 50 to 950 | M > 1/4 | [0.266, 27.734] |
| 950 to 1650 | M' < −1/4 | [−8.618, −0.272] |
| 1650 to 2550 | M < −1/10 | [−1.357, −0.114] |
| 2550 to 3142 | M' > 1/4 | [0.324, 1.578] |

Reflection and time reversal give M(−ψ) = −M(ψ) and periodicity
gives M(0) = M(π) = 0. Since 2.55 < π < 3.142, the only
other zero on [0,π] is a unique one between 0.95 and 1.65.
Reflecting gives exactly four simple zeros per period. In
particular two phases in addition to the steering phases
of note 24 must be included for the upper count.

## 6. Total time spent on completed trips

The same tree gives a time bound even when there are repeated
near misses of the escape threshold. Starting at launch, sum
the durations of completed steps up to and including the first
one ending outside (1). Stop before any final ascent that never
returns. Write T for this sum, infinite for infinitely many
completed steps within the region. It counts no waiting time
after leaving the region. On the fixed system, for large H,

    length of {t with T > H} is between c H^(−2/3) and C H^(−2/3),
    count up to denominator Q is at most C(Q² H^(−2/3) + Q^(2s)).

Here H denotes a time threshold, separate from the fixed launch
momentum. The length is in the original parameter t. Moreover
for large Q and H₀ ≤ H ≤ c₀ Q^(6/5), there are at least
c Q² H^(−2/3) such fractions. This last lower bound uses only
launches that then escape without a hit.

**Upper bounds.** For a completed step the time is at most
C a^(−3/2) by note 29 section 1, adding the bounded passage
time. The constants can be taken uniform in the current
graph before pulling back to t. By section 2, step duration
greater than h forces the normalized starting parameter into
a single interval of length at most C h^(−2/3) next to the
current threshold. This holds also for small h by increasing C.

At depth j the sum of all inverse Lipschitz bounds p is at most
q^j where q = Σ N_n r_n < 1. Choose q < v < 1 and assign
time H(1−v)v^j to the step at depth j, starting with j = 0.
If T > H some step exceeds its assignment. Summing the lengths
pulled back to t gives at most

    C H^(−2/3) Σ_(j≥0) (q v^(−2/3))^j.

For fractions use the finite tree of section 4. At each visited
node the same length times Q² plus one bounds the count
exceeding its time assignment. The total number of visited
nodes is at most F(Q²), since each contributes at least one
to the sum through its own tail or terminal count. Any trajectory
that leaves this truncated tree through a cluster or terminal
node has already been included in the F(Q²) cover if we count
all those clusters and terminal nodes. Thus allowing for both
sources of extra counts costs at most 2F(Q²).

**Lower bounds.** Use [note 28](28-b-rational-launches.md)
section 1. Its setup ends inside (1). Its next completed step
ends in fast escape outside (1). At scale D = 4^n we get at
least c₁ D^(3/2) disjoint intervals of length at least
2c₂ D^(−5/2) in a span C₁/D, each with T ≥ c₃ D^(3/2).
Choose the smallest such scale with c₃ D^(3/2) > H. This gives
the length lower bound by summing the interval lengths.

For the rational lower bound, choose a large fixed A₀ and put
w = A₀/Q². Require w ≤ c₂ D^(−5/2)/2 by taking c₀ small in
the bound on H. Divide the working intervals into disjoint
open subintervals of length 2w, ignoring the remainder. This
gives at least c₄ Q²/(A₀ D) subintervals. In note 28 section 3
the bound on the number missed by all fractions up to Q uses
k = floor(Q/A₀). With centre span C₁/D the bound is at most

    C₂ Q²/(A₀² D) + C₂ Q(1+log Q)/A₀.

Take A₀ large and then Q large. The second term is negligible
relative to the subinterval count since D ≤ C Q^(4/5).
At least half the subintervals are hit. This proves the lower
bound because D is comparable to H^(2/3).

For example, average the time on these escaping examples over
**all** fractions in the launch interval, giving every other
fraction weight zero in the numerator. Already at H = c₀ Q^(6/5)
the resulting lower bound is c Q^(2/5). A high fraction
of fast escapes in the sense of positive limiting speed is
compatible with a diverging average time before the last ascent.

## 7. A finite list of possible exceptions

The count can be used without identifying or comparing exact
parabolic thresholds. Fix a successful rational system and
constants A,B,r as above. Enumerate the finite list of fractions
up to Q in the launch interval by testing b on the rational
launch formula. A rational upper bound for the bounded t
interval suffices for this enumeration. Compute F(Q²) and the
maximum tree depth with b_survivor_cover.

For all listed starts in parallel search for strict finite
witnesses of either of the following events up to this many
steps.

* The next ascent escapes with positive speed. Certify a finite
  prefix and the outward speed, size and spin tests as in
  [note 32 section 7](32-b-escape-law.md#7-getting-finite-witnesses-without-knowing-the-mass-thresholds).
* A completed step ends strictly outside (1). Certify the event
  sequence, safety to that point and a strict violation of at
  least one bound in (1).

In each case one may stop at the first witness. It is unnecessary
to prove that every previous section value lies inside (1).
In particular an earlier exact equality cannot block this search.
The check of a strict violation uses the actual section coordinates.
Even on the first exit the close passage has bounded b₂ and changes
z by O(ε), so the chart still applies.

Any start with neither witness must still be making the required
steps in (1) or have a zero-speed escape before completing them.
Indeed the flight and passage bounds apply through the first
exit, and the two finite witness searches succeed eventually
on the indicated open outcomes. Thus as soon as at most F(Q²)
fractions remain without a witness we can stop. This is a
terminating search with those constants in its description.
The arithmetic routine bounds the list size. It does not run
the enclosure searches. A certified exit from (1) still needs
a separate analysis for the original STAY question.
