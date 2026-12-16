# 103. A sharp leading barrier for a distant revolution

At high outer spin and near the circular energy, just
one outer revolution can require a definite clearance.
A calculation within a single inner period gives the
coefficient. It works in every orientation and **allows
equal inner masses**. We give exact decisions for a
range of rational starts and a finite-time sharpness
example. For an unequal pair the longer comparison of
[note 102](102-b-cubic-diameter.md) can give a much
larger range.

I read [notes 17](17-b-diameter.md),
[89](89-b-binary-clock.md), [95](95-b-forced-pair.md),
[96](96-b-forced-diameter.md), [97](97-b-angular-growth.md),
[98](98-b-parabolic-growth.md) and 102. No outside
paper is used. The mechanics, inequalities, integrations
and joins to the [scalar checks](../b_pericentre_clearance.totum.py),
[calculator](../b_pericentre_clearance.py) and
[tests](../../tests/test_b_pericentre_clearance.py)
are by hand. The tests check initial data and the
program, not the dynamical implication.

## 1. The test

Use note 95 units and notation. Fix a candidate inner
pair. Define the following numbers at the start.

    C = max(10, λ, K, 1/ν, 1/γ),      P = |h₀|²/K,
    H = ⌊√P⌋,     p = 1/√P,            C⁹⁰/H ≤ χ ≤ 1,
    gap = χ γ/P³.

Here χ is a chosen rational slack. On the motion use

    J = ρ B − γ [1−3(s·N)²]/(4R³),       D = E + 1/2 − J.

The s in this formula is the specific spin **without**
normalizing its length. This keeps J well defined even
before we know that s is large. Suppose all initial gaps
are at least one and

    H ≥ C¹⁶⁰,      r₀ ≤ 2,       |s₀| ≤ 2,
    E + 1/2 ≤ 2γ/P³ − gap.                                          (1)

Then

* J₀ < −gap/2 gives diameter at most 16 C/gap up to
  the first breach.
* −gap/2 ≤ J₀ ≤ −gap/8 forces a strict breach.
* J₀ > −gap/8 gives a strict breach or R tends to infinity.

In particular, in the entire range (1), under NOHIT the
sign comparison at the start decides boundedness.
There are no unbounded repeated returns there under
that assumption. A diameter bound alone leaves open
whether a breach occurs.

## 2. Control of the shape

Consider any safe interval from the start of length
at least 40 in physical time in our units. The shorter
case for the diameter bound is handled in section 5.
As in note 96 section 2, r < 4, 1/2 ≤ a ≤ 2 and

    R ≥ H/(4C²),     |V| ≤ 2C²,       |Q/P−1| ≤ C⁶ p,
    Q = |h|²/K.

That initial argument uses no lower bound on |δ|.
Use note 89 (3) forwards or backwards at each instant
as in note 102. We have

    a(1−|b|) ≥ 1−10⁶ C/R³.

By energy, |Ψ| ≤ 10³ C/R³ and 1/ρ ≤ C², we first get
B ≤ C²² p³. Then |A|² = 1 + 2 B Q/K and
Q/R = 1+A·N give z = P/R ≤ 3. Applying the same
estimates again gives

    |V| ≤ 3√K p,       B ≤ C¹⁴ p⁶.

On any subinterval where J ≥ −3 gap/4 we have
B ≥ −C¹⁴ p⁶ too, using |s|² ≤ a ≤ 2. Hence

    ||A|−1| ≤ C¹⁸ p⁴,       |a−1| + |b| ≤ C²⁰ p⁶.                 (2)

Indeed the upper bound on inner energy is
−1/2+C¹⁶ p⁶ by (1), and the lower bound follows
from the pericentre inequality. Put k = s/|s|,
X = q/r and U = k × X. As in note 102 (3),

    |q−X| + |u−U| + ||s|/r²−1| ≤ C²⁴ p⁶.

## 3. What one outer circuit preserves

Use θ′ = |h|/R². On a subinterval with J ≥ −3 gap/4,
for any arc of at most 2π in θ,

    |J_end−J_start| ≤ C⁶⁰ p⁸.                                      (3)

