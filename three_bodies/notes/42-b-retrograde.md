# 42. Levels where the two-sided test must fail

The search in [note 41](41-b-matched-limits.md) has a concrete
obstruction. On **20 of the 195 sampled energy and angular
momentum levels**, including ten with unresolved starts, the
following hand proof gives both

* a safe motion coming from infinity and going back to infinity
  with zero limiting speed at both ends, giving an exact match
  in note 41 after a rotation,
* safe bounded motions repeating up to rotation, with arbitrarily
  large maximum distances on the very same level.

All use the original masses. The initial positions and velocities
of these new motions are real. We do not identify them with the
rational draws or claim that these real solutions are rational.
In particular a large excursion can belong to an exactly repeating
motion. The existence of a match cannot tell us that any one
motion makes unbounded returns.

This is a proposed computer-assisted argument for review. I read
the relevant parts of [notes 18](18-b-kepler-mean.md),
[21](21-b-circuit.md), [37](37-b-transit.md) and 41. No external
paper is used. [b_pass_moments](../b_pass_moments.totum.py)
checks the polynomial identities and [b_pass_bounds](../b_pass_bounds.totum.py)
checks rational estimates. The mechanics, norms, continuity,
integrations and two-parameter shooting are joined by reading.
[b_match_level](../b_match_level.py) checks the hypotheses
with outward bounds. The random generator uses floats to choose
fractions. No floating-point orbit calculation is used.

## 1. A sufficient condition

Use G = 1 and total mass one. Choose the inner pair i,j, with
mass sum κ, and third mass c. Put

    n = mᵢ mⱼ / κ,     f = c κ,     ν = n/κ,
    b = mᵢ mⱼ / (−2E),       ℓ = |L| / √b.

Here E < 0 and L are the centre energy and angular momentum.
Require

    c ≤ 1/10,     f/n ≤ 1,     (ℓ + 0.85 n √κ)/f ≥ 25.            (1)

Lengths below are in units b, times in b^(3/2). The new energy
is −nκ/2 and angular momentum magnitude ℓ. The constructed
motions have every distance above 0.47 in these units. Taking
b ≥ 1/300 therefore suffices for the original floor 1/1000.
Use an oriented plane with normal in the direction of L, choosing
any normal if it vanishes. The construction works in that plane
even if the original start was spatial.

Write q,u and Y,V for the two Jacobi displacements and velocities
as in note 41, r = |q|, R = |Y|, d = Y/R. In the plane use signed
specific spins s = q × u, h = Y × V. In a vector cross a scalar
stands for the normal vector of that length with sign. Define

    B = u × s / κ − q/r,        D = V × h − d,
    |u|²/2 − κ/r = −κ/(2a).

Thus B and D are the instantaneous eccentricity vectors. The
inner motion runs backwards relative to the outer one. The two
directions of apsidal rotation will have **opposite** signs.
That is how we force an exact alignment.

## 2. Launch at an outer minimum

Vary two numbers on a closed rectangle,

    −1/2 ≤ p ≤ 1/2,      0.999 ≤ λ ≤ 1.001.

Start with both displacements on the positive x axis and
velocities on the y axis. Prescribe

    r₀ = a₀(1−p),         s₀ = −√(κ a₀ (1−p²)),
    H = h₀ = (ℓ−n s₀)/f,  R₀ = H²/(2λ).

Then B₀ = (p,0), D₀ = (2λ−1,0). Choose a₀ between 0.999
and 1.001 to make the energy exact. For each trial a₀ in
that interval, H ≥ 25 by (1), R₀ > 300. With Ψ the excess
of the positive outer potential per f over 1/R, solve

    κ(1−1/a₀)/2 + (f/n)((λ−1)/R₀ − Ψ₀) = 0.

The signs at the two ends are opposite. Indeed by the weighted
Taylor expansion in note 37, |Ψ₀| ≤ 2/R₀³. The left side is
strictly increasing. We have 0 ≤ dR₀/da₀ ≤ R₀/a₀. Each of the
two outer distances has the form R₀ plus a constant times a₀,
with coefficient of magnitude at most 1.5. Hence the derivative
of λ/R₀ minus the weighted sum of the two reciprocal distances
has magnitude at most 6/R₀. This proves existence, uniqueness
and continuous dependence.

