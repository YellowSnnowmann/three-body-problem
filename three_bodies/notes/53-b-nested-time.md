# 53. Exponentially many safe returns for nested planar triples

Consider a binary of size one and a third body travelling
on the scale S. For all sufficiently large S we can control
the binary through time

    exp(κ S^(3/2))

in **both time directions**, for some κ > 0 independent of S.
Throughout this time the nearest pair stays the same. Its gap
has a lower bound close to the pericentre distance of the
initial Kepler ellipse. With a noncircular outer ellipse this gives
exponentially many returns and a uniform margin on that interval.
There are rational examples with **positive Φ at every outward
crossing of S1** during this time, and others with negative Φ.

This is a proposed hand argument using the analytic averaging
of [note 52](52-b-averaging.md). I read its sections 1 to 3
and 6, the Jacobi and Kepler arguments in
[notes 37](37-b-transit.md) and
[50](50-b-inner-phase.md), the averaging budget in
[b_averaging](../b_averaging.py) and the definitions of S1
and Φ in [fact_what_is_left](../fact_what_is_left.totum.py)
and [b_anypair](../b_anypair.totum.py). No external paper is used.
[b_nested_time](../b_nested_time.totum.py) checks scalar
identities and the final absorption inequality with its
hypotheses. The Hamiltonian reduction, analytic domains, joins
to the two averaging steps, orbital integrals, uniform bounds
and continuation are by hand. The constants and the threshold
in S are existential. No floating point result is used.

## 1. The precise range of starts

Use G = 1 and **any fixed positive masses** m₁, m₂, c. Put

    m = m₁+m₂,     K = m+c,     n = m₁m₂/m,     f = mc/K,
    α = m₁/m,      γ = m₂/m,    ν = αγ.

Use q from body 1 to body 2 and Y from their centre to body 3.
Write u = q′ and V = Y′. Take all motion in a fixed plane,
in the centre frame. With ε = S^(−1/2) set

    Y = S ξ,     V = ε ζ,     r = |q|,     ρ = |ξ|.
    I = |u|²/2 − m/r,        J = |ζ|²/2 − K/ρ,
    h = q ∧ u,               k = ξ ∧ ζ.

Wedges denote signed area. Assume I,J negative and let

    a = −m/(2I),      b = −K/(2J),
    e² = 1−h²/(ma),   E² = 1−k²/(Kb).

Here E denotes the **outer eccentricity**. The outer semimajor
axis in physical units is S b. These quantities are computed
from the state at the indicated time. At time zero require
a,b in fixed compact subintervals of (0,∞) and |h|,|k| above
fixed positive lower bounds. Allow either orientation and
either ellipse to be circular. There is no restriction on
the phases or on resonances of the two Kepler periods.

Write Δ for the change from time zero. Uniformly for these
starts, up to the stated time,

    |Δa| = O(S⁻³),     |Δb| = O(S⁻²),
    |Δh| + |Δ(e²)| = O(S⁻¹),
    |Δk| + |Δ(E²)| = O(S^(−3/2)).                                  (1)

When m₁ = m₂ the last two lines improve to O(S^(−3/2))
and O(S⁻²) respectively. These are bounds on the actual
motion. In particular r stays between two positive constants
and both outer distances stay between positive multiples of S.
Any fixed hit threshold strictly below the initial inner
pericentre a₀(1−e₀) by a uniform amount is safe. The bound on
r follows from r ≥ a(1−e) even when the ellipse changes. At
any instant this inequality and its upper counterpart follow
by substituting |u|² ≥ h²/r² in the formula for I.

The total energy H is negative. At **every** time in the
interval the inner energy margin satisfies

    nI − H = fK/(2S b₀) + O(S⁻³).                                   (2)

Section 5 counts actual turns above a distant section. Section
6 specializes to S1. Section 7 gives exact starts with unequal
masses.

## 2. Applying the averaging result twice

The centre frame positions are

    −γq − cY/K,     αq − cY/K,     mY/K.

Expanding the mass form in two components gives the kinetic
splitting and the total angular momentum n h + f k/ε.
The canonical one-form is n u·dq + (f/ε) ζ·dξ. Thus in
coordinates (q,n u) and (ξ,f ζ) the Poisson bracket on the
second pair carries weight ε. The Hamiltonian is

    H = nI + ε² fJ + D,
    D = −ε² fK [α/|ξ+γ ε²q| + γ/|ξ−α ε²q| − 1/ρ].                  (3)

