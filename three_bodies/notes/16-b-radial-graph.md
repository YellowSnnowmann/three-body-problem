# 16. One critical outward speed

[Note 15](15-b-excursion.md) locates a necessary energy interval for an
unbounded sequence of returns. Here is a way to replace that interval by
a **single critical speed**, on every sufficiently distant section. There
is also a bound on how long two different speeds can both be undecided.
It uses the response of the near pair to the third body.

This is a hand proof with scalar steps checked in totum. It needs review.
It gives a computable comparison value at one crossing. The uniform gap
over all later crossings in section 6 is still open.

## 1. Claim and scope

Fix positive masses. Use units in which K = GM = 1 until section 7.
Use Jacobi coordinates. The inner position and velocity are y = (q,u),
the outer position and velocity are Y,V, and r = |q|, R = |Y|.
Write n and f for the two reduced masses. Fix

* a compact family of inner states with negative Kepler energy bounded
  away from zero and inner angular momentum bounded away from zero,
* the outer direction e, a unit vector, and a vector b perpendicular to e
  in any bounded set.

At R = S take Y = S e and V = v e + b/S. Vary only v over [0,3/√S].
In particular **the total energy can vary**. The results hold uniformly
for sufficiently large S, with S fixed during each comparison.

There is exactly one speed v* for which R tends to infinity with speed
tending to zero. Below it the outer body turns and re-enters. Above it
the outer body escapes with speed to spare. At zero speed it immediately
falls inward. These statements concern the first outward leg. The
critical speed is continuous in the other data on this family. It can be
bracketed to arbitrary precision given computable data and the section
hypotheses. It need not be rational.

Call an ascent unresolved up to t if throughout [0,t] it has

    R' ≥ 0,     R'² ≤ 4/R.

For two such shots with initial speed difference w0 > 0,

    t ≥ S^(3/2)/3    implies    w0³ t ≤ 288.                 (1)

Consequently any single shot at distance at least g > 0 in radial speed
from v* has turned or proved fast escape by any time greater than

    max(S^(3/2)/3, 288/g³).

The constants here are conservative. In particular we do not assert
uniqueness at the small radii in the saved integrations.

## 2. Uniform bounds outside the section

Write κ = G(m1+m2) and ε(y) = |u|²/2 − κ/r. For large S the total
energy stays uniformly negative since the outer terms are O(1/S).
The total spin is bounded since the outer spin is f e × b.
Take a common positive lower bound W on −E. The size a and the specific
outer angular momentum bound H of note 15 can be held fixed as S grows.
The safety inequality there holds with some fixed small d > 0, since
the starting spin has a positive lower bound and the loss is O(S^−3/2).
In fact the pair spin stays bounded away from zero. It follows that y
stays in a fixed compact subset of the nonradial elliptic Kepler states
while outside. In particular ε ≤ −W/(2n). By note 15,

    −2/R² ≤ R'' ≤ −1/(2R²),      |Y × V| ≤ H,      r ≤ a.

The two open outcomes are a strict turn and a time on ascent with
R'² > 4/R. The latter gives escape by monotonicity of R'² − 4/R.
The former has strictly negative acceleration at the turn. Both are
witnessed in finite time and persist under small changes by continuous
dependence. A turn near the initial endpoint is also guaranteed by
R'² < 1/R on ascent, using the upper acceleration bound. For any other
outcome R increases forever, hence is unbounded by strict concavity with
the displayed bound. Since R'² ≤ 4/R and the transverse speed is ≤ H/R,
the limiting outer velocity is zero. Such a shot exists by connectedness.
On it R'² ≥ 1/R as well.

For every unresolved ascent, up to any time t on it,

    ∫₀ᵗ ds/R² ≤ 2(R'(0) − R'(t)) ≤ 4/√S,
    R(t)^(3/2) ≤ S^(3/2) + 3t.

The direction of Y changes by at most 4H/√S. Increase S so that
4H/√S + a/S ≤ 1/512. Each outer-to-end vector, oriented from the
pair to the third body, differs from R e by at most R/512. This
also holds on a straight interpolation between two shots with R replaced
by the corresponding linear interpolation of radii. Unit directions
are within 1/256 of e by the reverse triangle inequality.