Follow the ascent to the first maximum or to infinity. In
sections 3 to 6 we prove that at that endpoint

    F = |D| − 1,         J = D × B

are continuous on the rectangle and satisfy

    F < 0 at λ = 0.999,       F > 0 at λ = 1.001,
    p J < 0 at |p| = 1/2 whenever F = 0.                           (2)

A negative F means a finite maximum. Zero means parabolic
escape. Positive F means escape with speed to spare.

## 3. Uniform control even on an infinite ascent

Write θ for the angle of d lifted from zero. Use θ as clock
while h > 0. Put w = h²/R. The exact identities are

    w = 1 + D·d,        h R' = Dₓ sin θ − Dᵧ cos θ,
    h Vₓ = −sin θ − Dᵧ,       dt = R² dθ/h.

Until the first maximum or θ = 4, try the bounds

    0.99 ≤ a ≤ 1.01,   |B| ≤ 0.52,   |h/H − 1| ≤ 0.01,
    |D − (1,0)| ≤ 0.01.

Then R > 300, w ≤ 2.01 and h|V| ≤ 2.01. The identities
s² = κa(1−|B|²) and r²|u|² = κ(2r−r²/a) give

    0.47 < r < 1.54,    r|u| ≤ 1.01,     0.8 < |s| ≤ 1.01.

The other distances exceed R−r. Write U,W for the extra
accelerations in q'' and Y'' beyond their Kepler terms.
Use T = 3ddᵀ−Id and

    G(q q) = (3/2)[2(d·q)q + (r²−5(d·q)²)d].

Here q q denotes the outer product. G extends linearly to
symmetric matrices. Taylor expansion gives

    |U| ≤ 2.1 c r/R³,         |U − c Tq/R³| ≤ 3.2 c r²/R⁴,
    |W| ≤ 7.6 ν/R⁴,           |W − ν G(q q)/R⁴| ≤ 4.2 ν r³/R⁵.

Indeed in the outer equation the first moment of the offsets
is zero, the second is ν q q and the third absolute moment is
at most ν r³. In the difference of the pulls for U the offsets
add in length to r. For the field −Y/R³, the first three
directional derivatives divided by their factorials cost
2, 3, 4 times the appropriate inverse powers of distance.
For the last two, differentiate along a unit vector v with
z = d·v. The quadratic coefficient at unit radius is G(v v)
and the cubic is [(35z³−15z)d+(3−15z²)v]/2. The squared
norm bounds are factored in b_pass_moments. On the Taylor
segments the distance is at least R−1.54.

With τ = c/R³, differentiation gives

    |a'| ≤ 5τ,   |s'| ≤ 5τ,   |B'| ≤ 8τ,
    |h'| ≤ 7.6 ν/R³,           |D'| ≤ (h + R|V|) |W|.

Use a' = 2a² u·U/κ, s' = q × U and
κ B' = U × s + u × (q × U), and likewise for D.
Since ∫dt/R³ ≤ 8.4/H³ by the angle clock, the total
variations from launch satisfy

    TV(a), TV(s) ≤ 42 c/H³,    TV(B) ≤ 68 c/H³,
    TV(h) ≤ 64 ν/H³,           TV(D) ≤ 260 ν/H⁴.

For the last estimate the cost per angle is at most
7.6 ν (w² + 2.01w)/h⁴. These strictly improve all trial
bounds. Smooth continuation and the first-exit argument apply.

In particular |d arg D/dθ| < 1/1000. The angle θ−arg D
increases from zero, so R increases until that difference
first reaches π. This happens before θ = 4 if reached at
finite time. At a finite maximum the crossing is transverse
and w = 1−|D| > 0. Otherwise R tends to infinity, since
bounded R would force θ to keep increasing at a positive
rate. The limits of D,B exist by the variations just bounded.
At infinity w → 0 and |D|² = 1 + 2h²(|V|²/2−1/R).
This proves the three interpretations of F. The variation
of D gives the first two signs in (2).