Enlarge the initial ranges by halving the positive lower
bounds and doubling the upper bounds. The corresponding set
of states is compact and invariant under the two independent
Kepler motions and simultaneous rotations. Indeed the radius
bounds above keep the distances from zero since a,b are
bounded and |h|,|k| stay positive. The energy formulas then
bound both speeds. There is room for a further enlargement
by fixed factors.

All functions in (3) are analytic on fixed complex
neighbourhoods of these real sets for small ε. Take the
branches of the lengths continued from positive values.
Both squared outer gaps in scaled units remain near positive
values, even on these neighbourhoods. The linear displacement
term in (3) cancels. On a smaller fixed neighbourhood the
function D and its Hamiltonian field are O(ε⁶), by the Taylor
expansion and differentiation there.

The two Kepler circles are generated in the weighted bracket
by n√(ma) and f√(Kb)/ε. For example the derivative of the
first action with respect to nI is √(a³/m), the Kepler period
divided by 2π. The second action cancels the outer bracket
weight in the same way. The period formula follows from the
ellipse area and constant area rate |h|/2 or |k|/2 in
unscaled Kepler time. The circles extend through circular
states without any choice of pericentre. Their fields have
uniform analytic bounds because the 1/ε cancels. Their real
orbits on the enlarged compact set stay in that set. Thus
their flows over a full period exist on a fixed complex
neighbourhood, by analytic dependence and compactness.
The two fields commute. The frequencies √(m/a³), √(K/b³)
are bounded away from zero.

Use the estimate of sections 2 and 3 of note 52 twice,
as in its section 6.
There the orbital examples set K = 1. Here the fixed factor
K in the potential and in the outer frequency changes only
the uniform bounds in that estimate. In the first pass the slow
Hamiltonian ε² fJ has field O(ε³). The inner averaging
change moves points by O(ε⁶). In the second pass divide
by ε³ and set aside the commuting inner term nI. The outer
Hamiltonian fJ/ε then generates motion at frequency √(K/b³).
The perturbation left to average is O(ε³) in these units.
The second change moves points by O(ε³) and preserves I
exactly. Indeed the outer average and generator commute with
the inner action on every step since the two circles commute.
Both changes preserve the total angular momentum.
Write physical states as images of transformed ones. On
fixed smaller domains, still containing the trial range, the
result in original time has the form

    H̃ = nI + ε² fJ + Z + R,
    {I,Z} = {J,Z} = 0,
    Z = ⟨⟨D⟩ᵢ⟩ₒ + O(ε⁹),
    |R| + |X_R| ≤ C ε⁶ exp(−λ/ε³)                                  (4)

for some λ > 0. The brackets in the mean are independent
uniform averages over the two Kepler circles. In the second
pass keep the first exponential remainder separate and just
pull it back at the end. The map, its derivative and inverse
derivative are uniformly bounded on smaller domains by note 52.
This keeps the first exponential estimate, possibly decreasing
λ. The second mean error in divided units is O(ε⁶), hence
O(ε⁹) on multiplying back. X_R is the weighted Hamiltonian
field. In particular, on passing back
to the physical state I changes by only O(ε⁶) and any
smooth element on the compact set by at most O(ε³).
The inverse maps exist on a neighbourhood of all initial
states by the reserve in the enlarged ranges.

## 3. Why the leading mean controls the binary

Let d = ξ/ρ. The first nonzero term of D is

    −ε⁶ fKν [3(d·q)²−r²]/(2ρ³).                                    (5)

Indeed the quadratic weighted coefficient of the two offsets
is αγ²+γα² = ν. The cubic one is αγ(γ−α), so the error is
O(ε⁸) in general and O(ε¹⁰) when the pair masses agree.

For fixed q take outer true anomaly θ in the direction of
motion, measured from a pericentre. The polar equation and
area law in outer Kepler time give

    1/ρ = (K/k²)(1+E cos θ),        dt = ρ² dθ/|k|.

For instance the Kepler eccentricity vector is
ζ × (ξ × ζ)/K − d, using three-dimensional coordinates for
cross products. It is constant along that Kepler motion by
differentiation, has length E and dot product k²/(Kρ)−1
with d. For E = 0 choose any polar axis.

