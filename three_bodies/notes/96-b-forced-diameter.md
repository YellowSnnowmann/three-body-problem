# 96. An effective diameter bound from one arc in space

For an unequal inner pair the force in [note 95](95-b-forced-pair.md)
gives an explicit test in **all directions**, including
the spatial directions where the mean forcing over a
whole outer orbit vanishes. We use part of an outward leg.
The threshold extends the circular binding test by a
quantity of order H⁻⁵ for large outer spin H. The constants
are very conservative. The bound holds up to the first
breach, with no assumption on later returns.

I read the relevant parts of [note 17](17-b-diameter.md),
[note 89](89-b-binary-clock.md) and note 95. No outside
sources are used. The mechanics, estimates, time integration
and joins to [the scalar identities](../b_forced_diameter.totum.py),
[the circular mean](../b_forced_eccentricity.totum.py) and
[the calculator](../b_forced_diameter.py) are by hand.

## 1. Statement

Use the units and variables of note 95, with δ ≠ 0. Put

    P = |h₀|²/K,       H = ⌊√P⌋,
    C = max(10, λ, K, 1/ν, 1/γ, 1/|δ|),
    η = C⁻⁷⁰ H⁻⁵,       D = C⁷⁵ H⁵.

Suppose initially

    H ≥ C¹⁶⁰,     E ≤ −1/2 + η,     r ≤ 2,      |s| ≤ 2,     R ≤ 3P.

Then **the diameter is at most D+4** on every interval
from the start with all three gaps at least one. In
particular under NOHIT this closes the diameter part
of Leaf B for these data. Safety still needs a proof.

The function forced_bounds takes the physical specific outer spin
squared, so P is that input divided by G times total mass
times d. Its energy threshold is for the positive magnitude
of the negative centre energy. All conditions other than
the spin size and mass restrictions must be checked by
the caller of that function. The function diameter_until_breach
checks the hypotheses for exact rows, trying each pairing.
For the energy comparison it uses the square class sign
test of [note 79](79-b-high-binding.md), which I read along
with its implementation in b_high_binding.

## 2. A long ascent would imply a very round binary

Work on a safe interval. We use ρ ≤ C and 1/ρ ≤ C².
Energy bounds |u| ≤ 2C and |V| ≤ 2C² since the total
attraction is at most 1+λ in magnitude. While r ≤ 4,

    |h−h₀| ≤ (2+8C)/ρ ≤ 10 C³,        R ≥ H/(4C²).

Thus the distant attraction is at most λ/(R−4) < 1/10
and ε ≤ −.39. This prevents reaching r = 4 and proves
the estimates throughout. Also ε ≥ −1 and 1/2 ≤ a ≤ 2.

If the diameter exceeds D+4 then R crosses D. Take the last
crossing of 4P before the first crossing of D. Along the
intervening ascent the expansions of note 95 give

    |Ψ| ≤ 10³ C/R³,        |V′ + K N/R²| ≤ 10⁴ K/R⁴,
    |T| ≤ 100 C/R³.                                               (1)

For example along every displacement from Y of length
at most r ≤ 4 the radius is at least .99 R. The second
derivative of 1/|X| has norm at most 2/|X|³ and the
second derivative of X/|X|³ has norm at most 24/|X|⁴
by the product rule. The linear terms cancel in the
weighted means. For T use the first derivative bound
2/|X|³. Now .99√(KP) ≤ |h| ≤ 1.01√(KP). Hence

    −2K/R² ≤ R″ ≤ −K/(2R²)

by the radial equation R″ = |h|²/R³ + N·V′. Concavity
gives R′ ≥ 0 on the ascent.

At every point between 4P and 8P inclusive, note 89 (3)
applies with its D chosen as R/(2a). Indeed a is in
[1/2,2], the radial speed is nonnegative, the time
remaining is at least (D−8P)/(2C²) in our units, and
the time required is at most 7a^(3/2) < 20. Its two
size conditions hold since R/(2a) ≥ P and γ ≤ C.
Therefore

    a(1−|b|) ≥ 1 − 10⁵ C H⁻⁶.                                     (2)

At 4P this gives ε ≥ −1/2−10⁶ C H⁻⁶. Then ρ B ≤ 2η
there by (1), and |V| ≤ √(K/P). Throughout the ascent
R′ is decreasing and |h|/R ≤ .3√(K/P), whence

    |V| ≤ 2√(K/P),       ∫ dt/R² ≤ 2/√(KP).

Using B′ = V·(V′+K N/R²), the change in B over any
part of the ascent is at most 10⁴ K H⁻⁶. At the top
B ≥ −K/D. Thus ε = E−ρ B+Ψ ≤ −1/2 + 2η throughout.
Together with (2), on the arc from 4P to 8P we have

    |a−1| ≤ 10η,        |b| ≤ 12η,        |r−1| ≤ 30η.              (3)

We used a(1−|b|) ≤ r ≤ a(1+|b|) for the instantaneous
ellipse. This is where the assumption of a future safe
ascent, as opposed to a large initial distance, enters.

## 3. The direction cannot stay exceptional

Use θ′ = |h|/R² with θ zero at 4P. The arc has angular
length at least .01 by the speed bound, since it takes
at least 2P^(3/2)/√K time and θ′ ≥ .99√(KP)/(8P)².
On the whole arc

    ∫ dt ≤ 128 P^(3/2)/√K ≤ 1100 H³.

Let k₀ and m₀ here denote the unit directions of s,h at
4P. Let U be N at 4P rotated about m₀ by θ. Then on
0 ≤ θ ≤ .01,

    |k−k₀| + |N−U| ≤ 10⁸ C³ H⁻³.