The endpoint functions are continuous also at an infinite
leg. For a fixed large radius the crossing is transverse on
that leg and persists on a neighbourhood. The remaining
changes of B and D tend uniformly to zero as the chosen
radius grows, even for nearby legs ending at a finite turn.
Indeed in the angle integrals keep the actual inverse R in
dt/R³ and use w = h²/R in the D estimate. The angle length
is bounded and H is bounded on the fixed rectangle.

## 4. Removing the inner phase

It remains to prove the sign of J. Consider only F = 0 and
|p| = 1/2. Below, the subscript ∞ means the end of this
ascent. At that end D = −d in the limit. The bounds above give

    |D − (1,0)| ≤ 0.00035,        |θ∞ − π| < 0.001,
    TV(h)/H < 0.00005,            ∫ τ dt < 0.000055.

Indeed |D∞| = 1 bounds the initial error by TV(D), and
θ∞−arg D∞ = π. Put l = 1.0001, so h/H and H/h are both
at most l. Write z = cos θ, w₀ = 1+z. We have

    ∫ w dθ ≤ 3.2,      ∫ w² dθ ≤ 4.8,     ∫ w³ dθ ≤ 8.

The corresponding integrals for w₀ to π are π, 3π/2,
5π/2. Use |w−w₀| ≤ 0.00035 and the endpoint error above.

Here are the primitives used to keep the estimates independent
of flight time. Use symmetric products, with the sum of singular
values as matrix norm. Put Q = q·u and

    P = a (q Q−2r²u)/(2κ),
    M = a s² Id/(2κ) + 5a² BB/2,
    N = a (Q q q − 3r² q u)/(6κ) − 5a BP/3.

Then

    P' = q + 3aB/2 + E₁,       N' = q q − M + E₂,
    E₁ = a' P/a + a(q(q·U)−2r²U)/(2κ),
    E₂ = a' N/a + a((q·U)q q−3r² q U)/(6κ) − 5a(B'P+B E₁)/3.

The scalar checks project on an arbitrary unit axis in the
plane. They use Q' = κ(1/r−1/a)+q·U and the formula for s²
in projections. We get

    |P| ≤ 1.8,    |N| ≤ 3,    |E₁| ≤ 18τ,    |E₂| ≤ 70τ,
    |M'| ≤ 50τ,   |M₀| ≤ 1.5.

For P the operator q qᵀ−2r² Id has norm 2r². For the first
part of N use |Qq−3r²u| ≤ 3r² |u|. Differentiate M using
|Id| = 2 in the matrix norm. The other estimates follow by
the triangle inequality with section 3.

## 5. Sign of the inner rotation

The target estimate is

    |(κ H³/c) Bᵧ,∞ − (3π/4) p a₀ s₀| < 1/4.                        (3)

The exact derivative is κ Bᵧ' = −s Uₓ − uₓ(q × U).
After removing c/R³ the leading expression has the form

    −s (Tq)ₓ − uₓ(q × Tq) = m + K' + error,
    m = s a [(5T−Id)B]ₓ/2,
    K = −(s [(5T−Id)P]ₓ + qₓ(q × Tq))/3.

Indeed with T fixed the cubic derivative absorbs the mixed
velocity term by b_pass_moments, using tr T = 1. Substitute
P' from section 4. The remaining terms from s', E₁ and the
derivative of T give

    |K| ≤ 8,         |error| ≤ 82τ + 13 θ'.

Here the operator norms of 5T−Id and dT/dθ are at most 9
and 3, and |q × Tq| ≤ 1.5 r². Also |m| ≤ 3 and its change
from freezing s,a,B at launch, keeping θ variable, is at most
61 ∫τ dt by the product rule.

The costs in (3) are as follows. Set u = 2.01 in the numerical
bounds below only, and t₀ = 0.000055.

* The force remainder costs at most
  3.2 · 1.54² · 2.02 · l⁵ · 4.8/H² by the angle clock.
* Integration of H³ R⁻³ K' by parts and the error term cost
  at most (8+4·13+82 t₀) u³ l⁶/H³. The initial boundary and
  variation would usually cost twice the supremum. Here K₀ = 0
  since P₀ is vertical and T₀ is diagonal. The other boundary
  is zero at infinity.
