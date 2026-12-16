# 19. The phase survives averaging

Here are two rational starts with the same three unequal masses,
equal energy, equal angular momentum, the same three distances and even
the same instantaneous inner Kepler orbit. One returns from its first
outward leg. The other escapes with positive speed. In particular one
cannot decide even the next return from just these data. This comparison
does not settle the fate of the returning start after re-entry.

Sections 1–4 give a hand proof with explicit constants. Section 5 gives
the construction to higher orders without explicit constants. I read
[notes 15](15-b-excursion.md), [16](16-b-radial-graph.md) and
[18](18-b-kepler-mean.md). The scalar sign checks are in
[b_phase_sign](../b_phase_sign.totum.py). The vector and derivative
estimates, integrations, finite Poisson algebra and joins to the exact
numbers are by reading. No paper is used.

## 1. The pair of starts

Use G = 1 with masses 1,3,2 as in note 18. In the plane the relative
inner displacement and velocity start at q = (1,0), u = (0,2). The
inner centre is at rest at the origin. The third starts at Y = S e
with V = v e. Take any integer n ≥ 10^20 and set

    S = 12 n²,      v = (1 + 3/(128 S²))/n,      e = (3/5, ±4/5).

In particular S ≥ 10^40. The centre-frame kinetic energy is 3/2 + 2v²/3.
Each distance is unchanged by the sign choice, so the total energies
are the same. The outer angular momentum is zero and the total angular
momentum is 3/2. Both starts satisfy 6 ≤ S v² ≤ 24 and E < −13/10.
Note 16's safety check applies for d = 1/1000. Rotating the initial
outer ray does not affect its bounds.

**The plus sign gives a return to S and the minus sign gives escape.**
The planar mean of note 18 is identical for both. In units K/S it leaves
only

    S v²/12 − 1 − 3/(64 S²) = 9/(16384 S⁴).

The next term in the corrected energy will be ∓(81/800) v/S³. To use
its sign we have to improve the error bound of note 18.

## 2. Uniform estimates for this initially circular binary

Use the notation and the bounds of note 18, including K = 6, κ = 4,
ν = 3/16 and A = 3. Follow an unresolved outward ascent starting at S.
In particular

    r ≤ 6,     |V| ≤ 8/√R,    |V'| ≤ 12/R²,    ∫ dt/R² ≤ 2/√S,
    |Q| ≤ 2/R³,     |Q'| ≤ 300/R^(9/2),    |Q''| ≤ 10000/R⁶.

In the estimates below put l = S^(−3/2). Since δ ≤ 27/R³ in section 3
of note 18, integrating the bound for c' gives |c| ≤ 2000 l.
There is a stronger estimate on a than one gets by integrating |a'|.

Indeed |B(t)−B(0)| ≤ 10^5/S³ by integrating
B' = Q':qq + V·ρ with the bounds of note 18. The two contributions are
at most 300·36·2/S³ and 8·1200·Kν·27·2/S⁴. The total energy is

    E = (3/4) ε + (4/3)(B − Ψ),

where Ψ is K times the weighted mean of the two outer inverse distances
minus K/R. Its magnitude is at most 1000/R³ by Taylor expansion with
Hessian norm ≤ 2/(3R/4)³ and vanishing first moment. Thus
|ε(t)−ε(0)| ≤ 3·10^5/S³ and |a−1| ≤ 5·10^5/S³ since ε = −2/a and a ≤ 3.

In the plane one has the exact matrix identity

    M = (a²−|c|²) Id/2 + 5cc/2.

For example, in the orthonormal frame along and perpendicular to q,
write u = (p,w). The columns X,Z have coordinates
(a−ar p²/κ, −ar p w/κ) and r√(a/κ)(p,w).
Multiplying gives XX+ZZ = (a²−|c|²) Id + cc, using
p²+w² = κ(2/r−1/a). This proves the identity even at zero eccentricity.
With M₀ = Id/2, in the sum of singular values norm it gives

    |M−M₀| ≤ 2·10^7/S³.

The radial relation |r−a| ≤ |c| follows from |Z|² = 2ar−r² and
|q × u|² ≤ r²|u|². Hence |r−1| ≤ 3000 l, |u| ≤ 3 and
|q''+4q| ≤ 10^6 l, by the tidal acceleration estimate of note 18.
Also |h|, |g| ≤ 4000 l by h²+g² = |c|²/a².

Two useful bounds on the primitive in note 18 are

    |W₁ + qu/8| ≤ 10^8 l,       |D₁| = |W₁'−(qq−M)| ≤ 3·10^5/R³.

For the first, |X−q| ≤ 2000 l, |Z−u/2| ≤ 10^4 l and
|a^(3/2)−1| ≤ 10^6 l². In P the term −XZ/2 then differs from −qu/4
by at most 4·10^4 l. Each remaining term contains c, h or g. Using
|X|, |Z| ≤ 3 and |M| ≤ 27 their total is at most 10^6 l. Multiply
by a^(3/2)/2. For the second bound use 420·3^(7/2)·27/2 < 3·10^5.

