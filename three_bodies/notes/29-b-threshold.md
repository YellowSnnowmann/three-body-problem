# 29. One possible exceptional fraction on a branch

Consider a fixed outgoing graph of [note 27](27-b-return-codes.md)
after the setup trip, or after any fixed finite chain of its graph
restrictions. Write t for the original launch parameter. There is
a unique threshold t* on that interval. On one side the next trip
returns, on the other the far body escapes with positive speed, and
at t* it escapes with speed tending to zero. In particular this
last kind of escape is computable on each such graph in the sense
that we can compute its unique launch to any precision.

For fractions t of denominator at most Q we can isolate at most
one candidate for equality, with no need to run trajectories
for every fraction. Apart from at most one such fraction, all
**returning** trips on this branch have maximum at most C Q²
and duration at most C Q³. Constants depend on the branch.

This is a proposed hand proof. I read the relevant parts of notes
[23](23-b-long-flight.md), [25](25-b-unbounded-returns.md),
[26](26-b-uniform-twist.md), 27 and [28](28-b-rational-launches.md).
No external paper is used. The estimates, monotonicity and existence
of the search are by hand. The function
[`possible_threshold`](../b_launch_denominators.py) checks only
the arithmetic given a strict rational bracket. Section 4 gives
a shorter search. [`isolate`](../b_threshold.py) performs its exact
arithmetic given a certified observation routine. The
[tests](../../tests/test_b_threshold.py) supply synthetic observations.
Neither function certifies a small-mass threshold or integrates
an orbit.

## 1. The other side of the transition

Use b₀ for the outgoing section coordinate, increasing along the
graph. By note 26 section 4 the returns occupy (b*,2β] within the
band. On them the binding a at the maximum is strictly increasing
with slope between 1/2 and 2 and tends to zero at b*. The orbit
at b* is parabolic by note 25 section 1. We must exclude a second
zero-speed escape below b*.

For every b₀ in [−2β,b*] the orbit ascends to infinity. From the
radial acceleration bound integrated from R to infinity,

    w² ≥ K/R,       w = p,       |V| ≤ C w.

We also have w ≤ C/√S by the initial speed bound and p' < 0.
At every finite R ≥ S the map b₀ ↦ b(R) is smooth along the graph
to the degree of the graph, by transversality. Its derivative is
between 1/2 and 2, uniformly in R. Here are the changes needed in
note 26 section 2 to prove this assertion.

* We only have a lower bound on w relative to 1/√R. The estimate
  on |δw|/w still holds, and |δw| ≤ C(ε√R |δb| + |δh|/R^(3/2))
  gives the same bound on δe by the algebraic direction formula.
  The partial derivatives in R at fixed U,ℓ obey
  |w_R|/w ≤ C/R and |e_R| ≤ C/R^(3/2).
* In F_b use |V|/w ≤ C with the same partial derivative costs.
  The h and c/λ rows use 1/w ≤ C√R. In the θ row use
  |A'| ≤ Cε(R⁻⁴ + |V|R⁻³) in physical time. Its quotient by w
  is O(ε R^(-5/2)) with the previous derivative costs.
  Indeed V = w e + h Je/R has derivatives at most Cw times
  the costs in note 26, and |A| stays near one.
* The longitude bounds only need upper bounds on 1/w and its
  partials. For the integration by parts use P_i equal to the
  physical rate of that slow variable divided by Ω. Since |V| ≤ C,
  all three physical rates are O(ε/R³), with the same costs for
  partial derivatives as before. Thus the bounds on P_i and
  their partials used in note 26 still hold.

The entire integral estimate (3) there applies between S and any
finite R. After allowing for both graph slopes of size at most
100, the error in the derivative of b(R) relative to 1 is below
1/2 by the same order of choices. This proves the assertion.
The limit b∞ exists by integration of |b_R| ≤ C/R⁴. Pass the
two slope bounds to differences of the limiting values. Since
b∞(b*) = 0 we have b∞ < 0 below b*, proving strict escape there.

Consequently the function g equal to a on the returning side and
b∞ otherwise satisfies throughout the band

    (y−x)/2 ≤ g(y)−g(x) ≤ 2(y−x)          for x < y.

For points on opposite sides, add the bounds through b*. In
particular the speed at infinity on the escaping side satisfies
p∞² = −2εg. Each graph change of coordinate from section b₀ to
the original t has derivative of constant sign bounded above and
away from zero on its compact band. This proves uniqueness and
gives the following comparisons for the next returning excursion,
with constants allowed to depend on the graph,

    M comparable to 1/|t−t*|,       duration comparable to M^(3/2).

Indeed εa = K/M − h(M)²/(2M²). Integrate the two bounds on p'
from the maximum on each half to bound w² above and below by
positive multiples of 1/R − 1/M. The time estimate follows by
R = Mx in the integral of 1/w, since S/M < 1/2. The other
coordinate and separation bounds up to re-entry follow from note 25.

## 2. What the threshold lets us decide

Use a graph with the strict extension and finite search data of
note 27. The orientation of the t interval is known from the
nonzero section derivative. For each requested precision enumerate
pairs of rational interior parameters in the graph band closer
than that precision. Run finite enclosures from the launch, seeking
a transverse maximum on the returning side of the bracket and
an outward witness p² > 4K/R on the other. Require that the
previous finite itinerary is followed, and that each event is
on the next exterior trip. The signs are open, and both kinds
occur arbitrarily close to t*. Thus this search terminates and
the bracket strictly contains t*.

