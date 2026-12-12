# 43. Both energy signs can reverse on the way out

Write R for the distance to the centre of the other pair, r for
the pair gap and V for the relative outer velocity. G is one.
Consider two indications of escape during outward motion.

* The outer specific Kepler energy B = |V|²/2 − K/R is positive,
  where K is total mass.
* The pair margin E_pair − E is negative, where E is total
  centre energy. Thus even including the exact interaction with
  both members of the pair, the outer energy is positive.

On **draw 1181** both occur at once with R > 11r. Both signs
reverse on the same strict ascent. The third body turns at
1027 < R < 1028 and returns through the original radius
between times **73832 and 74273**. The separation floor of
1/1000 holds from the original start through that return.

A separate rational family gives as many such reversals as
desired in succession, even for very large R/r. One example
gives at least **550798 outward legs** each with both reversals.
The two reversals on one leg need not occur at the same instant.
These results concern raw energy signs away from the turn.
They leave open the positive uniform margin at **all** turns
required in Leaf B. The example on 1181 is below S1.

I read the relevant parts of [note 37](37-b-transit.md),
[b_departure](../b_departure.py), [b_transit](../b_transit.py),
[b_transit_sample](../b_transit_sample.py) and notes
[18](18-b-kepler-mean.md), [19](19-b-phase.md) and
[21](21-b-circuit.md). No outside paper is used. The equations,
integrations, continuation, the use of the ellipsoid solver
and the application of the earlier hand proofs are joined
by reading. [b_sign_reversal](../b_sign_reversal.py) checks
rational inequalities and can replay the four state boxes.

## 1. Draw 1181

Take the exact `litmas` start of note 37. Body 1 is the third
body and bodies 0 and 2 form the pair. The masses are
9/23, 1/23, 13/23 in index order. Here are outward bounds
from the saved boxes, in the same units as note 37.

| Step | Time | R | 10⁸ B | 10⁸ (E_pair − E) |
| --- | --- | --- | --- | --- |
| 6656 | 784–785 | 3–3.1 | 66717 to 66718 | −1463 to −1462 |
| 6720 | 793–794 | 8–9 | −96953 to −96952 | 4072 to 4073 |
| 7104 | 844–845 | 25–26 | −97616 to −97615 | 4032 to 4033 |
| 20480 | 2649–2650 | 237–238 | −97255 to −97254 | 4044 to 4045 |

At step 6656 the radial speed exceeds 691/1000 and R > 11r.
The first three boxes are [here](../data/b_sign_reversal.json).
The fourth is the input to the sharper transit of note 37.
Run from the repository root.

~~~sh
uv run python three_bodies/b_sign_reversal.py --replay
uv run pytest tests/test_b_sign_reversal.py
~~~

The replay uses 224 bits and requires safe accepted steps from
time zero. It checks exact times and all position and velocity
endpoints rounded out to multiples of 2⁻⁶⁴. Omitting `--replay`
takes arrival and safety through the boxes as inputs. The only
use of floats for this result is choosing the original rational
start as in note 37. No predicted orbit enters the check.

## 2. Ruling out a turn between the boxes

Write m for the pair mass, A for its mass product, n = A/m
and f = m m₁. Write p = 13/22, q = 9/22 for the mass shares.
Use a = 9/5. As in [b_departure](../b_departure.py), while
r ≤ a and R > pa the positive outer potential per unit f
is at most C(R) and the inward radial pull is at most −C'(R),
where

    C(R) = q/(R−pa) + p/(R+qa).

Indeed the weighted inverse first and second powers of the
distances are convex in the cosine of the angle between the
two displacements. The endpoint with the lighter body nearest
is worst. In the series in r/R its coefficients have factors
q p^j + p (−q)^j ≥ 0, whereas at the other endpoint the odd
terms change sign. For R ≥ 3 the comparison

    A/a + f C(3) < −E

forbids a first equality r = a from below, by energy.
The other gaps then exceed R−pa > a, so the pair stays nearest.

Take an outgoing box with true radius S and speed v₀ = R' > 0.
Suppose a first zero of R' occurs at radius M. Radial
acceleration includes the nonnegative transverse term, so

    R'' ≥ C'(R),        1/M ≤ C(M) ≤ C(S) − v₀²/2.

