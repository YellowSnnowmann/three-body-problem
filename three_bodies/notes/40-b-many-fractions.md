# 40. How many fractions follow a whole list of large returns?

[Note 28](28-b-rational-launches.md) counts rational launches
making **one** prescribed trip after a setup trip. We can get
the same powers for an arbitrary list, using the product of
the requested radius factors. The loss in the estimates is at
most exponential in the **number** of trips, independent of the
sizes and their order.

This is a proposed hand argument. I read the relevant parts of
[notes 24](24-b-steering.md), [27](27-b-return-codes.md), 28
and [31](31-b-survivor-count.md). No external source is used.
I rely on their hand proofs for the dynamics, including branch
separation, uniform inverse derivatives and coverage of every
phase. The counting, limits and joins to the dynamics below
are by reading. The function `clustered_hits` in
[b_launch_denominators](../b_launch_denominators.py) gives a
finite arithmetic check with supplied covers. Its
[tests](../../tests/test_b_launch_denominators.py) use artificial
bounds. No physical constants are certified by the program.

## 1. What is fixed and what is counted

Use one fixed rational system in the joint range of notes 27
and 31. Use the rational velocity curve t of note 24 with
β ≤ b ≤ 2β. These starts have the same masses, positions,
negative energy and angular momentum. Count distinct reduced
fractions t. A step means an exterior return and the following
close passage with the same pair as in note 31. Require at
the outgoing section after each step

    |b| ≤ 2β,       |z| ≤ 13/2.                                   (1)

First allow one setup step. For the next k ≥ 1 steps prescribe
any nonnegative integers n₁,…,nₖ and put

    Dᵢ = 4^nᵢ,       P = D₁ ··· Dₖ.

Require each corresponding maximum Jacobi radius Mᵢ to satisfy

    Dᵢ R₀ < Mᵢ < 2 Dᵢ R₀,      R₀ = K/(εβ).

There are fixed constants 0 < c < 1 < A,B such that

* at least c^k P^(3/2) fractions of denominator q with
  c^k P^(5/4) < q ≤ A^k P^(5/4) do all this, make one more
  complete exterior return and then escape with positive speed,
  always avoiding hits at 1/1000,
* at most B^k P^(3/2) fractions of denominator at most
  A^k P^(5/4) meet the requirements through the prescribed
  steps, whatever happens afterwards.

For example, take nᵢ = i for i = 1,…,k. With Q the integer part
of A^k P^(5/4), the count is Q^(6/5 + o(1)) as k grows, even
with the last escape required. The same exponent holds for
every list with average nᵢ tending to infinity. On the velocity
curve the initial Cartesian velocity denominators are at most
a fixed multiple of Q² by clearing the quadratic denominator.
The fractions found at successive lengths may all be different.

## 2. The scale of a prefix

Constants C > 1 and 0 < h < 1 below may change between
inequalities. They depend only on the fixed system. We write
C^k even for a shorter prefix, absorbing fixed factors since k ≥ 1.

Take a prefix of j prescribed symbols with product L, allowing
j = 0 and L = 1. In the graph construction of note 31, at most

    C^k L^(3/2)                                                     (2)

graphs suffice after setup and that prefix. Their inverse
maps to t from the outgoing b band have Lipschitz constants
at most C^k L^(−5/2). Indeed on the setup trip the maximum
binding a is bounded below by β/2 by the exterior estimate.
For symbol D use

    ε a M = K − h(M)²/(2M)

where here h(M) denotes outer specific angular momentum, bounded
on the exterior arcs. The right side lies between K/2 and K
for the chosen large section. Thus β/(4D) ≤ a ≤ β/D.
This meets only a fixed number of the dyadic shells of note 31.
Its sections 2 and 3 give at most C D^(3/2) children per
parent and inverse Lipschitz bound C D^(−5/2). They include
partial windows at shell boundaries. Multiplication gives (2)
and the inverse estimate. If j < k, on each graph the next
required symbol D restricts b to within 2β/D of its threshold
by da/db ≥ 1/2. Thus the relevant t lie in one interval per
graph of length at most

    C^k L^(−5/2) / D.                                                (3)

For j = k just use the whole final band, omitting the division
by D. Fractions of denominator at most Q are at least Q⁻²
apart by cross multiplication. Taking Q ≤ A^k P^(5/4) at
j = k gives the upper count of section 1 for any fixed A.