Here are details of the error budget. Use the B row
of note 102 section 3 with z = P/R as there.
The unit circle substitution made in that row is
valid by (2). In the proof of the row estimates one
can use C⁻¹²⁰ p³ in place of the small parameter η,
since C²⁴ p⁶ ≤ C⁻¹²⁰ p³. Only p ≤ C⁻¹⁶⁰ is needed
in those row estimates. The coefficients there use
upper bounds on |δ|, so that including δ = 0 and
omitting 1/|δ| from C has no cost.

After the oscillatory correction of size ≤ C²⁴ p⁹
to B, the rate differs from the circular mean by
at most C⁴² p¹¹ z³. By note 102 section 4 that mean
is the derivative of Kν(1−3(k·N)²)/(4R³) up to
C²⁰ p¹² z³. Integrate using ∫ z³ dt ≤ C² p⁻³
and multiply by ρ ≤ C. Replacing k by s at either
end costs at most C³⁰ p¹² by (2). This gives (3).

For the eccentricity, let D₂(X,U,k,N) be the
zero-mean primitive of F(T₂) on the unit circle
from note 102. Put

    b_f = b − (γ/R³) D₂.

Over physical time at most seven in the same domain,

    |Δb_f| ≤ C⁶⁰ p⁸,       |b_f| ≤ C³⁰ p⁶.                          (4)

Indeed the first primitive subtraction of note 102
section 3 cancels the whole quadrupole mean-zero
term. The octupole is bounded by C²² p⁸ z⁴
and the remaining error by C⁴² p⁹ z³ plus
C²²(p¹⁰+C²⁴ p¹²) z³. The primitive itself has
norm at most 100 by the integral formula there.

## 4. Two opposite phases

Write x² = 1−(k·N)². In axes with k vertical and
the projection of N along the first axis, take
X = (c,t,0), U = (−t,c,0). The letters c,t stand
for cosine and sine. If x = 0 choose any first axis
in the plane. Then

    D₂ = (c+x² c³, (1−3x²)t−x² t³, 0).

The derivative of this expression under unit rotation
is F(T₂), and its mean vanishes. By the conic identity
and the quadrupole expansion of the potential,

    r−1 = 2D − b_f·X + (γ/R³) [−1+5x²/2−2(X·N)²] + error,
    |error| ≤ C⁵⁵ p⁸.                                              (5)

To verify this, expand r = a(1−|b|²)/(1+b·X) to get
2(ε_inner+1/2)−b·X for r−1, to error at most
100(|a−1|+|b|)². Then use

    ε_inner+1/2 = D + Ψ − γ [1−3(s·N)²]/(4R³).

Replacing Ψ by γ(3(X·N)²−1)/(2R³) costs at most
C³⁵ p⁸. This follows by Taylor expansion of 1/|Y|
over the two displacements of length at most two,
with third derivative bounded by 24/(.99R)⁴ and
the replacement of q by X from section 2.
Replacing s by k costs at most C³⁰ p¹². The remaining
coefficient is

    (3/2) x²(c²−t²) − D₂·X
       = −1 + 3x²/2 − x²(c²−t²),

giving (5). This form of the radial error includes
the inner phase that would disappear in a time mean.

If seven units of physical time are available to
either side inside the subinterval, safety implies
at that instant

    D ≥ γ [1+(k·N)²]/(4R³) − C⁷⁰ p⁸.                              (6)

To see this, freeze the axes at the instant and
compare X to unit rotation from its current value
in that plane. Within seven units k changes by at
most C¹⁶ p⁶ by the torque estimate and N by at
most C⁶ p³ by θ′. The error of the rotating vector
is at most C²⁷ p⁶ by integrating X′=(|s|/r²) k × X
in the rotating frame. Also z changes by at most
C⁶ p³. Sample the comparison circle twice, along
and opposite the first axis. The samples fit within
2π in either time direction. In (5) at these times
restore the frozen directions, D, b_f and z. By
(3),(4) and the stated bounds the error including
(5) is at most C⁶⁸ p⁸. For (3) the angle covered in
seven units is less than one. The term in b_f cancels
between opposite samples. The bracket in (5) becomes
−1+x²/2 at both. Both radii are at least one, which
proves (6).