## 3. A bound on the response of the pair

Compare shots 1 and 2 from the same data with speed difference w0 > 0.
Use Δ for second minus first. Resolve ΔY = z e + p, p perpendicular
to e, and write w = z'. Initially z = 0, w = w0, p = p' = 0.
Work first on any common unresolved prefix on which

    w ≥ w0/2,        |p'| ≤ w/4.                              (2)

Then z is increasing, w0 t ≤ 2z, |p| ≤ z/4, |ΔY| ≤ 5z/4,
|ΔV| ≤ 5w/4. Set m = min(R1,R2), so ∫₀ᵗ ds/m² ≤ 8/√S.

**Keep track of a whole Kepler period.** Let F(y) be the unforced
inner Kepler field and Φ(θ,y) its flow for a fraction θ of the orbit's
period. The frequency in cycles per unit time is
ω(ε) = (−2ε)^(3/2)/(2πκ). For completeness, the angular momentum
per unit mass h and the constant eccentricity vector
u × (q × u)/κ − q/r give the polar equation
r = h²/[κ(1 + eccentricity · radial unit vector)], with h here the
magnitude. This follows by taking a dot product and differentiating
the vector. The ellipse has semimajor axis −κ/(2ε) and semilatus
rectum h²/κ. Divide its area by the areal speed h/2 to get 1/ω.
This also works on a circle.

Φ is periodic in θ, including its y derivatives. On the compact set
above, choose B ≥ 1 bounding the following in Euclidean norms for
0 ≤ θ ≤ 1.

* |ω'| on the interval of inner energies and |∂θΦ|.
* The norm of the state differential DΦ and its Lipschitz constant in y.

These bounds exist. Nearby elliptic states stay in a common compact
region away from collision for a period by the same polar equation.
The field and its first two derivatives are bounded there. Differentiating
the flow equation gives the first variation J' = DF J and the second
variation U' = DF U + D²F[J,J]. Integrating these linear bounds over
the bounded period, and differentiating the period as well, bounds both
derivatives. For distant pairs of arguments use twice the first derivative
bound divided by the neighbourhood radius. No angle chart on the set of
ellipses is needed.

Write y' = F(y) + (0,T), where T is the differential acceleration from
the third body. Set U_i(θ,t) = Φ(θ,y_i(t)). The flow composition rule gives

    ∂t U_i = ω_i ∂θ U_i + DΦ(θ,y_i)(0,T_i).

Compare along θ' = −ω₁. The difference of the drift terms is exactly
(ω₂−ω₁) ∂θ U₂. This is why a fast phase does not cause an exponential
factor in time. Take the supremum of |ΔU| over angles, called d(t),
and the running maximum D(t). The angles include zero, so |Δy| ≤ d(t).

**Use the total energy to control frequency.** In these units the outer
potential magnitude divided by f is a mass-weighted mean of inverse
distances. Its difference is at most 4(5z/4+d)/m² by section 2.
Both shots are unresolved even at time zero, so v₁ and v₂ are at most
2/√S. Their transverse velocities coincide initially, giving an initial
total energy difference divided by f of (v₁+v₂)w0/2 ≤ 2w0/√S.
On this prefix |V| ≤ 2/√S + H/S ≤ 3/√S, so the kinetic difference divided by
f is ≤ 15w/(4√S). With J = max(1,f/n), this gives

    |Δε| ≤ 5J [(w0+w)/√S + (z+d)/m²].

Also |T| ≤ 8/m² and |ΔT| ≤ 40(z+d)/m². Indeed the derivative of
X/|X|³ has norm 2/|X|³. On the interpolating segments the length is
at least m/2. Each end moves by at most 5z/4+d between shots. Sum
the two estimates and use m ≥ 1. The third body's mass times G is ≤ 1.

Along the moving angle, the norm of the difference derivative is at most

    B² |Δε| + B d |T₁| + B |ΔT|
      ≤ C [(w0+w)/√S + (z+d)/m²],         C = 64 J B².

Integrate from identical initial data. Taking the supremum costs no
factor since the angle translation covers the entire circle. Thus

    D(t) ≤ C [3z(t) + 8(z(t)+D(t))]/√S.