For a lower bound, fix **one** setup graph from note 27.
Keep all the separated choices there for each symbol, using
one steering window per parent. Its allowed region has
|z| ≤ 6.001 by the definition of L₀ in note 24. Each restored
graph meets (1) throughout. At the end use one extra symbol
zero with its open exit interval of note 27 section 3.
Only after this extra flight do we leave (1). The derivative
lower bounds on each inverse, including setup and exit, and
the branch counts yield at least

    h^k P^(3/2) disjoint open intervals of half length
    at least w = h^k P^(−5/2).                                     (4)

Shrink to half length w. Every midpoint still meets all
requirements through the prescribed steps, so (2) and (3)
cover the midpoints. The lower bound on the number of intervals
uses only the chosen windows. The upper bound need not make
that restriction.

## 3. A cover at every denominator scale

For 1 ≤ T ≤ P^(5/4), the parameters meeting the prescribed
steps can be covered by

    C^k T^(6/5) intervals of length T⁻².                            (5)

Take the longest prefix with L ≤ T^(4/5). If the prefix is
complete use (2) and the full final band, since T = P^(5/4).
Otherwise the next factor D satisfies LD > T^(4/5).
Cut (3) into pieces of the required length. The number is at most

    C^k (L^(3/2) + T²/(LD)) ≤ 2 C^k T^(6/5).

This intermediate scale matters if one symbol is much larger
than the preceding ones. The estimate uses the concentration
near the next threshold **before** counting its children.

## 4. Fractions inside the exit intervals

Let Q = floor(A^k P^(5/4)). A midpoint x of a missed interval
of (4) admits a reduced fraction p/q with

    w ≤ |x−p/q| ≤ 1/(qQ),     q ≤ min(Q,H),     H = 1/(Qw).

Indeed put the fractional parts of 0,x,…,Qx in Q equal bins,
subtract two in the same bin and reduce. Reduction only weakens
the upper error bound. The lower error follows from missing
the open interval. Take A large enough that H ≤ P^(5/4).
If H < 1 nothing is missed.

Group denominators by T ≤ q < 2T for powers of two T starting
at one. The fractions are separated by at least 1/(4T²).
They lie within 1/(TQ) ≤ T⁻² of the midpoints. By (5) at most
C^k T^(6/5) such fractions occur. Each accounts for at most
1 + H/T midpoints because those are separated by at least 2w.
Summing the geometric series in T^(1/5) bounds the number
of misses by

    C^k H^(6/5) ≤ C^k (2/(A^k h^k))^(6/5) P^(3/2).

The constants on the left are independent of A. Choose A once
so this costs less than a quarter of (4) for every k. Each
interval hit gives a distinct fraction. To discard very small
denominators, use (5) directly at T = c^k P^(5/4). At most
2 C^k T^(6/5) fractions of denominator ≤ T can meet the
requirements. For T < 1 there are none. Choosing c sufficiently
small removes at most another quarter and gives section 1.

The finite check accepts a list of covers (m,l) of the same
midpoints, each by m intervals of length l. At scale T take
the smallest of the bounds

    m (1 + floor(4 T² (l + 2/(TQ))))

on the number of nearby fractions. Multiply by
1 + floor(1/(TQw)) and sum over the dyadic groups. This uses
only integer and rational comparisons. With a single cover of
the full launch interval this can lose all information.

## 5. Counting all ways to reach a large product

The same exponent holds even if we allow **every** sequence
of phases and radii until a product threshold. Use dyadic
factors dᵢ = 2^mᵢ this time, where

    mᵢ = floor(log₂(3β/aᵢ)).

These integers are nonnegative since every return from (1)
has aᵢ ≤ 2β + β/10. Each dᵢ is within fixed positive factors
of Mᵢ/R₀ by the turn equation and the uniform bound on h.
For a prescribed band from section 1, dᵢ ≥ Dᵢ.

Take any k = k(Q) ≥ 1 with k/log Q tending to zero. Set

    U = (Q/A^k)^(4/5) / 4.

Count fractions of denominator at most Q that make the setup
step and then reach product d₁ ··· dⱼ ≥ U by some j ≤ k.
Require (1) up to the start of the trip that reaches the target,
including after setup. Allow also a zero-speed escape instead
of that last return, counting its factor as infinite.
The count is

    Q^(6/5 + o(1)).                                                  (6)