## 5. Why no circuit fits

Suppose there is a complete circuit with J ≥ −3 gap/4.
Let m be the outer unit spin at its start. The raw
changes of A and h on this circuit are at most
C³⁰ p⁴ and C³² p³ as in note 102 section 5. Thus N
is within C³⁸ p⁴ of the unit vector rotating about
m over one complete revolution. At the angle where
this vector is the initial unit A direction we have

    P/R = (1+A·N) P/Q ≥ 2−C⁸ p

by (2) and section 2. The total physical time of the
circuit is at least 14 by the bound on θ′, so at
least one of the two directions gives seven time
units there. By (6) this requires

    D ≥ 2γ p⁶ − C⁷² p⁷.

But D ≤ 2γ p⁶ − gap/4 by (1) and the lower bound on J.
Since gap ≥ C⁸⁹ p⁷, this is impossible.

Consequently on any connected interval with
J ≥ −3 gap/4 the change in J is below gap/32 by (3).
If J₀ ≥ −gap/2 and there is no breach, J must stay
in this range forever. Hence θ has a finite limit,
which forces R to tend to infinity by bounded velocities
and the positive lower bound on |h|. For J₀ ≤ −gap/8
this contradicts J ≤ −3 gap/32, since B ≥ −K/R and
the correction in J tends to zero.

If J₀ < −gap/2, reaching −gap/4 would require an
interval from −gap/2 to −gap/4 lying in the same
range, impossible. Thus J < −gap/4 throughout the
safe interval. For R ≥ 8 C/gap we have

    J ≥ −λ/R − γ/(4R³) > −gap/4.

It follows that R < 8 C/gap, and r < 4 gives the
diameter claim. For safe intervals of length less than
40 use the same bound on initial R from J₀, then add
at most 80 C² for the change of R. This too fits
inside 16 C/gap including the inner radius. All uses
of continuation above follow from the distance floor.

## 6. Computation for rational data

Use physical positions and velocities with the given
masses, G and cutoff d. The scaled P is the physical
specific outer spin squared divided by G times total
mass times d. Compute (s·N)² by squaring the physical
inner specific spin dotted into the outer displacement,
then dividing by the squared physical outer distance
and by G(m₁+m₂)d. This is rational. The remaining
energy and J comparisons use sums of square roots with
rational coefficients as in note 96. No rounding of
a sign is required.

For example take G = d = 1, masses 1/2,1/2,1, pair
centre at rest at the origin, n = 10¹⁶¹, T = 2n² and

    q = (1+T⁻³,0),     u = (0,1+U/T³),
    Y = (T/2,0),        V = (0,2(1+L/T²)/n).

With χ = 1/2 the exact checks give

| U | L | Result |
| --- | --- | --- |
| 15/2 | 0 | diameter bound until a breach |
| −1/2 | 15/128 | strict breach |
| −1/2 | 1/8 | strict breach or escape |
| 15/2 | 1/8 | outside the energy test |

The tests also check two orientations at the same
three initial gaps and centre energy. A weaker result
at one orientation gives no evidence that the actual
outcomes differ.

## 7. The leading coefficient for equal masses

The coefficient 2γ in the **one circuit obstruction**
cannot be increased by a fixed amount for all equal
pair launches. We show that safe circuits exist at
arbitrarily small fixed excess, even with negative J
of smaller order than P⁻³. This concerns a finite
window. It does not show that these launches survive
forever.

Use the same masses, units and T as in section 6 but
let n grow. Fix a small positive rational h and put

    q = (1+h/T³,0),            u = (0,1+(8−h/2)/T³),
    Y = (T/2,0),               V = (0,2(1+1/(8T²)−1/T³)/n).

Then P/T = 1+O(T⁻²). The inner eccentricity is
(16/T³+O(T⁻⁶),0). The primitive at the initial
phase is (2,0) so b_f = O(T⁻⁶). Direct substitution
gives

    J₀ = −16/T⁴ + O(T⁻⁵),
    D₀ = (2+h/2)/T³ + O(T⁻⁵),    (E+1/2) P³ → 2+h/2.