For an integer Q ≥ 1 request width at most 1/Q². Two distinct
fractions with positive denominators at most Q are separated
by at least 1/Q² by cross multiplication. The open bracket
therefore contains at most one. The least-denominator search
of note 28 either finds it or shows there is none. All fractions
in the graph band outside the bracket, including its endpoints,
are now classified for this trip by exact comparison. The possible
candidate could still be on either side.

For a size bound use the interval of radius 1/(2Q²) about t*.
It also contains at most one fraction in its interior. Outside
it the comparisons in section 1 give the claimed bounds on M
and duration. For a single exceptional set serving both purposes,
first use a bracket of width less than 1/(4Q²), then enlarge
it on both sides by 1/(4Q²). The new width is below 1/Q²
and every point outside it has distance at least 1/(4Q²)
from t*. Intersect with a positive launch interval if necessary.

There is a nonuniform conclusion for any **one fixed graph**.
If t* is irrational, successive brackets eventually exclude
every given rational t. If t* is rational, there exists a
program with that fraction in its finite description, deciding
by comparison. This case split does not supply a uniform test
for equality on a sequence of graphs. It also only decides
the next excursion.

## 3. Rationality changes the growth rate

On this graph the following two alternatives are equivalent
respectively to rationality and irrationality of t*.

* If t* = p₀/q₀, every distinct returning fraction t = p/q
  satisfies |t−t*| ≥ 1/(q q₀). Hence M ≤ Cq.
* If t* is irrational, infinitely many returning fractions
  satisfy M ≥ c q², with duration at least c q³.

For the second claim start the mediant search of note 28
around t*. After both denominators are positive, each update
retains adjacent fractions enclosing t*. Both sides are updated
infinitely often. Otherwise the moving endpoint converges to
the fixed rational endpoint by repeated addition, contradicting
strict enclosure. Just before the search changes from updating
one side to updating the other, the side about to be updated
has the smaller denominator q, because the last update replaced
the opposite denominator by the sum. Its distance to t* is
less than the bracket width, which is at most 1/q². Such
changes occur infinitely often in both directions with q
tending to infinity. Choose the returning side and apply section 1.

These approximants are guaranteed safe through re-entry. Their
later fate is unspecified. The rational launches in note 28 have
a weaker radius bound and the additional guarantee of permanent
escape after re-entry. Neither estimate decides whether a single
fraction can follow bounded trips indefinitely.

## 4. Bracket the threshold without waiting for a full return

A more quantitative search uses **O(Q) total physical time**
across the selected trajectory segments to reach width 1/Q².
This measures the sum of the time horizons of the initial value
problems. It gives no bound on CPU time, subdivisions, refinement
attempts or working precision. The constant depends on the fixed
graph.

First, on any ascending leg, for L ≥ S reached before a turn,

    |g − b(L)| ≤ 10000/L³.                                          (1)

Here g is the binding at the turn or its limit on infinite ascent.
Take the regime of note 25 with S ≥ 16, K ≤ 2, |q| ≤ 2, |h| ≤ 3
and initial p ≤ 1. In the outer perturbation W of note 23 expand
the field X/|X|³ at Y. Its second derivative has norm ≤ 24/|X|⁴
by differentiating twice. The weighted linear term cancels. The
weighted sum of the squared displacements is α₁α₂ |q|² ≤ 4ε.
The segments stay at radius at least R/2. Thus

    |W| ≤ 2 · 12 · 16 · 4 ε/R⁴ = 1536 ε/R⁴,
    |b'| ≤ 1536 (p/R⁴ + 3/R⁵).

Integrating the first term from L costs at most 1536/(3L³).
For the other use ∫ dt/R² ≤ 2p(L)/K ≤ 2 by the acceleration
bound. The total coefficient is at most 1536(1/3 + 6) = 9728.
This proves (1) including on parabolic and positive-speed escapes.

The binding g can therefore be approximated to error δ by the
following single trajectory problem. Choose an integer L > S
with 10000/L³ ≤ δ/2. Detect either of these two open events
on the next ascent.

* A transverse maximum strictly below 2L. Use b there.
* An outward crossing of L with positive radial speed. Use b there.

In each case evaluate b to error at most δ/2. At a turn exactly
at L the first event works. At a turn exactly at 2L the second
works. The overlap removes any need for a test of equality at
the cutoff. At least one valid event occurs before 5 L^(3/2)
time units from S. Indeed for X equal to the radius at a valid
event, w² ≥ K(1/R − 1/X) up to that event. Thus the time is
at most π X^(3/2)/2 by integration and X ≤ 2L. One can search
for both certificates with this common horizon by the finite
enclosures of note 27. Only the relevant prefix must be safe.

Now fix a rational launch bracket strictly containing t* inside
the graph and a positive rational μ with

    |g(t)| ≥ μ |t−t*|.

Here g(t) means g composed with the section map. One may use
half a positive lower bound on |db₀/dt|, available by strict
finite tests on the fixed setup or finite chain. Section 1
gives the inequality. To halve a current bracket of length h,
sample its midpoint with δ = μh/16. If the approximate value
has magnitude above δ, the sign is known and we keep the
corresponding half. Otherwise the midpoint lies within h/8 of
the threshold, so take the middle half. Each retained bracket
still contains t* strictly.

Taking the least suitable integer L costs a horizon O(1+h^(-1/2))
per halving, including the bounded time to follow the fixed
preceding itinerary. Sum the geometric series until h ≤ 1/Q².
There are O(1+log Q) trajectory problems and their horizons
sum to O(Q). This procedure can leave one unresolved rational
candidate even with arbitrarily accurate finite enclosures.