Indeed, for the upper bound stop just before the first crossing
of the product threshold. A preceding list of factors with
product L < U gives at most C^k L^(3/2) graphs, each with
inverse Lipschitz bound C^k L^(−5/2) by the same shell estimates.
The last binding is ≤ 3β L/U or is zero. Its whole range costs
only one interval per graph of length ≤ C^k L^(−3/2)/U by
threshold clustering as in (3). The fraction count is at most

    C^k (U^(3/2) + Q²/U) ≤ C₁^k Q^(6/5).

The number of preceding lists is at most

    k binom(k + ceil(log₂ U), k)

for large Q by counting nonnegative tuples with bounded sum.
This is Q^o(1), since binom(N,k) ≤ (eN/k)^k by the binomial
expansion of (1+k/N)^N. For the lower bound take P the largest
power of four at most 4U. Then U < P ≤ 4U and
A^k P^(5/4) ≤ Q. Distribute its exponent over the k symbols
in any order and apply section 1. These fractions already give
the claimed exponent and escape with positive speed. No estimate
for launches that leave (1) before reaching the target is implied.

## 6. Infinite excursions in this region

There is also a sharp statement over the reals. Consider t
making the setup step and infinitely many steps obeying (1).
The subset with

    limsup (log d₁ + ··· + log dₖ)/k = ∞                            (7)

has Hausdorff dimension **3/5**. The same dimension holds
if we require Mᵢ to tend to infinity. These orbits return to
a bounded region infinitely often. The condition in (7) may
miss unbounded returns with very rare large peaks.

For the upper bound fix s > 3/5. A list with sum mᵢ = N
has a cover with total s power of lengths at most

    C_s^k 2^(−η N),       η = (5s−3)/2 > 0,

by (2) and the final band bound for dyadic shells. Sum over
all lists with N ≥ Hk. The result is bounded by

    [C_s 2^(−η H/2) / (1−2^(−η/2))]^k

by summing the remaining geometric series separately for each
entry. Choose H large enough to make this summable in k.
The covers from k ≥ l cover (7) for every l, and their total
cost tends to zero. Their largest length also tends to zero.

For the lower bound take just nᵢ = i on the separated graphs
of note 27. Write Pⱼ = 4^(j(j+1)/2). Give each parent's
children equal shares of its mass starting from total mass one.
One can realize these choices by subdividing a uniform unit
interval into successive half-open intervals of the given
shares. Nested closed launch intervals shrink to points by
note 27, giving a probability measure on the launches.
A depth j interval has mass at most C^j Pⱼ^(−3/2).
Distinct intervals at that depth have gaps at least

    gⱼ = h^j Pⱼ^(−5/2)

for fixed small h. Indeed use the gap in note 27 section 2
at the first different child and multiply by the lower
derivative bounds back to setup. The estimate only decreases
if extended to depth j. For gⱼ₊₁ ≤ r < gⱼ an interval of
length r meets at most one depth j interval. For every s < 3/5
with s positive its mass is thus at most C_s r^s, since

    C^j Pⱼ^(−3/2) / gⱼ₊₁^s → 0.

The quadratic term in j in the logarithm is strictly negative.
Summing the mass bound over any interval cover of the support
gives a positive lower bound on the sum of s powers. This
proves the dimension claim. Every one of these motions avoids
hits by note 27.

Even on this one prescribed infinite list the lower bound
survives removal of all fractions and all numbers admitting
infinitely many approximations

    |t−p/q| < q^(−2−δ)

for any δ > 0. To see this, take T ≤ q < 2T dyadically.
Apply (5) with the shortest prefix having Pⱼ ≥ T^(4/5).
Then j = O(√log T), so the number of candidate reduced
fractions within T⁻² of the support is at most T^(6/5 + o(1))
by spacing. Choose s < 3/5 with (2+δ)s > 6/5. The sum over
dyadic T of the measures of these approximation intervals
converges by the mass bound. The union of the tails therefore
has measure tending to zero. Take δ = 1/l for all positive
integers l, and discard the countable rational set, which has
zero mass too. The remaining set still has full measure for
this construction and hence dimension 3/5.

This illustrates the rational obstruction. A finite list has
many exact fractional realizations, even ones with a guaranteed
final escape. Its infinite continuation can be large in dimension
even after removing every fraction. We have no proof that any
fraction stays in this construction forever.
