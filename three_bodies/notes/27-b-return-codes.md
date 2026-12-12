# 27. Prescribing the size of every return

**Proposed result.** Fix suitable rational masses, positions, negative
energy and angular momentum as in [note 24](24-b-steering.md). There
is a fixed rational R₀ such that, after one initial trip, any sequence
of nonnegative integers n₁,n₂,… can be realized. Trip k reaches a
maximum Jacobi radius strictly between

    4^nₖ R₀   and   2 · 4^nₖ R₀.

Every trip returns. All three distances stay above 1/1000 for all
forward time. A program computing the sequence gives a program
computing the launch velocities, uniformly for this one system.

Consequently, for inputs given by approximation programs, deciding
boundedness is Σ₂-complete and deciding oscillation is Π₂-complete
even under the promise of no hits and repeated returns. This addresses
the conjecture in [note 5](5-is-there-a-method-for-every-start.md)
section 4. **For inputs given as fractions the question remains open.**
Section 5 gives a finite result with fractions.

I read that section and the relevant arguments in notes
[23](23-b-long-flight.md), 24, [25](25-b-unbounded-returns.md) and
[26](26-b-uniform-twist.md). No outside paper is used. This hand
argument depends on the uniform derivative estimates of note 26
and the two passages of note 24. [b_return_code](../b_return_code.py)
computes finite symbols and rational precision bounds. The dynamics,
effective search and infinite reduction are by hand. The choices of
small rational constants are existential. No orbit following an
infinite code has been certified here by machine.

## 1. Graphs that cross the escape threshold

Use the section, coordinates and order of choices of note 24.
In that note choose β even smaller if needed so 400β is smaller
than the uniform steering neighbourhood radius of section 4. Use
outgoing graphs over **−2β ≤ b ≤ 2β**, with both slopes at most
100 and z in the same allowed region. One choice of the phase
window works for the whole graph, by applying the rule at its
midpoint. The endpoints of each window have work below −10β and
above 10β. The C¹ limit of the close passage in note 24 section 2
holds on the larger compact section |b| ≤ 4β. Its proof takes
ε to zero with bounded b of either sign.

To obtain the first such graph from the rational launch curve, use
one trip of note 24 sections 5 and 6 on the original positive band.
There b₁ differs from a by less than β/8 and a ≤ 7β/4. With the
passage error below β/4 the endpoint values of b₂ are above 3β
and below −3β. Use the longer restriction to [−2β,2β]. The z and
slope tests hold with slack throughout, including a small extension
at both ends. This is the setup trip. Fix one such interval. Its
change of coordinate between the launch parameter t and b₂ has
absolute derivative bounded above and away from zero for our
fixed system. Take rational β,S,λ,ε in the indicated regime with
S as in note 24 section 1. Set R₀ = K/(εβ).

## 2. One prescribed excursion

Given a graph as above and a symbol n ≥ 0, write

    D = 4^n,      u = β/D,       a = us,       3/5 ≤ s ≤ 4/5.

Use the actual binding a at the outer maximum. Section 4 of note
26 gives this whole band on the graph with 1/2 < da/db < 2.
Since M = (K − h(M)²/(2M))/(εa), these maxima are strictly
inside (DR₀,2DR₀), with uniform relative slack. The maximum
coordinate Z(a) has bounded derivative. For the incoming phase
φ = ψ − T_S of note 24 solve backwards for the same a,Z(a)
using the inverse of note 26. Use bounded starting lifts, modulo
a constant whole turn for the incoming window. The only remaining
matching condition is

    Q(s,ψ) = (εu)^(3/2) [α_out(us) − α_in(us,Z(us),ψ−T_S)]
           = 2π k (εu)^(3/2),             k integral.

The two endpoint states then agree up to rotation by the chart
of note 23, and uniqueness joins the two halves. Uniformly in
the graph, symbol and window,

    Q = 2P(s) + o(1),       Q_s = 2P'(s) + o(1),
    c (εu)^(3/2) ≤ |Q_ψ| ≤ C (εu)^(3/2).

Indeed on either half m = εus/d, so εu/d = m/s stays bounded
above and below. Multiply (2) of note 26 by (m/s)^(3/2) for
values. For derivatives along s the section tangent has norm O(u)
and Da on it equals u. Thus the main term has the extra factor
u/ν = m/s and the error stays o(1). Homogeneity of P and P'
gives the stated formulas. For the ψ derivative only the incoming
phase varies, with a,Z fixed, so (4) of note 26 applies.