For √S ≥ 20000 C this implies **D(t) ≤ z(t)/1000**. This last
inequality is the only conclusion needed from the inner dynamics.

## 4. Why two unresolved outward speeds separate

The outer acceleration is the mass-weighted mean of −X/|X|³ for the
two vectors X from the ends of the pair. Its derivative at X with
unit direction l is (3 l lᵀ − I)/|X|³. Integrate on the straight
segments between corresponding vectors of the two shots. Write β > 0
for the weighted mean of the integrals of |X|^−3.

Replacing l by e costs at most 6/256 in matrix norm before the
|X|^−3 factor. The derivative matrix without that factor has norm 2.
Each offset difference is at most D. Consequently

    |ΔY''/β − (2z e − p)| ≤ (6/256)(5z/4) + 2D ≤ z/16.

In particular z'' ≥ 31βz/16 and |p''| ≤ 5βz/16 ≤ z''/5.
Integration gives w ≥ w0 and |p'| ≤ (w−w0)/5. These improve both
conditions (2) strictly. They hold initially with room, so continuity
extends them throughout the common unresolved prefix.

Now w0 t ≤ z ≤ R₁+R₂ ≤ 2(S^(3/2)+3t)^(2/3). Cubing gives (1).
Two distinct speeds cannot both remain unresolved for ever. The two
open outcomes in section 2 must therefore occupy the two intervals
on either side of the unique remaining speed. The graph is continuous
since any subsequential limit of critical shots cannot have either
open outcome. The argument applies in three spatial dimensions too.

## 5. Computing the critical speed

There is no need to decide whether a trial speed equals v*. Keep one
return and one fast escape as endpoints. Try both trisection points
with increasing budgets. At least one point is off the graph and has
a strict finite witness. Replace the appropriate endpoint and repeat.
Each success reduces the width by a factor of at least 3/2. This computes
v* as a real number given effective initial data and the section promise.
One can enumerate finite rational times and tighten orbit enclosures
until a strict sign holds. On the fast side also certify the positive
radial speed prefix. This is possible on a compact prefix with a strict
positive minimum. A negative speed witnesses a turn even if registered
slightly after the maximum.

An exact rational speed is not automatically distinguishable from a
computable critical speed. In particular the shooting procedure does
not decide equality at an arbitrary rational input.

## 6. The remaining global question

Assume E < 0, NOHIT with fixed d > 0, and no escape with speed to
spare. A section large enough for sections 1 to 4 can be chosen for
each pair, larger than the initial R. Use only outward crossings with
r ≤ a from note 15. Here is why the inner state hypotheses can be
chosen uniformly, even on an orbit not yet known to be bounded.

Under NOHIT, energy gives a common speed bound V for all the relative
motions. The inner energy is ≤ −W/2 on the exterior by note 15.
Choose σ > 0 with 4σ²/n² ≤ κd/4, then a fixed time T with
Tκ/(2a²) > 2V. For S large enough, R ≥ S − VT ≥ S/2 over the next
T units, even if the third body re-enters immediately. Apply the
pair-size argument of note 15 with threshold S/2, so r ≤ a on that
whole interval. The tidal acceleration is uniformly O(S^−3) there
by the force derivative bound. Thus the spin changes by at most σ
and the radial perturbation is at most κ/(4a²) for large S.

If initial inner spin were ≤ σ, the radial equation would give

    r'' ≤ (2σ)²/(n² r³) − κ/r² + κ/(4a²) ≤ −κ/(2a²).

That is impossible for time T with |r'| ≤ V. Thus the initial spin
is uniformly bounded below. The inner states belong to one compact
elliptic family independent of S. The outer angular momentum bound H
makes b bounded as well. Varying the radial speed in the comparison
family may lower the no-hit distance for the comparison shots. Only
a fixed positive separation is needed for them. The original orbit
retains its given d.

For each crossing compute g = v* − R'. A negative value would mean
fast escape. The following alternatives are exhaustive under the
assumptions above, with the infimum of an empty set taken as +∞.

| Crossing gaps across all three choices of pair | Fate |
| --- | --- |
| Some g = 0 | Escape at zero limiting speed |
| All g > 0, inf g = 0 | Unbounded returns |
| inf g > 0 | Bounded |