Indeed |s|² = a(1−|b|²) ≥ .9, |s′| ≤ 4|T|,
h′ = −s′/ρ and dN/dθ = (h/|h|) × N. Integrate the
last difference in the frame rotating about m₀.

Define W(k,N) = (5(k·N)²−1) k × N. At some θ in
[.002,.008] we have |W(k₀,U)| ≥ 10⁻¹⁷. Otherwise at
every point z = k₀·U has either |5z²−1| < 10⁻¹¹ or
√(1−z²) < 10⁻⁶. So by continuity it stays within
10⁻¹⁰ of **one** of ±1, ±1/√5. Take three samples
z₀,z₁,z₂ at .002, .005 and .008. The identity

    (z₁−z₀)+(z₁−z₂) = 2(1−cos(.003))z₁

contradicts this, as |z₁| > .4 and 1−cos(.003) > 10⁻⁶.
Here z is a pure sinusoid since U is perpendicular to m₀.

The function W is Lipschitz with constant 20 in the sum
of distances on unit vectors by expanding its products.
Thus on an angular interval of length 10⁻²⁰ starting
at the indicated point, some fixed unit vector v has

    v·W(k,N) ≥ 10⁻¹⁸.                                             (4)

## 4. Circular averaging with explicit errors

On any subinterval J of this arc,

    |Δb − (15γδ/16) ∫_J W(k,N) dt/R⁴| ≤ 10²⁵ C⁶ H⁻⁶.             (5)

We detail the bounds since this estimate needs a gain
over integrating absolute values of the quadrupole.

Put l = q·N and for any vector X put
F(X) = X × s + u × (q × X). Then b′ = F(T). By (3)
we have |q|, |u| ≤ 2. Expand the force as in note 95,

    b′ = γ G₂/R³ + γδ G₃/R⁴ + remainder,
    G₂ = F(3l N−q),        G₃ = F((15l²−3r²) N/2−3l q).

The remainder has norm at most 10⁶ C/R⁵. Indeed the
third directional derivative of X/|X|³ along a unit
vector has norm at most 300/|X|⁵ by differentiating the
product three times. Use length at most 2 in each Taylor
expansion and operator norm at most 8 for F.

Divide J into whole intervals of length 2π and a remainder.
On each whole interval freeze N,R,k at the left endpoint.
Replace q,u by the unit circle starting along q with
positive normal the frozen k. On that circle the average
of G₂ vanishes by sign reversal after π. For example in
the axes of note 95 the second component is

    (1−3X²) cos t − 3X² cos t sin² t

with time here measured from the first axis. The mean of
G₃ is 15 W/16 as computed in that note.

Here are bounds on the replacements. Use a subscript f
for frozen data and q_c,u_c for the comparison circle.

* By (1) and (3), |k−k_f| ≤ 10⁴ C H⁻⁶. The identity
  u = s × (b+q/r)/|s|² gives |u−k × q| ≤ 200η. Thus
  |q−q_c|+|u−u_c| ≤ 10⁶ C H⁻⁵ by integrating
  q′−k_f × q in the rotating frame and using (3).
* |N−N_f| ≤ 100 C H⁻³ by the angular speed bound.
  For j = 3,4 the change in R^(−j) is bounded by
  100 C H^(−2j−3) by the speed bound.
* Both G functions have norm and Lipschitz constant
  at most 10⁵ on the stated balls in q,u and unit N,
  with sum distance. For instance the inputs to F have
  norm at most 50 and Lipschitz constant at most 200
  by |l| ≤ 2 and |Δl| ≤ |Δq|+2|ΔN|. The two products
  in F each have one q, one u and one input factor.
  The same bounds more than cover 15 W/16 in k,N.

Consequently replacing the weighted terms and restoring
the unfrozen W costs at most 10¹⁶ C³ H⁻⁹ per unit time
on the complete intervals. On the final piece bound
the integrated discrepancy by 10⁸ C H⁻⁶ directly.
The duration estimate of section 3 and the Taylor
remainder now give (5).

Apply (5) on the interval from (4). Since R ≤ 8P,
|h| ≤ 2√(KP) and P ≤ 4H², there

    ∫ dt/R⁴ = ∫ dθ/(|h|R²) ≥ 10⁻²⁵ C⁻¹ H⁻⁵.

Project along v and use γ|δ| ≥ C⁻². This yields

    |Δb| ≥ 10⁻⁴⁴ C⁻³ H⁻⁵ − 10²⁵ C⁶ H⁻⁶ > 24η.

The last inequality follows from H ≥ C¹⁶⁰ and C ≥ 10.
It contradicts (3). This proves the diameter bound.

## 5. A rational example

Use G = 1, d = 5 and masses 3,2,1. In the scaled
variables of section 1 take an integer n, P = (6/5)n²,

    t = 5/(16P),      g = 1+t+3t²/2+η/2,
    q = (g²,0),       u = (0,1/g),
    Y = (P,0),        V = (−1/2,1)/n.

The pair centre starts at rest at the origin. Multiply
positions by five and leave velocities unchanged. Here
C = 10, s has magnitude g and |A| = 1/2. The outer
term ρ B is exactly −t. Hence

    E+1/2 = (1−1/g²)/2 − t − Ψ = η/2 + O(H⁻⁶).

For sufficiently large n this meets the present threshold
while missing that of note 17, whose extension for this
pair is at most a constant times P⁻⁶ at this initial size.
[The tests](../../tests/test_b_forced_diameter.py) compare
the two at n = 10¹⁶¹ with exact fractions.

In fact the orbit stays clear for every fixed number of
secular periods for sufficiently large n. Use the planar
continuation argument of note 95 section 6 with z₀ = 0.
The leading maximum norm from (7) is 2|w A₀| = 1/4,
while P(a₀−1) tends to 5/8. This still leaves open
whether the orbit clears the floor forever.