Take a closed interval of positive length strictly inside the range
of 2P on this s band. Each integer with right side there gives
one solution s_k(ψ) across the entire window by strict monotonicity.
There are at least c (εu)^(-3/2) such integers. We have

    c ε^(3/2) u^(5/2) ≤ |db_parent/dψ| ≤ C ε^(3/2) u^(5/2).        (1)

This follows by implicit differentiation, multiplying by u and
using the two bounds on da/db. At the centre of the window the
separation in s of two solutions is at least
2π |k−k'| (εu)^(3/2) / sup|Q_s|. Their variation over the window
is at most C (εu)^(3/2). Keeping every J-th integer for a large
fixed J therefore gives disjoint parent intervals with gaps at
least c ε^(3/2) u^(5/2). There are still at least c (εu)^(-3/2)
such intervals, at least two even for n = 0 by taking ε small.

## 3. Recovering a graph and an exit

Write b₁,z₁ for the incoming coordinates at S on one of these
intervals. With the errors uniform in n, note 26 and (1) give

    |b₁−a| ≤ C/S³,                  |z₁−z_parent| ≤ Cε/S^(3/2),
    |db₁/dψ| ≤ C/S² + o(1),        |dz₁/dψ| = O(ε).

For the derivatives the inverse at fixed a,Z contributes the
bounds in note 26 section 4. The variation of the target a,Z is
O(ε^(3/2) u^(5/2)). The absolute error on b₁ suffices even when
u is far smaller than 1/S³.

Take S large and the masses small as in note 24 section 6.
In particular the b₁ slope is below 1/32, its value has magnitude
below β, and the exterior change in z fits the steering tolerance.
The close passage gives

    b₂ = b₁ − M_work(ψ) + error,      −C ≤ db₂/dψ ≤ −1/8,
    |dφ₂/dψ| ≤ 2,                    |dz₂/dψ| = O(ε).

Here M_work is the integral called M in note 24. Use its lower
derivative bound 1/4 and take the first error below β/4 in C¹
with β small. The new z lies strictly inside the allowed region
by the selected field estimate of note 24 section 4. Again b₂
ranges from above 3β to below −3β. Restrict to [−2β,2β] to
recover a graph with strict slope bounds and room to extend.
The absolute derivative from b₂ back to b_parent is between
constant multiples of ε^(3/2) u^(5/2). The upper bound can be
taken below 1/2 simultaneously for all n.

Alternatively restrict to −3β < b₂ < −5β/2. This gives an open
interval with length at least c ε^(3/2) u^(5/2) in b_parent
and fast escape forever by note 23 section 6. Both alternatives
avoid hits throughout. All exterior trips stay in the collars of
notes 25 and 26, and the intervening passages are in the compact
family of note 24 section 2.

## 4. Infinite words and effective choice

Nesting one child for each symbol gives a unique parameter, by
the uniform contraction of the inverse maps and the fixed setup
change of coordinate. Each trip takes at least one time unit by
increasing S and decreasing ε, since it crosses from S to at
least R₀ at bounded speed. Each close passage comes back inside
a common size bound. During trip k and its passage all distances
are below 4 · 4^nₖ R₀, by the bounds on M, the bounded binary
and the compact passage. At least one outer distance at the
maximum is at least M since the pair centre is a convex combination.
Thus bounded symbols give bounded trajectories. Unbounded symbols
give oscillation with arbitrarily late visits to a fixed bounded
region.

For effectiveness one need not evaluate the infinite-time maps or
know a modulus for the asymptotic errors. Fix the successful rational
system and β once for all. The following is an existence proof for
one algorithm with those constants in its finite description.

* Find a compact rational parameter interval for the setup graph,
  bracketing both endpoints strictly. Require one safe trip, monotone
  final b with nonzero derivative, strict slopes, and z strictly
  allowed as in note 24 section 8. Require |b| < 3β at this final
  section. Require the same graph tests at every subsequent step.
* For the next symbol enumerate closed rational intervals strictly
  inside the parent with length less than 3/4 of its length.
  Require a first exterior maximum strictly in the specified band,
  re-entry and the next outward crossing in that order. Check the
  strict bounds on all distances, including 1/1000 below and
  4 · 4^n R₀ above, throughout this step. Check elapsed time
  greater than one and transversality of each event.
* Dovetail finite-time enclosure searches over these candidates,
  taking the first success in a fixed order. Section 8 of note 24
  explains the convergent interval tests on the flow and its first
  variation. For the maximum use p = 0 with p' strictly negative,
  checking the sign of p outside its bracket on the exterior.
  The analogous tests for R−S isolate the first required crossings.
  Strict inequalities on compact intervals allow finite subdivisions.