For the last row, any common positive lower bound gives a deadline by
(1) since the comparison shot at v* stays unresolved forever. The
growth clock bounds the turning radii uniformly. Any arbitrarily large
diameter would force one of these exterior trips by the nearest-pair
argument of note 15. For the middle row take a sequence of gaps tending
to zero. Pass to a fixed pair and a converging subsequence of the
compact crossing data. Continuity of the graph gives a limiting critical
shot. By continuous dependence, a common size bound would hold on
every finite prefix of that shot, a contradiction. Conversely if all
trips return, no crossing is critical. This proves the table.

This reduces the obstruction to the **infimum of positive values of a
computable function along successive crossings**. It does not supply
that infimum from the rational start. The middle passage can change
the inner state, direction and transverse speed, hence the critical
speed itself. No invariant that controls all such changes is proved here.

## 7. An explicit section for unequal masses

Here we give a deliberately large sufficient S for an actual family,
so that the result need not rely on an unspecified compact derivative
bound. Return to **G = 1, K = 6** and the planar start in note 15. Replace
100 by S and vary the physical outward speed v with 6 ≤ S v² ≤ 24.
All estimates in this section use physical time and speeds. We prove
uniqueness for **S ≥ 10^16**. This scale is a proof bound only.

For S ≥ 100 the safety test holds with W = 13/10 and a = 60/13.
Indeed the energy is at most −3/2 + 16/S and the initial pair spin
is 3/2. The dimensionless initial radial speed is at most 2.
[b_shot_bounds](../b_shot_bounds.totum.py) checks the inequalities.
For any unresolved ascent, now defined by 0 ≤ R' ≤ √(24/R),

    ∫ dt/R² ≤ 4/√(6S) < 2/√S,        R^(3/2) ≤ S^(3/2) + 3√6 t.

The outer angular momentum bound H is less than 4. Thus section 2's
direction estimate holds at S ≥ 10^16. In the cone argument β now
includes K. It remains to obtain |Δq| ≤ z/1000 without the abstract B.

### The near-circular inner pair

Write h = q × u for signed planar specific angular momentum and
Ecc = u × (q × u)/4 − q/r for the eccentricity vector, embedding
the plane in space. At the start h = 2 and Ecc = 0. The following
bounds hold throughout each unresolved ascent.

    |h−2| ≤ 1/100,   |Ecc| ≤ 1/100,   9/10 ≤ r ≤ 11/10,    |u| ≤ 3.

Indeed the first two imply the others by the polar equation and the
definition of Ecc. Up to first equality the differential acceleration
T has norm ≤ 6/R³, by integrating the field derivative on the inner
segment of length ≤ 11/10 at distance ≥ R − 11/10. The equations give

    h' = q × T,      Ecc' = (T × h + u × (q × T))/4,

where h denotes the normal vector in a cross product. Each derivative
has norm ≤ 10/R³. Its integrated change is ≤ 20/S^(3/2), excluding
first equality.

For the rest of this section D is the running maximum of
max(|Δq|,|Δu|) and Z = z(t). Retain (2) and m = min(R₁,R₂).
Thus ∫ dt/m² ≤ 4/√S. The two end displacements between shots are
at most 5Z/4 + D. On the interpolating segments the derivative norm
of X/|X|³ is ≤ 3/m³ by section 2. Including the third mass 2,

    |ΔT| ≤ 30(Z+D)/m³,     |Δh'|, |ΔEcc'| ≤ 100(Z+D)/m³.

For example |Δh| ≤ (3+1.1)D and |Δh'| ≤ (6+1.1·30)(Z+D)/m³.
For Ecc' the four products cost at most
(30·2.01 + 6·4.1 + 6·1.1 + 3·39)/4 < 100 in the same units.
It follows that |Δh| and |ΔEcc| are each at most 400(Z+D)/S^(3/2).

### The angle with uniform Kepler rate

Use a continuous polar angle φ of q, starting at zero. Write j(φ) for
its unit direction. Define

    F(c,φ) = (1−|c|²)^(3/2)/(1+c·j(φ))²,
    Θ(c,φ) = ∫₀^φ F(c,α) dα,       θ(t) = Θ(Ecc(t),φ(t)).