The last bound follows by integration in R up to the first zero.
For the first and second boxes respectively this gives M > P
with P = 17/2 and 68. Each box starts below P/2.
On [M/2,M], R'' ≥ −1/(M/2−pa)². Integrating from M gives

    (R')² ≤ 2(M−R)/(M/2−pa)².

The time to the first zero is therefore at least
(M/2−pa)√M. The successive time differences from the first
to second and second to third boxes are each strictly smaller
than (P/2−pa)√P for the corresponding P. This proves strict
ascent on both intervals.

From the third box use the transit of note 37. Even its lower
time to turn exceeds the time to the fourth box. The fourth
transit thus encloses the **same** maximum and gives the
return to its own radius U between times 72142 and 72173.

## 3. Back down to the first radius

At inward crossing of U we have 237 < U < 238 and specific
Kepler binding below b = 1/1000 and above zero by the fourth
transit. Let h be outer specific angular momentum, as a vector.
Try a bound on its further change of D = 2/5, until R reaches 3.
Let l₀ be the norm of pair angular momentum at the fourth
outbound box, h₀ its outer specific angular momentum and L the
spin loss bound of its transit. The checked inequalities give

    |h| ≤ |h₀| + L/f + D < H = 17/10,
    l = l₀ − L − f D > 0,        l²/(2nA) > 3/25.

Conservation of total angular momentum makes l a lower bound
for the pair spin. Since E + f C(3) < 0 the pair energy stays
negative. Its transverse kinetic term forces r > 3/25.
The upper bound r < a persists by section 2.

The inward pull is at least 1/(R+pa)². For an offset of
length z ≤ pa, the radial component of the unit-mass pull is

    (R−zt)/(R²+z²−2Rzt)^(3/2),       −1 ≤ t ≤ 1.

Its derivative has the sign of z(2R²−z²−Rzt), so the minimum
is 1/(R+z)². Thus R'' ≤ H²/R³ − 1/(R+pa)².
Integrate on descent from U, starting with
(R')² ≥ 2/U − 2b − H²/U². Dropping the positive difference
2/U − 2/(U+pa) yields

    R (R')² ≥ 2R/(R+pa) − 2b R − H²/R.

The right side is concave. The values at 3, 10 and 238 give
|R'| > (7/10)/√R throughout and > (6/5)/√R above 10.

For the torque use the perpendicular field derivative bound
of b_departure, integrating along the pair segment. Divide
its pair torque bound by f, since n m₁/f = pq. This gives

    |h'| ≤ C₁/R³,
    C₁ = (3/2) p q a² Σ_{x=p,q} x (2−xa/3) / (2(1−xa/3)²).

Integration using the slower speed bound costs at most
2 C₁/(3 · (7/10) · 3^(3/2)) < D. This closes the trial bound.
No loss of inward speed or distance floor can occur first.
The speeds stay bounded by energy and descent reaches 3 in
finite time.

The extra time to the first box's radius is below

    (2/3) [238^(3/2)/(6/5) + 10^(3/2)/(7/10)] < 2100.

For a lower time bound, R'' ≥ −1/(R−pa)² and the positive
binding at U give (R')² ≤ 2/(R−pa) on descent. As U−pa > 235
and the target radius minus pa is below 3, the extra time is
at least 2(235^(3/2)−3^(3/2))/(3√2) > 1690. This gives the
claimed return times. We stop before the next close passage.

## 4. A different family with arbitrarily many reversals

Use the planar family of [note 21](21-b-circuit.md) with an
extra radial velocity. For an integer N ≥ 10⁸, take masses
1,3,2. The inner displacement is (1,0), velocity (0,5/2) and
centre at rest at the origin. Take outer displacement and
velocity

    d = (8/17,15/17),        Y = 3N² d,
    V = (2/N) d_perp + d/(10N³)

where the perpendicular is the positive quarter turn.
These data are rational. Write e = Y/R, w = N²/R and use
B = |V|²/2 − 6/R. Let a now denote the inner semimajor axis
and c the inner eccentricity vector multiplied by a. The
corrected energy of notes 18 and 19 in the plane is

    M = (a²−|c|²) Id/2 + (5/2) c cᵀ,
    F = (9/16) w³ (3 e·M e − tr M),          N⁶ J = N⁶ B − F.

Initially a = 16/7, c = (9/7,0), N⁶ B = 1/200 and

    F = 5645/679728,         N⁶ J = −m,        m = 56159/16993200.

Put P = floor(m N² / (6 · 10⁷)). We claim that on **each**
of the first P ascents there is an instant before the maximum
with B > 0 and E_pair − E < 0. At that maximum both signs are
reversed.

First apply the proof of note 21 sections 2–5 with this m.
Here are the changes required at the start. The inner energy
is −21/32 and outer kinetic energy (4/3)(2/N² + 1/(200N⁶))
so E < −1/2. The scaled outer angular momentum j is still 6,
and |V|² R = 12 + 6/(200N⁴) < 30. The angle in section 3 of
that note now starts in (0,π/2) since X = 6 and the radial
speed is positive. The first interval ends at angle 2π and
is shorter in angle than a full revolution. Subsequent ones
use complete revolutions. The same bound on the integral
of 1/R² holds on each prefix. The proof uses only |N⁶ J| ≤ 1
in its trial bounds and the sign and size of J(0) in closing
them. In particular through all P minima, with σ the signed
inner angular momentum including reduced mass,

    |N⁶ J + m| ≤ m/2,        |σ − 15/8| ≤ 2160 P/N³,
    ∫ dt/R² ≤ 2P/N,         R ≥ N²,         |V| < 6/√R.

The motion is safe at 1/1000 and each maximum exceeds 2N⁶.
At each maximum note 21 gives B < −3/R and E_pair − E > 0.

## 5. What is seen near every minimum

Use physical time throughout this section. The bounds of
note 21 give a ≤ 6, r < 12, σ ≥ 1 and negative inner energy.
Then r > 2/9 by transverse kinetic energy and |u| < 6 for
inner relative velocity u. At any time the absolute outer
energy is at most 20/R. Indeed the specific kinetic energy
is at most 15/R, the specific potential magnitude at most
6/(R−12), and the outer reduced mass is 4/3. Since the inner
energy is −3/(2a), we have

    |a−a₀| ≤ (2/3) · 40 · 6 a₀ / N² < 400/N².

For the inner eccentricity vector g = c/a, differentiate
u × (q × u)/4 − q/r with q the pair displacement. The central
force cancels. The remaining acceleration has norm at most
16r/R³ by the derivative of the third body's field along the
pair. Thus |g'| ≤ 2r |u| · 16r/(4R³) ≤ 6912/R³, giving

    |g−g₀| ≤ 2 · 6912 P/N³ < 1/(1000 N),       |c−c₀| < 1/N.

In the sum of singular values norm, |M| ≤ (5/2) a² ≤ 90
and |M−M₀| ≤ 54/N. For the latter use 12 times the bound
on |a−a₀| and (7/2) · 12 times that on |c−c₀|.

For the outer vector A = V × (Y × V) − 6e, the noncentral
acceleration has norm at most 2592/R⁴ by note 21. Hence
|A'| ≤ 31104/R^(7/2). The initial error from 6d is
3/(5N²) due to the extra radial velocity. We obtain

    |A−6d| ≤ 3/(5N²) + 2 · 31104 P/N⁴ < 1/N².

At a minimum A = (j²w−6)e with positive coefficient. Thus
|e−d| < 1/N² by normalization and |j²w−12| < 1/N².
As |j−6| ≤ (3/4) · 2160 P/N⁴ < 1/(1000 N²) and 5 < j < 7,
we get |w−1/3| < 1/N². The initial point also meets these
direction and radius bounds.

Take the first 1000 time units starting at time zero and at
each of the first P−1 minima. These intervals all end before
the next maximum, since R starts below 4N² and |V| < 6/N.
During each interval |e'|, |w'| ≤ 6/N³. Therefore

    |e−d| < 2/N²,        |w−1/3| < 2/N²,
    |F−F₀| ≤ (9/16)(108/N + 2160/N²) < 1/1000.

Indeed the norm of 3eeᵀ−Id as an operator is 2. Changing e
costs at most 6 · 90 times its change, and the cubic factor
changes by at most 6/N² multiplying a contraction bounded by
180. On all these intervals N⁶ B ≥ 1/200 − m/2 − 1/1000
which is above 1/500.

The binary turns at angular rate σ/((3/4)r²) > 1/108.
The outer direction turns at most 6/N³ in absolute rate.
In 1000 time units their relative angle thus increases by more
than 2π. Take an interior instant with the pair perpendicular
to e. Both outer distances then exceed R, so the true outer
energy exceeds (4/3) B > 0. At this instant R' > 0 and
R/r > N²/12. This proves both sign reversals on each ascent.

For N = 10⁸ the checked count P is 550798. Increasing N makes
the count unbounded across the family. There is no conclusion
about infinitely many signs for one fixed N.

## 6. Permanent escape with the very same positions and integrals

For each N in section 4 we can change the rational velocities
by less than 1/N³ and obtain **permanent escape**. The positions,
energy and angular momentum are exactly the same. One can keep
the linear momentum as well. The following additional bounds
are by hand.

Write velocities as (uᵣ,uₜ,Vᵣ,Vₜ), in the respective radial and
positive transverse frames of the binary and outer motion.
Use the kinetic inner product with weights n,n,f,f where
n = 3/4 and f = 4/3. Put R₀ = 3N². Starting from

    v = (0, 5/2, 1/(10N³), 2/N),

reflect in the hyperplane normal to

    z = (0, −(f/n) R₀ δ, 1, δ),       δ = 1/(50 N⁵).

The new velocity is v + t z with

    t = −2 ⟨v,z⟩/⟨z,z⟩
      = 2 [(R₀ · 5/2 − 2/N) δ − 1/(10N³)]
        / [1 + δ² + (f/n) R₀² δ²].

This is rational, preserves kinetic energy, and adds zero
angular momentum since n z₂ + f R₀ z₄ = 0 with indices
starting at one. Keep the same centre velocity when undoing
the Jacobi change, which uses mass shares only. Each Cartesian
velocity changes in norm by at most the sum of the two relative
changes, below 1/N³ by the bounds that follow.

In fact let δ vary from the zero of the numerator to 1/(50N⁵).
On this interval 0 ≤ N³ t < 1/10. At the upper end

    N³ t = (1/10 − 2/(25 N³)) / (1 + 1/(2500 N¹⁰) + 16/(2500 N⁶))
          > 99/1000.

The change of inner transverse speed is bounded by
(8/75) t/N³ < 1/(80 N⁶). Consequently the new initial a differs
from 16/7 by less than 1/N⁶. Indeed a = 1/(2−uₜ²/4) and
the derivative on this speed interval is at most (16/7)² · 5/4.
Here c = (a−1,0) at launch, so the initial change of M in
section 5's norm is below 54/N⁶. Thus the initial F changes
by at most 108/(48N⁶) < 1/1000. Throughout the parameter interval

    N⁶ B(0) = (1/10 + N³ t)²/2 + 2N⁵ δ t + N⁶ δ² t²/2 < 21/1000.

At the upper end N⁶ B(0) > 19/1000 and N⁶ J(0) > 9/1000,
using 5645/679728 < 9/1000. On the full interval
|N⁶ J(0)| < 3/100.

Apply note 21 up to the first maximum or |V|² R = 30.
The starting angle is still in (0,π/2) since the radial speed
is positive and the transverse speed has only increased.
The formula for j in terms of σ is unchanged by conservation
of the original angular momentum. Initial σ changes by less
than 1/N⁶. The first partial revolution costs at most
3 · 10⁷/N² in N⁶ J and 2160/N³ in σ. These strictly improve
both trial bounds and the remaining estimates of section 4
apply through this first leg.

At the upper parameter endpoint J stays strictly positive,
excluding a maximum. The speed threshold must be reached,
since otherwise J ≤ 15/R bounds R above and forces the angle
to reach π in finite time. The last escape argument of note 21
section 5 now gives permanent escape with no hit. In particular
the remaining spin cost is at most another 2160/N³.

There is even an intermediate **real** parameter giving
zero-speed escape on this same level. The parameters reaching
a first maximum and those reaching the speed threshold first
form disjoint relatively open sets. For the maximum use the
strictly increasing angle and the strict speed bound before
and at the maximum. At the speed threshold note 21 gives
strict outward speed and permanent escape at positive limiting
speed. Follow a little farther if necessary until |V|² R > 30.
The radial speed has been strictly positive on this compact
segment. Continuous dependence gives both openness assertions.

The two sets contain opposite endpoints. A parameter in neither
therefore exists by connectedness. The estimates for an
unfinished first revolution continue to hold on every prefix,
so the motion stays safe and continues forever. The radius
increases without bound since a finite bound would force
the angle through π. As |V|² R ≤ 30 the speed tends to zero.
This argument gives no rationality test for the intermediate
parameter. It gives no all-time boundedness result for the
original member with P returns either.