Existence for **any** accepted parent follows by restricting it to
the full band of b. Sections 2 and 3 give at least two disjoint
children for the requested symbol. One occupies at most half the
parent length in t. The strict tests persist on a slight extension
of that child, giving rational endpoints and the required shrinkage.
The initial search succeeds by section 1. Hence a finite prefix
suffices for any requested accuracy, by the geometric bound on
interval lengths. Evaluating the rational launch formulas on these
intervals gives the required approximations to velocities.

Now take any Σ₂ predicate on integers i, written

    ∃n ∀t  R(i,n,t)

with R decidable and n,t nonnegative integers. At stage j ≥ 0
use the least n ≤ j passing all tests t ≤ j, or j+1 if there is
none. A witness bounds the whole sequence. If there is no witness,
each finite set of candidates is eventually ruled out forever.
The program for the velocities is produced uniformly from i, always
meeting the promise, and STAY holds exactly for the predicate.
Complementing gives Π₂ hardness of oscillation on the same promise.

For the upper bound a program input is promised to give approximations
with the specified error and a global collision-free motion. For each
integer N one can enumerate strict witnesses that some distance
exceeds N at a nonnegative rational time by finite-time enclosure.
Continuity suffices to catch every exceedance. STAY says there
exists N for which that search never succeeds, a Σ₂ condition.
On the promise of arbitrarily late returns to a bounded region
oscillation is its complement. This is completeness for promise
problems. The classification of malformed input programs plays no role.

## 5. Finite words with exact rational data

After the setup flight, prescribe k symbols, recovering a graph
after each. Then take one extra flight with symbol zero and its
exit interval of section 3. There is a fixed rational 0 < c < 1
such that an open interval of initial parameters t of length at least

    c^(k+1) · 2^(−5 Σ nᵢ)

works. Indeed each inverse derivative has a lower bound of the
form c₁ 4^(−5n/2) for the fixed system. Absorb the fixed final
exit length and minimum setup derivative in c. One can decrease
c further to allow rational endpoints inside this interval.
A dyadic grid of spacing strictly smaller than that length gives
an interior point with O(1 + k + Σ nᵢ) bits. The velocities have
the same bit bound by note 24 section 1. These rational starts
avoid hits forever and eventually escape with positive speed.

For every infinite code each finite prefix can therefore be followed
by rational data leading to escape. The fraction can change at
every step. There is no bound independent of k on its denominator.
[Note 28](28-b-rational-launches.md) improves the denominator
estimate for one large prescribed trip by using many choices at once.

## 6. Giving the algorithm exact signs as well

There is a stronger version of section 4. The input program can
also supply the **exact sign, including equality**, of every
polynomial with rational coefficients in the initial masses,
Cartesian positions and velocities. This extra information is
uniformly computable in the reduction. Thus even allowing these
queries leaves the two hardness results unchanged. This deals
with a possible ambiguity about what an exact input can reveal.

Enumerate all nonzero integer polynomials in the one variable t.
At the next stage of the nested search take the next polynomial
of degree m. Instead of choosing a single symbol at a time,
compute a block of r consecutive requested symbols, in order,
with 2^r > m+1 and r ≥ 1. Require all the safe trip and band
tests of section 4 for the block and the outgoing graph tests
at its end. Also require the polynomial to have strict constant
sign throughout the new closed interval. Keep the same 3/4
length requirement. This extra test is effective by subdividing
the rational interval and enclosing the polynomial on each piece.

To see existence, apply sections 2 and 3 repeatedly using two
disjoint children at each step. At least 2^r disjoint closed
descendant intervals result, each realizing the whole block.
At most m of them can contain a root, by polynomial division.
At most one can exceed half of the parent length. Thus at least
one can be slightly extended with strict slack for all tests.
Each stage still uses a finite prefix of the symbols, and the
interval lengths still decrease geometrically. This produces
a transcendental parameter t for every input to the reduction.

Substitute the launch formulas of note 24 section 1 into any
requested polynomial in the data. Clear denominators by a
positive integer and powers of 1+ρt². The resulting integer
polynomial is either identically zero, decidable by its coefficients,
or occurs in the enumeration. In the latter case the stage at which
it was excluded supplies the sign. This computation always halts
and can be repeated from the same deterministic search. It covers
exact comparisons of rational functions too whenever their divisors
are nonzero.

There is a precise limitation here. The launch parameter can be
recovered from the initial relative velocities by

    t = P / (ρ(v₀+v)).

Thus the strengthened reduction deliberately avoids **every**
fractional launch. An algorithm promised a fraction could simply
enumerate candidate fractions and test for equality. There is
no such terminating enumeration for the inputs of this section.