The integral over a revolution is 2π by the Kepler period calculation
in section 3, since φ' = h/r². The derivatives in c of Θ are therefore
periodic. On |c| ≤ 1/100, direct differentiation gives

    0.9 ≤ F ≤ 1.1,     |F_c| ≤ 3,    |F_cc| ≤ 10,
    |Θ_c| ≤ 21,        |Θ_cc| ≤ 70.

For the Hessian bound the numerator has first derivative of norm ≤ 0.03
and second ≤ 3.01. The reciprocal squared denominator and its first two
derivatives have bounds 0.99^−2, 2·0.99^−3, 6·0.99^−4. Combine by the
product rule. The last two bounds follow by integrating over one period.

The angular equation and its inverse estimate are

    θ' = (−2ε)^(3/2)/4 + Θ_c · Ecc',
    |Δφ| ≤ 2(|Δθ| + 21 |ΔEcc|).

For the forcing term use |ΔEcc| ≤ 6D directly from its definition.
The shorter difference of φ modulo 2π is ≤ 4D by the chord bound.
Thus |ΔΘ_c| ≤ (70·6 + 3·4)D and the difference of the two forcing
terms is ≤ 10000(Z+D)/m³. The frequency derivative has magnitude
3√(−2ε)/4 ≤ 2 since −2ε = 16(1−|Ecc|²)/h².

As in section 3, f/n < 2, initial radial speeds ≤ 5/√S and outer
speeds ≤ 6/√S. The potential term per unit f is 6 times a weighted
inverse distance. Its difference is at most 6·4(5Z/4+D)/m². Using
the sharper segment distance (511/512)m, its contribution to |Δε|
is at most 30(Z+D)/m², including f/n. Thus

    ∫ |Δε| dt ≤ [2(5·2 + 6·5/4) Z + 30·4(Z+D)]/√S ≤ 200(Z+D)/√S,
    |Δθ| ≤ 400(Z+D)/√S + 40000(Z+D)/S^(3/2).

Finally q = h² j/[4(1+Ecc·j)] and u is the positive quarter-turn of
4(Ecc+j)/h. These formulas give D ≤ 10 times the sum of the suprema
of |Δφ|, |ΔEcc| and |Δh|. For instance the derivatives of r in h, c, φ
have norms below 2 each, and the corresponding velocity derivatives
are below 3. Substitution gives D ≤ Z/1000 at √S ≥ 10^8, checked in
[b_shot_bounds](../b_shot_bounds.totum.py). This closes the same cone
as section 4. Equation (1) now has 288 K in place of 288 and the
clock starts at S^(3/2)/(3√K). Existence between the endpoint speeds
also follows from the strict signed work tests below.

## 8. Reproduction and limits

[The rational search](../b_shoot.py) starts strictly outside the note 15
energy interval using W = 9/10. The physical test in
[b_shot_orbit](../b_shot_orbit.py) first improves that bound. In note 15's
Taylor estimate the mass fractions are 1/4, 3/4 and the segment distance
is at least R(1−a/S). Hence 3·(3/16)/(1−a/S)^4 < 1 with a = 60/13
and S ≥ 100. On ascent use b = (a/S)² in that note. With
e₀ = S v²/12 − 1 and initial dimensionless speed ≤ 2, the total work
on any prefix of ascent is bounded by 17b/6. If e₀ is below −17b/6
the third returns. If above 17b/6 it escapes with positive limiting
speed, since the energy at a turn is negative and at infinity remains
positive.

There is an exact exclusion for a whole rational grid in this example.
Suppose S is an integer square, v = p/q is rational and 27q ≤ S.
The integer S p² − 12 q² cannot vanish, since √3 is irrational.
Thus |e₀| ≥ 1/(12 q²) > (17/6)(60/(13S))². The sign of that
integer decides the first excursion, even for S below the uniqueness
threshold. Positive means fast escape and negative means return.
This applies only within the speed range in section 7. The coordinates
of later crossings need not be rational, even from rational initial data.