In particular the possible J drift in a proof of
survival has to be smaller than P⁻⁴. We justify
this independently of the effective estimates in
sections 2 to 5.

Take any fixed positive horizon in the slow angle
τ of note 95. Use a temporary floor 1/2 and stop
also at |b| = 1/4. In the scaled variables p = P^(−1/2),
the proof of note 98 (1) on this fixed window gives

    J_mean = ρ B − ⟨Ψ⟩ = J_mean,0 + O(p⁹),

with Kepler time average at fixed outer data. Indeed
there are O(p⁻³) circuits. Temporary compactness of a
and boundedness of A follow by exactly the first exit
there, since initially a tends to one and |A| tends
to one. The equal mass correction of note 97 (5) as
extended in note 98 gives a vector b_c with

    |b_c−b| = O(p⁶),       |D_c b_c| ≤ const (|b_c|+p⁹),

where D_c is the circuit difference divided by the
τ step. Its initial value is O(p⁹). For this estimate
the leading primitive is evaluated on the unit circle
with the given phase. Its difference from the elliptic
primitive is O(p⁶) in its coefficient by smoothness,
the octupole vanishes, and the subsequent corrections
are O(p⁹). The argument applies with initial a differing
from one by O(p⁶). Iterating the linear growth estimate
on the fixed window gives b_c = O(p⁹), also within
circuits by note 97 section 3. Thus b = O(p⁶).

Energy now gives a−1 = O(p⁶), since B = O(p⁶)
by J_mean. These estimates keep both stopping
conditions strict. They also give

    b_f = O(p⁹),     J − J_mean = O(p¹⁰).

For the first use the same primitive comparison at
each phase. For the second use the circular mean
of the quadrupole, smooth dependence on a and b
and cancellation of the equal mass octupole.
Thus J = −16/T⁴ + o(T⁻⁴) and the angle must reach
the target, since R is bounded above by a constant
times T⁴ while J stays this negative.

The motion is planar. Formula (5), which here follows
directly by the same expansion with a−1,b = O(p⁶),
gives uniformly

    r−1 ≥ (4+h)/T³ − 1/(2R³) + o(T⁻³)
         ≥ (h+o(1))/T³.

The last step uses P/R ≤ 2+o(1) by the conic identity,
the bounded inner spin and B = O(p⁶). Both other gaps
grow uniformly with P. Thus for every fixed τ horizon
there is strict clearance throughout it for sufficiently
large n. The number of complete circuits grows like
P^(3/2). As h can be arbitrarily small, this proves
the stated sharpness for a one circuit exclusion.

## 8. Why the sampled starts need another argument

I checked all 195 indices in
[the long sample](../data/any_start_longer.csv) with
the rational rows selected by any_start_map.draw
using litmas. The generator uses floats to choose the
fractions. All four tests in notes 96, 102 and 103
were inconclusive on those initial rows at d = 1/1000.
Even retesting later cannot bring these orbits into
the required spin range at a state with |s| ≤ 2.

Here is the exact computation for that stronger
restriction. In physical units with G = 1, let M
be total mass and compute the conserved vector

    L_phys = Σ_{i<j} (mᵢmⱼ/M) (qᵢ−qⱼ) × (vᵢ−vⱼ).

For each possible pair of mass sum μ, with inner
and outer reduced masses n,f, use ρ = f/n, K = M/μ.
The squared norm of the scaled total spin is
L² = |L_phys|²/(n² μ d). Since ρ h is the total
spin minus s, at any possible application

    P ≤ 2(L²+4)/(ρ² K).

Evaluating the right side with fractions over all
585 choices gives maximum

    57320760969614924239731609 / 1190869140625000000

at draw 1557 with pair (1,2) in zero-based indexing.
Hence H ≤ 6937. Even the smallest of the three
required lower bounds on H is at least 10¹⁶⁰.
This restriction on the tests is not a fate verdict.