After cancellation of ρ², the integral in (5) uses the weight
1+E cos θ. Average (1+E cos θ)[3(d·q)²−r²]/2 over four
equally spaced directions starting at any θ.
Opposite directions remove the cosine. Perpendicular ones
give the sum of squares r² since q lies **in the same plane**.
Thus the average is r²/4. Integrating these four translates
over θ leaves the original integral unchanged. Dividing by
the period 2π√(b³/K), the average of the fraction in (5) is

    r² K^(3/2) / (4 b^(3/2) |k|³).

In the inner eccentric anomaly η the radius is a(1−e cos η)
and the time weight is 1−e cos η. The mean of
(1−e cos η)³ is 1+3e²/2, again by four quarter turns.
Consequently

    Z/ε⁶ = −f K^(5/2) ν G(a,h) / (4 b^(3/2) |k|³) + O(εᵖ),
    G(a,h) = a²(1+3e²/2) = (5a²−3a h²/m)/2,                       (6)
    p = 2 in general,     p = 3 if m₁ = m₂.

The last exponent includes the O(ε⁹) averaging error.
In space the four directions would instead give
3|q_parallel|²/4 − r²/2, with q_parallel the projection onto
the outer plane. The formula for G in (6) would then be
unavailable.

## 4. No exit before the exponential time

Work first in the transformed variables, up to first exit
from the enlarged ranges. Choose 0 < κ < λ. By (4) the rates
of I and J are bounded by a fixed multiple of |X_R|. Thus
on |t| ≤ exp(κ/ε³) their changes are smaller than every
fixed power of ε for sufficiently small ε. The same holds
for a,b. Conservation of H̃ and the bound on R imply this
also for ΔZ/ε⁶. Therefore (6) gives

    |ΔG| ≤ C (εᵖ + |Δk|).

Indeed b, |k| and their reciprocals remain bounded on the
trial range, and the prefactor is nonzero. Use the identity

    2ΔG = Δa [5(a+a₀)−3h₀²/m] − 3a(h+h₀) Δh/m.

The inner spin h keeps its sign on the trial range by
continuity. Thus |h+h₀| has a fixed positive lower bound,
and

    |Δh| ≤ C₁ εᵖ + C₂ |Δk|.

By exact angular momentum conservation, Δk = −ε(n/f)Δh.
For small ε the coefficient of |Δh| on the right is at
most one half. Hence |Δh| ≤ 2C₁ εᵖ and |Δk| = O(ε^(p+1)).
This step uses the two different scales in the angular
momentum. Controlling only the two Kepler energies would
leave the inner spin free to approach zero.

The transformed initial state lies a fixed positive distance
inside the trial limits by the change of variables. None of
these limits can be reached while the bounds hold, for small
enough ε. Smooth continuation on the compact set gives the
whole interval in both directions.

Return now to the physical state. We have Δa = O(ε⁶)
because the second map preserves I. Also Δh = O(εᵖ)
by the O(ε³) displacement. Apply total angular momentum
conservation directly in the physical state to get
Δk = O(ε^(p+1)) there. From (3) and D = O(ε⁶) we have
ε² f ΔJ = O(ε⁶), so Δb = O(ε⁴). This proves (1) by the
eccentricity formulas. Substitution in (3) gives (2).
All size and gap bounds now follow, including for initially
circular ellipses by continuity of the square root.

## 5. Counting turns

Require in addition E₀ bounded below by a positive constant.
This condition is used only to count turns. Take a section
R = S σ with R = |Y|, and

    b₀(1−E₀) < σ < b₀(1+E₀)

with fixed positive slack on both sides. In the physical
motion consider

    g = √(K/b),      x = 1−ρ/b,      z = (ξ·ζ)g/K.

Then x²+z² = E² as in note 50. The equations from (3) are

    ξ′ = ε³ ζ,      ζ′ = −ε³ K ξ/ρ³ + O(ε⁷).

In the second equation the error uses one factor ε from the
outer bracket. The unperturbed part gives

    (x′,z′) = ε³(g/ρ)(−z,x) + O(ε⁷).

The error follows by smoothness on the compact set. By (1),
E stays bounded away from zero. Therefore the lifted argument
of x+iz increases at rate at least c₁ ε³ for some c₁ > 0.
The sign of ρ′ is the sign of z. Each full cycle from angle
zero to the next angle 2π has one strict maximum at angle π.
At its two ends ρ = b(1−E), and at its maximum ρ = b(1+E).
These straddle σ by (1). Hence each cycle contributes one
outward crossing, one turn above the section and one inward
crossing, with no change of pair.

