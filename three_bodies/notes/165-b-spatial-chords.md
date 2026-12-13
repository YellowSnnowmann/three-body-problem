# 165. At most two velocities in space

The two-velocity bound of [note 163](163-b-triangle-fibre.md)
extends to **three dimensions**. Fix the relative positions,
centre energy and angular momentum vector, in the mass and
binding range of [note 80](80-b-triangle-spin.md). At most
two relative velocities can respect the weak floor forever.
This includes tilted motions. There is also a logarithmic
time test to eliminate all but two at a given rational height.

I read [notes 81](81-b-spatial-spin.md), [82](82-b-quarter-turn.md),
[83](83-b-velocity-uniqueness.md), [159](159-b-triangle-margin.md)
and 163. No external source is used. The argument below
compares three finite motions directly. It needs no analytic
velocity series in space. [Chemlean](../b_triangle_chord.chem.py)
checks the one-coordinate square identities. The joins to
the mass norm, spin, differential estimates and finite
exclusion are by hand.

## 1. A difference and a chord

Use the same units and state variables as note 83. Set the
initial triangle plane horizontal and choose the reference
direction for positive normal spin. Positions and spin fix
this frame for all the launches. Any survivor must have
noncollinear positions and nonzero normal spin by note 82.
Write V for the initial centre velocity configuration in
scaled units and J for the horizontal quarter turn, zero on
the vertical axis. A survivor stays in the ball

    |(C,a,c)| ≤ 10⁻¹⁴

of note 83, with strict slack. In its notation

    C = (r−1,u,v−1,Z,Z′),     H = c−T a.

Use L for the duration of a segment in the ball. Reserve T
for the stable matrix. Its companion is U = −2J−T.
The equations have the form

    C′ = B C + f₀,      a′ = T a + H + f₁,     H′ = U H + f₂.

For t ≥ 0 the bounds on exp(tB), exp(tT), exp(−tU) are
20, 2 exp(−t/2), 2 exp(−t/2), respectively. The first
is from note 83. The others follow from note 159 section 2
since −U = Tᵀ on the horizontal shape plane.

Consider either a difference between two such solutions
or the defect of one from a convex combination of two others,

    ΔF = F₂ − (p F₁ + q F₃),        p,q ≥ 0,   p+q = 1.

Here F may be a state, a forcing or a launch quantity.
Use the latter notation in the three-solution case only.
At time zero Δa = 0. Equal positions and angular momentum
give equal initial vertical velocities and

    r Δv = −⟨Ja,ΔH⟩,

as in note 83. The initial radial speed u is free. Thus

    |ΔC(0)| ≤ |Δu(0)| + |ΔH(0)|,
    |ΔV| ≤ |Δu(0)| + 2 |ΔH(0)|.                                (1)

These identities concern the common initial frame. Later the
three rotating frames may have different angles. Only the
angle-independent reduced equations are compared at those times.

## 2. Propagation of the defect

For γ equal to 1/8 or 1/4 write [F] for the supremum of
exp(−γt)|F(t)| on [0,L]. Set

    N = max([ΔC],[Δa],[ΔH]),     Q = maxᵢ [Δfᵢ],
    e = exp(−γL) |ΔH(L)| ≤ 7 · 10⁻¹⁴ exp(−γL).

The last inequality uses ‖T‖ ≤ 2.25 and the ball bound.
Integrate the H equation backwards and the other two
forwards. With (1) this gives

    [ΔH] ≤ 2 e + 8 Q,
    [Δa] ≤ 4 ([ΔH]+Q),
    [ΔC] ≤ 20 (|Δu(0)|+[ΔH]) + 160 Q,
    N ≤ 20 |Δu(0)| + 40 e + 320 Q.                             (2)

Indeed the weighted backward kernel is bounded by
2 exp(−(1/2−γ)t) at lag t. The forward kernels use rates
1/2+γ and γ.

Let η = 10⁻⁸. For two solutions use γ = 1/8.
Then Q ≤ η N by note 83. For the chord use γ = 1/4.
Let N₁₃ be the preceding two-solution norm with γ = 1/8
between the outside solutions. Then

    Q ≤ η N + B₁,       B₁ = 10⁶ p q N₁₃².                      (3)

First compare the middle state with the interpolated state,
which is in the ball by convexity and linearity of the
coordinate change. For the remaining difference use linear
interpolation of each nonlinear term on the segment. The
second derivative in the maximum norm of (C,a,H) is at most
2 · 10⁶ by the calculation of note 83 section 2. Indeed the
force and other terms cost at most 10⁴+1000 before changing
coordinates. Recovery costs a factor six for each input,
and formation of the output costs at most four. The chord
error is therefore at most 10⁶ p q times the squared state
difference, by Taylor expansion at the interpolated state.
The weight at 1/4 absorbs the two weights at 1/8 exactly.

Taking B₁ = 0 for a difference, (2) and (3) imply

    N ≤ 21 |Δu(0)| + 41 e + 321 B₁,
    |ΔV| ≤ 2 |Δu(0)| + 5 e + 17 B₁.                            (4)

For the second line use (1), the first line of (2) and
Q ≤ η N + B₁. The small factor on B₁ in this line matters
when comparing the kinetic energies.

## 3. Three separated velocities are impossible

Suppose the three initial velocities are pairwise at mass
distance at least s, where 0 < s ≤ 1. Take L so large that

    exp(−L/8) ≤ s².

By (4) for differences the three u values are distinct
and separated by at least s/3. Order them u₁ < u₂ < u₃
and take the weights with p u₁ + q u₃ = u₂. Put

    b = (u₂−u₁)(u₃−u₂) = p q (u₃−u₁)² ≥ s²/9.

Equation (4) first gives N₁₃ ≤ 22 (u₃−u₁). Now Δu(0) = 0
for the chord. Thus B₁ ≤ 484 · 10⁶ b and

    |V₂ − p V₁ − q V₃| ≤ 10¹⁰ b.                               (5)

Use the initial position Q₀ and subtract JQ₀ from each Vᵢ.
The resulting three vectors have the same squared mass
norm since the kinetic energies and the normal components
of angular momentum agree. Their norms are below 5 · 10⁻¹⁴
by the ball bound. Indeed their components in the initial
frame are u, v−r, c and the vertical velocity. Subtract
the squared norm of their convex combination of endpoints
from the common squared norm. By the chord identity this gives

    p q |V₃−V₁|² ≥ b.

Here projection on the common radial axis gives the inequality.
On the other hand (5) and the difference of squares bound
this same number by 10⁻¹³ · 10¹⁰ b, a contradiction.

For any three distinct putative survivors choose s as the
minimum pair distance in velocity space capped at one.
They would supply such segments for every L. This proves
the assertion for arbitrary real data. The planar examples
of note 163 also embed in space, so two is sharp.

## 4. A rational horizon

For unscaled relative entries from body zero of denominator
at most D one can take

    s² = min(1, d/(10 G M D⁴)),

where d is the physical floor and M is total mass. Indeed
at least one component differs by at least D⁻² and the pair
weight is at least 1/10. Choose any positive integer n with
2⁻ⁿ ≤ s² and use L = 8 n. As in note 83 section 4, test
for an exit above norm 10⁻¹⁵ or certify a segment below
10⁻¹⁴ using refining interval integration. Every survivor
must pass by the smaller a priori bound of note 83. Three
distinct passes at fixed positions, energy and angular
momentum vector are impossible by section 3. These finite
tests may still leave either of two individual rational
launches undecided. This argument does not classify
velocities outside the binding band.