If that test is inconclusive the code tries bounded steps using
[settled_by](../settled_by.totum.py). The step starts outward with
R R'² > 3, so R' > 12/R² and a step of at most one second cannot
pass a turn. At each endpoint R R'² < 6 proves return and R R'² > 24
proves fast escape. All other uncertain tests may return None. This
finite implementation does not give a practical complexity bound on
the search in section 5. In particular fixed precision at a critical
shot cannot decide it.

```sh
uv run totum --sorries three_bodies/b_{cone,low_spin,parabolic_clock,radial_graph,shot_bounds}.totum.py
uv run pytest tests/test_b_shoot.py tests/test_b_radial_graph.py
PYTHONPATH=three_bodies uv run python -c 'from b_shot_orbit import narrow; print(narrow(10**16, 1, bits=256))'
```

At S = 10^16 the last command encloses the unique critical speed between
two exact rational trials. The trisection used here succeeds by the
work estimate, without following an enormous orbit. At S = 100, the
same one-round calculation brackets a transition, without uniqueness.
The short integration test checks that an unresolved shot takes actual
enclosed steps. It gives no verdict on that shot.

I read note 15 and the relevant code in this repository. For context I
read the abstract of [Guardia, Martín, Paradela and Seara](https://arxiv.org/abs/2207.14351)
on the planar problem. No assertion here relies on that paper. I have
not checked priority for the graph or the estimates. The scalar checks
are in [b_radial_graph](../b_radial_graph.totum.py),
[b_cone](../b_cone.totum.py), [b_parabolic_clock](../b_parabolic_clock.totum.py),
[b_low_spin](../b_low_spin.totum.py) and [b_shot_bounds](../b_shot_bounds.totum.py).
The vector and calculus steps, compactness, the joins between files and
the connection to actual orbits are by reading.

## 9. Excluding the graph for a neighbourhood of crossing states

A bound on changes of the other data makes a gap usable for a whole
set of crossings. Here is a Lipschitz estimate, in the units and compact
family of sections 1 to 4. It may require a larger S than existence alone.

Rotate one state so both directions e agree. For nearby directions the
rotation in their span through the smaller angle has operator distance
from the identity equal to the chord length. This changes the other
data by at most a constant times that length. Put

    d₀ = |Δy(0)|,        p₀ = |Δb|/S

after this alignment. Then for some constant N depending only on the
compact family and the masses,

    |Δv*| ≤ N d₀ + 10 p₀.

To prove it, suppose the radial speed difference w0 is strictly larger
than this bound for two critical shots. Order them so w0 > 0.
Condition (2) holds with room initially. In section 3 the difference
of initial lifts is ≤ B₀ d₀ for a uniform B₀ ≥ 1 by compact smoothness.
The total energy difference divided by f is now bounded by

    C₀ d₀ + 3(w0+p₀)/√S.

Indeed the initial inner energy is Lipschitz, the initial potential
changes by at most 4d₀/S² per unit f and the outer speeds are ≤ 3/√S.
Increasing C in the transport estimate by a fixed factor if needed,
the pointwise bound becomes C times

    d₀ + (w0+w)/√S + (z+d)/m².

Take N ≥ 20000 C. Then C d₀ t ≤ z/10000 since w0 t ≤ 2z.
With √S ≥ 40000 C this yields

    D ≤ B₀ d₀ + z/10000 + C(12z + 8D)/√S ≤ 2 B₀ d₀ + z/1000.

The force estimate in section 4 now has the additional term 4 B₀ d₀
after dividing by β. Since β ≤ 8/m³ its integral before division costs
at most 256 B₀ d₀/S^(3/2). Increase S until this is ≤ w0/100,
using d₀ ≤ w0/N. With I = ∫ β z the bounds are

    w ≥ 0.99 w0 + 31 I/16,        |p'| ≤ 0.11 w0 + 5 I/16.

They again strictly improve (2). Thus z ≥ w0 t/2 forever, impossible
for two critical shots by the growth clock. The two final scalar
estimates are checked in b_radial_graph.

In particular a crossing with gap g > 0 excludes critical and escaping
shots throughout any aligned neighbourhood with

    |Δv| + N d₀ + 10 p₀ < g.

Covering **every** future crossing by finitely many such neighbourhoods
would prove a uniform gap if the inequalities have uniform slack.
The missing step is to prove that coverage through the interior dynamics.