Even counting only positive time, for any 0 < κ′ < κ there
are at least exp(κ′ S^(3/2)) such full excursions for large S.
Indeed the angle advances by at least c₁ ε³ exp(κ/ε³), losing
at most two partial cycles. All the margins obey (2).

## 6. Both signs at the section of Leaf B

Use a fixed distance floor d below the initial pericentre by
a uniform amount. Write P for the sum of pair mass products,
L for total angular momentum and l = 2P/|H| for the pair
distance bound of fact_what_is_left. For body 3 as the far
body, the definitions there give

    C = 6K l + (2L² + 4n l² P/d)/f²,         S1 = max(8l,2C/K),
    Φ = (R′)²/2 − K/R + C/(2R²).

Here l = O(1) since H is bounded away from zero. As
L = n h₀ + f k₀ √S, we have

    C/S = 2 k₀² + O(ε),     S1/S = 4 k₀²/K + O(ε).

Suppose E₀ > 3/4 with uniform slack. Then 4 k₀²/K =
4 b₀(1−E₀²) lies strictly between b₀(1−E₀) and b₀(1+E₀)
with uniform slack. The lower bound on |k₀| keeps E₀ away
from one. Section 5 therefore applies to σ = S1/S.

At the crossings |Y ∧ V|² = S k². Put W = C/S. For large
S we have σ = 2W/K. Thus

    S Φ = J + (W − k²)/(2σ²)
        = J + K²/(32k²) [1 − (W−2k²)²/W²]
        = (K/b₀) [−1/2 + 1/(32(1−E₀²))]
          − ε² K² n² h₀²/(8 f² k₀⁴) + O(ε³).                       (7)

Indeed W = 2k₀² + 4ε(n/f)k₀h₀ + O(ε²), while
k = k₀ + O(ε³) and J = −K/(2b₀) + O(ε⁴) by (1).

This holds uniformly over the exponentially many excursions.
For E₀² < 15/16 by a fixed amount, −Φ has a positive lower
bound proportional to 1/S. At equality the negative second
term settles the sign. There −Φ has a positive lower bound
proportional to 1/S² since |h₀| is bounded below. For
E₀² > 15/16 by a fixed amount, Φ is **positive** at each
outward crossing. At the maximum on each complete excursion
Φ is negative since R ≥ 2C/K and R′ = 0. In every case
the physical outer Kepler energy
J/S stays negative and the pair margin obeys (2). Thus the
negative sign in the sufficient test of b_anypair is not
necessary even for long finite chains of safe S1 returns.
[Note 58](58-b-velocity-curve.md) extends the positive case
to infinite chains for real starts. Its infinite test has
not been verified on any particular rational parameter.

## 7. Rational examples

Take masses 1/6, 1/2, 1/3, and S = N² for positive integers N.
Use either sign in

    q = (1,0),    u = (0,4/5),    ξ = (0,1),    ζ = (±4/5,0).

The formula for the positions in section 2 and its velocity
version give rational data. The inner and scaled outer
semimajor axes are 25/26 and 25/34. The eccentricities are
1/25 and 9/25. The inner pericentre is 12/13, and the scaled
outer turning radii are 8/17 and 1. Take σ = 3/4.

For all sufficiently large N, for at least exp(κ N³) time
units, **every** gap stays above 9/10. At each turn the
margin is 34/(225 N²) + O(N⁻⁶). There are at least
exp(κ′ N³) complete trips across this section in that time.

For S1 take d = 1/1000 and change only ζ to (±v,0), with
v in the table. Here k₀² = v², b₀ = 1/(2−v²), E₀ = 1−v².
The limits as N grows follow from (7).

| v | Scaled turning radii at launch | Limit of S1/S | Limit of S Φ at crossings |
| --- | --- | --- | --- |
| 2/5 | 2/23 and 1 | 16/25 | −23/25 + 25/128 |
| 1/10 | 1/199 and 1 | 1/25 | 213/100 |

Again every gap stays above 9/10 for the stated exponential
time. On the first row −Φ exceeds 7/(10S) on all the
crossings for sufficiently large N. On the second Φ exceeds
2/S. These results give neither a cutoff N for a finite
computation nor an infinite-time invariant set at any fixed N.

~~~sh
uv run totum --evidence three_bodies/b_nested_time.totum.py
uv run pytest tests/test_b_nested_time.py
~~~