* Freezing the elements costs at most 61 t₀ · 3.2 l³.
  Replacing w(H/h)³ by w₀ and ending at π costs at most
  3(4·0.001 + u·0.001), since the weight error is below 0.001.

Their sum is below 1/4. What remains is the integral of
3 p a₀ s₀ (5z²−2)(1+z)/2 over [0,π], giving (3).
The main term has magnitude above 0.8. Thus Bᵧ,∞ has the
opposite sign to p since s₀ is negative.

## 6. Sign of the outer rotation

We claim

    |(H⁴/ν) Dᵧ,∞ − (3π/8) a₀² (2+3p²)| < 1.                      (4)

Use Dᵧ' = −h Wₓ − Vₓ R (d × W). Write Gₓ and Gₜ for the
x component and d × G as linear functionals on symmetric
matrices. Their norms are at most 3 and 1.5 by section 3 and
Gₜ(q q) = 3(d·q)(d × q). Their θ derivatives have norms
at most 17 and 3. For the first use (3/2)(2+5+4) by direct
differentiation on a unit vector, using |(d·q)(d'θ·q)| ≤ 1/2
where d'θ denotes the angular derivative. For the second
differentiate the product. Bounds on rank-one squares give
the operator bounds by diagonalization.

The normalized force remainder costs at most

    4.2 · 1.54³ l⁶ (8 + 1.01 · 4.8)/H²,

using h|Vₓ| ≤ 1.01. The quadrupole integral is
∫ A(q q) dt with

    A = H⁴ [−h Gₓ/R⁴ − Vₓ Gₜ/R³].

To estimate the contribution of N' in section 4, the two
scalar coefficients of H³ A have magnitudes at most 17, 9
and total variations at most 18, 46 respectively. Indeed
(H²/R)⁴ and (H²/R)³ decrease from at most 2.01⁴ and 2.01³.
The other factors h/H and H Vₓ have variations less than
0.00005 and 4.01 by section 4 and the formula for h Vₓ.
It follows that

    sup |H³ A| ≤ 78,
    TV(H³ A) ≤ 3·18 + 17·4·17 + 1.5·46 + 3·4·9 = V₁.

Integration by parts and the E₂ term therefore cost together
at most (3(78+V₁)+70·78 t₀)/H³, as A vanishes at infinity.

In angle variables the remaining coefficient against M is

    (H/h)⁴ [−w² Gₓ + (sin θ + Dᵧ) w Gₜ].

Its norm is below 16. Freezing M costs at most 50 t₀ · 16 · 4.
Replacing the two scalar weights by −w₀² and sin θ w₀ gives
errors at most 0.0032 and 0.002 respectively by section 4.
This and the endpoint adjustment cost at most

    1.5 [4(3·0.0032 + 1.5·0.002) + 16·0.001].

The four costs sum to less than one. The initial M is
a₀² diag(X,Y₁), with X = (1+4p²)/2 and Y₁ = (1−p²)/2.
After removing 3a₀²/2 the final integrand is

    −z [3X+Y₁−5(Xz²+Y₁(1−z²))](1+z)²
    + 2z(1−z²)(Y₁−X)(1+z).

Its integral from 0 to π is π(2+3p²)/4 by the polynomial
primitive checked in b_pass_moments. This proves (4).
Its main term is above 3, so Dᵧ,∞ > 0.

Now Dₓ,∞ > 0 and Bₓ,∞ has the sign of p by section 3.
Together with (3) this proves the last sign in (2). No
comparison of the sizes of c/H³ and ν/H⁴ was needed.

## 7. Two exact alignments

We use an elementary rectangle argument. Two continuous
functions with strictly opposite signs on their respective
pairs of opposite faces have a common zero. Indeed negate
components as needed to match the signs of the centred
coordinates. On the boundary, straight interpolation with
those coordinates avoids zero, so the winding number is one.
Without a zero inside, contracting the rectangle would give
winding number zero. Here winding means total angle change
divided by 2π. It is invariant under these deformations by
uniform subdivision into short arcs where argument differences
are continuous, since the total is an integer.

By (2) and compactness, p J < 0 on the p faces for |F| ≤ δ
for some δ > 0. Replace J by J* equal to J for |F| ≤ δ/2
and to −p for |F| ≥ δ, interpolating linearly in |F| in
between. Apply the rectangle argument to F,J*. We obtain
F = J = 0. This motion has a parabolic future. Reflection in
the initial x axis combined with time reversal fixes its start.
By uniqueness it has a parabolic past as well.

At infinity B is parallel to d since D = −d and J = 0.
The past limiting vectors B,d are the reflections of the
future ones and the signed spins agree. Rotate a second copy
of the motion so its past limiting d equals the first copy's
future limiting d. The limiting B then agrees as well, even
if zero. This is precisely the match of note 41, with its
inner vector there equal to κB. Both copies are complete and
safe. Every section S allowed in note 41 lies above the outer minimum.
Indeed that note's spin bound in original units exceeds √b H
at the launch since our pair is nearest and safe. Its section
is more than twice that spin bound squared. This exceeds
b H²/(2λ) + 1.54b. Only the two tails visit the section,
and their radial speeds satisfy (1) of note 41 by integration
from infinity. Thus the unrestricted search of that note
cannot reject the level.

For the second application consider F < 0. At the first
maximum let Φ be θ minus the lifted angle of q, both starting
at zero. This is continuous on the returning set. Moreover

    Φ → +∞ as F → 0 from below.

Indeed at maximum w = −F and h has a positive lower bound.
The radius tends to infinity and the speed is bounded, so
the time tends to infinity. The inner angle decreases at
speed |s|/r² bounded below. On compact sets separated from
F = 0 on the returning side, Φ is bounded.

For each sufficiently large integer m replace F in the
rectangle argument by

    min(1, Φ−2πm)   for F < 0,       1   for F ≥ 0.

This is continuous, has the same signs on the λ faces and
can vanish only in −δ/2 < F < 0. Thus there is a returning
solution with Φ = 2πm and J = 0. At the maximum both
displacements point along d. There D is nonzero parallel to d,
so B is parallel to q. Since s is nonzero this forces the
inner radial speed to vanish. Both velocities are perpendicular
to the line of the displacements.

At launch and at this maximum the state is therefore fixed
by reflection about the corresponding line with velocity
reversal. If the elapsed time is T, uniqueness gives at 2T
the initial state acted on by the product of the two reflections,
a rotation. Repeat this segment in either direction. Every
distance repeats and obeys the strict floor. As m tends to
infinity, F at the selected solutions must tend to zero by
boundedness of Φ away from the threshold. Their maxima are
therefore unbounded across the family.

Take a convergent subsequence of the launch parameters.
Continuity gives F = J = 0 in the limit. This is a safe
parabolic start in the closure of safe bounded starts on
the same level. In particular the bounded starts do not form
a relatively closed subset there. This argument also gives
a direct obstruction to each stage of note 41. A repeating
motion with maximum above the test radius makes such visits
arbitrarily late, while starting below S.

## 8. Which draws pass?

Run at the repository root.

~~~sh
uv run python three_bodies/b_match_level.py
uv run totum --evidence three_bodies/b_pass_moments.totum.py three_bodies/b_pass_bounds.totum.py
uv run pytest tests/test_b_match_level.py tests/test_b_pass_moments.py
~~~

The program checks each of the three pair choices. It also
recomputes the squared angular momentum and checks the masses
against the original table. The historical labels here are
from [any_start_longer](../data/any_start_longer.csv).

| Previous label | Draws meeting the level test |
| --- | --- |
| late | 300, 1126, 1149, 1329, 1557, 1564, 1641 |
| waiting | 1772, 1799, 1916 |
| leaves | 421, 689, 1292, 1319, 1694, 1721, 1903 |
| hit | 595, 912, 939 |

For example draw 1772 is planar and the matching construction
uses pair 0,2. The lower bound in (1) exceeds 35.08. A match
exists even if we keep the motion in that plane. For spatial
starts the constructed motion lies in a plane, so additional
conditions that exclude that plane would have to be considered
separately. The result concerns the full level, with no claim
about connected components or access from an individual draw.