## 3. Removing two oscillating terms

For clarity, a product of vectors of any degree denotes a symmetrized
tensor. Contractions are bounded termwise by the product of vector norms
and the multilinear operator norm. Define the third order tensor

    C = (K/6) [α β³ − β α³] ∇³(1/R),       α = 1/4,   β = 3/4.

Here α weights the offset +βq and β weights −αq in the two inverse
distances. Expanding the outer acceleration one order further gives

    B' = Q':qq + C':qqq + V·ρ₄,
    |ρ₄| ≤ 10^7/R⁶,     |C'| ≤ 2000/R^(11/2),     |C''| ≤ 3·10^5/R⁷.

The fifth derivative of 1/R has norm ≤ 3000/R⁶. Differentiating the
fourth derivative in note 17 gives absolute coefficient sum
945 + 10·105 + 15·15 < 3000. Thus the Taylor cost is bounded by
6·6⁴·3000/[24(3/4)⁶] = 16384000/3 < 10^7. For C' and C'' use 204·8 and
3000·8²+204·12 respectively. We also need

    |Q'''| ≤ 10^7/R⁷.

Indeed |V''| ≤ 400/R³ by differentiating the two accelerations,
using |u| ≤ 3 and |V| ≤ 8/√R. The third time derivative of the Hessian
costs at most 3000·8³ + 3·204·8·12 + 24·400 in units R^−7,
since R ≥ 1 and Kν/2 < 1.

Set

    J₂ = B − Q:M₀ − Q':W₁.

The derivative is exactly

    J₂' = Q':(M−M₀) − Q':D₁ − Q'':W₁ + C':qqq + V·ρ₄.

For the third term replace W₁ by −(qq)'/16 and integrate by parts.
In particular the new endpoint is Q'':qq/16, since

    ∫ Q'':(qq)' dt = [Q'':qq] − ∫ Q''':qq dt.

The earlier endpoint Q':W₁ is already included in J₂. For the fourth
term use the primitive

    N = −qqu/4 − uuu/24,         |N| ≤ 30,      |N'−qqq| ≤ 2·10^7 l.

This follows by substituting u' = −4q + (q''+4q). The quu terms cancel,
and the error coefficient is at most 6²/4 + 3²/8.

Here is an error budget on any prefix. In the integral of R^−p use
2 S^(3/2−p) for p ≥ 2.

| Contribution | Absolute bound |
| --- | --- |
| Q' with M−M₀ | 2·300·2·10^7/S⁶ |
| Q' with D₁ | 2·300·3·10^5/S⁶ |
| Error replacing W₁ | 2·10^4·10^8/S⁶ |
| Endpoints and integral after replacing W₁ | (2·10^4/S⁶ + 2·10^7/S^(11/2))·36/16 |
| Error replacing qqq by N' | 2·2000·2·10^7/S^(11/2) |
| Endpoints and integral after replacing qqq | (2·2000 + 2·3·10^5)·30/S^(11/2) |
| Remaining Taylor error | 2·8·10^7/S⁵ |

In particular |J₂(t)−J₂(0)| ≤ 10^15/S⁵.

## 4. The sign

At a turn J₂ is negative, at the fast threshold it is positive and on
an endless unresolved ascent it tends to zero. Indeed the extra terms
beside B have magnitude at most 2/R³ + 300·10·3^(7/2)/(2R^(9/2)),
much smaller than K/(2R). These are the same alternatives as in note 18.

Initially W₁ = −XZ/4 where X and Z are the two coordinate unit vectors,
and Q' = −3v Q/S. Hence

    S J₂(0)/K = 9/(16384 S⁴) − (9ν/8) e_x e_y v/S³
               = 9/(16384 S⁴) ∓ (81/800) v/S³.

The tuning error 9/(16384 S⁴) and the drift in these units, at most
10^15/S⁴, are each below v/(100 S³), since S v ≥ √S ≥ 10^20.
This proves the two strict outcomes in section 1.

The estimates in sections 2–4 use just S ≥ 10^40, a planar unit e and
6 ≤ S v² ≤ 24 with v positive. The special choices enter only the last
sign comparison. [planar_phase](../b_shot_orbit.py) evaluates that
comparison with exact fractions. [The tests](../../tests/test_b_phase_sign.py)
use n = 10^20 and also check a case inside the error interval.

## 5. Arbitrarily high finite order on an exterior leg

There is a general reason to expect smaller errors by keeping more terms.
Here is a finite construction. It uses the full elliptic Kepler flow,
including circular orbits. It gives no estimate uniform in the order.

Fix the masses and a compact family of elliptic inner states whose energies
are bounded away from zero and whose angular momenta are bounded away
from zero. Work on unresolved legs as in note 18 that stay in this
family. Enlarge the family by all the inner Kepler orbits through it
and take an open neighbourhood of those orbits. This is possible by the
polar equation and period in note 16. Take |V| ≤ C/√R for a fixed C.

For every integer m ≥ 9 there is a corrected outer specific energy J_m
such that

    J_m = B − Q:M + O(R^−4),       dJ_m/dt = O(R^(−m/2)),
    |J_m(t)−J_m(0)| ≤ C_m S^(−(m−3)/2).

Here J_m denotes the higher-order construction, separate from J₂ in
section 3. Constants may depend on m, the compact family and the masses.
The last estimate follows immediately from the derivative bound and
the integral of 1/R². It also holds in reverse time, and therefore with
twice the constant across a whole exterior trip.

### A finite algebra of functions

Use canonical Jacobi momenta, the velocities times their respective
reduced masses. Write f for the outer reduced mass. The Hamiltonian is

    H = Hᵢ + f B + U,        U = −f Q:qq + O(R^−4),

where Hᵢ is the Kepler energy of the pair including its reduced mass.
The expansion is the two-offset Taylor expansion of note 18. For the
following calculation let s = R^−1/2. Say a function has order j if
it is s^j times a smooth function of s, e, V/s and the inner state
up to s = 0. Only nonnegative orders are needed. The inverse distances
have this form since their scaled denominators are |e + s² offset|
near one. In particular B has order 2 and U has order 6.

An inner derivative preserves order. An outer momentum derivative loses
at most one power and an outer position derivative gains two. Indeed
the derivatives in Y of s, e, V/s have respective orders 3, 2, 2.
Consequently the inner Poisson bracket of orders i,j has order at least
i+j and the outer part at least i+j+1. Thus functions of order ≥ m
can be discarded in brackets as well as products. This is just keeping
a finite Taylor polynomial in s with smooth coefficients and working
modulo terms of order m. All identities obtained this way have smooth
remainders of order m on the stated compact sets.

### Removing the fast phase

Use the convention that the time derivative of F is {F,H}. Suppose
the transformed Hamiltonian so far is

    Hᵢ + f B + Z + D,

where Z has order ≥ 6, {Z,Hᵢ} = 0, and D has order j ≥ 6. Initially
Z = 0 and D = U. Average D over one inner Kepler period with all
outer data frozen. Denote the result by ⟨D⟩. If Φ_t is that Kepler
flow and T the period, set

    χ = (1/T) ∫₀ᵀ t [D(Φ_t)−⟨D⟩] dt.

Both averaging and this integral preserve order and smoothness. This
follows by rescaling to [0,1] and using the smooth period and the smooth
flow on the enlarged compact family. Since T is invariant along the flow,
integration by parts gives {χ,Hᵢ} = D−⟨D⟩.

Put L F = {F,χ}. It raises order by at least j. Hence exp(L) and
exp(−L) are **finite sums modulo order m**. They are inverse and preserve
the bracket. Indeed Jacobi gives the derivation rule for L on a bracket,
so expanding L^k by the binomial rule gives the bracket of the two
exponentials after division by k! and summation. Jacobi here follows
by expanding the canonical bracket with constant skew matrix, where
terms with symmetric second derivatives cancel in the cyclic sum.

Apply exp(L) to the current Hamiltonian. The first bracket with Hᵢ
cancels D−⟨D⟩. The bracket with f B has order ≥ j+3 since only the
outer part acts. The bracket with Z has order ≥ j+6, and the bracket
with D and all higher terms have order ≥ 2j. Thus replace Z by
Z+⟨D⟩ and increase j by at least three. After finitely many steps the
composite transformation P satisfies

    {Hᵢ, P H} = 0 modulo order m.

Therefore I_m = P^−1 Hᵢ commutes with H modulo order m. Use any smooth
representative of the finite expression and set J_m = (H−I_m)/f.
The discarded part has bracket of order ≥ m with H, which proves the
derivative bound for the actual motion.

To check the leading term, apply P^−1 to f B + Z in the transformed
Hamiltonian. Its first correction to f B has order ≥ 9, and the first
one to Z has order ≥ 12. Modulo order 8 we have Z = −f Q:M from
the first average, by the primitive in note 18. This proves the claimed
expansion.

## 6. What is still missing

At a critical crossing that tends to infinity with zero speed, J_m
tends to zero on the leg. Thus the initial |J_m| must be at most
C_m S^(−(m−3)/2). This places a condition of every finite order on
such crossings. Increasing m at fixed S does not imply convergence.
There is also no bound here on the change of J_m from re-entry to the
next outward crossing. That interval can involve a close encounter and
a change of pair. The opposite signs in section 1 show how much information
would be lost by discarding the phase on each passage. Controlling
successive passages for every exact start is still open.
