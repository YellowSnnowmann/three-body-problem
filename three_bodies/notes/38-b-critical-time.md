# 38. How the time to turn diverges at the escape threshold

Here is a proposed extension of [note 16](16-b-radial-graph.md).
For arbitrary fixed positive masses in two or three dimensions
there is a continuously differentiable energy coordinate **across**
the parabolic transition, for sufficiently distant outgoing
sections and a compact set of nonradial elliptic binaries. We get
the leading derivative of the time to turn and of the binary
phase count, including for arbitrarily long ascents with the
masses fixed. No small mass ratio or near-circularity is needed.

I read the relevant parts of [notes 15](15-b-excursion.md), 16,
[23](23-b-long-flight.md), [26](26-b-uniform-twist.md) and
[29](29-b-threshold.md). No outside paper is used in this
argument. This is a hand proof for review. The last two
identities in [b_transit.totum.py](../b_transit.totum.py) check
scalar steps. The ODE, uniform estimates, differentiation and
limits are joined by reading. No effective section size for these
estimates is claimed. The finite boxes in [note 37](37-b-transit.md)
do not rely on this argument.

## 1. A quantity defined on both sides

Use units with G times the total mass equal to 1. The pair
has relative state y = (q,u), Kepler constant κ and specific
energy I = |u|²/2 − κ/|q|. Let n,f be the inner and outer
reduced masses. For outer displacement Y and velocity V take

    Y = S ξ,    V = ζ/√S,    r = |ξ|,    p = dr/dτ,
    t = N τ,    N = S^(3/2),    h = ξ ∧ ζ.

Here t is physical time in the chosen units. Use initial data

    ξ₀ = e,      ζ₀ = x e + b/√S,      |e| = 1,    b·e = 0,
    1 ≤ x ≤ 2.

Take b bounded and y₀ in any compact subset of I < 0,
|q ∧ u| > 0. Enlarge the compact ranges slightly when taking
derivatives. All uniform constants below may depend on the
ranges and masses. Variations are with respect to y₀,e,b,x in
smooth charts at fixed S. Primes denote τ derivatives.

Put B = |ζ|²/2 − 1/r. Stop at the first maximum of r or take
the limit at infinity on an unending ascent. Write F for B at
this endpoint. Then for sufficiently large S,

    F = x²/2 + |b|²/(2S) − 1 + O(S⁻²) in C¹.                    (1)

Negative F means return, zero means parabolic escape and positive
F means escape with speed to spare. In particular the unique
critical x = x* is C¹ in all the other data. On the returning
side put β = −F > 0, let M be the maximum scaled radius and T
the scaled time to it. As β tends to zero at fixed large S,

    β M → 1,                       β² DM − DF → 0,
    β^(3/2) T → π/(2√2),            β^(5/2) DT − 3π DF/(4√2) → 0.  (2)

D denotes the whole differential. There is no differentiation
of an unspecified little-oh term in (2).

## 2. Uniform estimates on an ascent

The exterior bounds of notes 15 and 16 apply after increasing
S. In particular y stays in a common compact nonradial elliptic
set even through re-entry on returning trips. To recall why,
the initial total energy is n I₀ + O(1/S), uniformly negative.
The potential of the third body is O(1/S) while |q| is bounded,
so the energy prevents a first exit through a sufficiently large
pair radius. The total angular momentum is bounded. The inner
angular momentum is bounded above by the pair energy inequality.
Thus h = O(1/√S). The radial acceleration estimate below then
bounds the integral of the torque as in note 15, giving physical
spin loss O(S^(−3/2)). This preserves a positive spin floor and
prevents collision. The argument is a first-exit argument, with
constants independent of the duration.

In these units

    ξ' = ζ,     ζ' = −ξ/r³ + W,    B' = ζ·W,
    dy/dt = H(y) + (0,U),         E = n I + (f/S)(B − Ψ),

where H is the inner Kepler field and Ψ is the excess positive
potential in scaled outer units. Uniformly, with partial derivatives
in y costing a constant and in ξ costing an extra 1/r,

    W = O(S⁻² r⁻⁴),    Ψ = O(S⁻² r⁻³),    U = O(S⁻³ r⁻³).

These estimates follow by Taylor expansion as in note 37, since
the weighted first displacement is zero. All perturbations
depend only on positions. Consequently

    p' = −g/r²,   g = 1 − |h|²/r − r² W·ξ/r = 1 + O(1/(Sr)).

In particular p decreases until a turn. If there is none,
r grows without bound. Use M = ∞ in this case. Integration
from the endpoint gives

    p² = p_end² + 2(1/r−1/M)(1 + O(1/(Sr))).

On r ≤ M/16 we have r p² ≥ 9/5 for S sufficiently large.
On the remaining part of a finite leg the time is O(M^(3/2)),
by integrating 1/√(1/r−1/M). Hence τ ≤ C r^(3/2) everywhere
and, for L ≥ 1 and j > 3/2,

    ∫_(r≥L) r^(−j) dτ ≤ C_j L^(3/2−j).

Also ∫_(r≥L) |ζ| r^(−j) dτ ≤ C_j L^(1−j) for j > 1 by
|ζ| ≤ p + C/r. In particular the change of B is O(S⁻²).
At a turn F = −1/M + |h|²/(2M²) < 0. At infinity it is
p_end²/2. This proves the sign assertions and the value part
of (1).

## 3. Growth of derivatives at fixed time

Use δ for a unit input variation, with the endpoint time
**held fixed** when varying a state. Work on any finite prefix
of the ascent. We prove

    |δξ| ≤ C r^(9/4),    |δζ| ≤ C r^(3/4),    |δy| ≤ C(1+t).      (3)

Temporarily assume |δB| ≤ C₀, where C₀ exceeds the initial
uniform bound by 1. Use A and Y₁ for the suprema on the prefix
of |δξ|/r^(9/4) and |δy|/(1+t). Energy conservation gives

    |δI| ≤ C(1 + C₀/S + S⁻³ A + S^(−3/2) Y₁).

For the inner motion use Φ(θ,y), unforced Kepler motion through
a fraction θ of the period, as in note 16 section 3. It is
one-periodic in θ, smooth with bounded derivatives on this
compact set, including at circular states. Write
ω(I) = (−2I)^(3/2)/(2πκ) and set

    P(θ,t) = Φ(θ,y(t)),    G(θ,t) = D_yΦ(θ,y(t))(0,U).
    (∂t − ω ∂θ) P = G.

The identity follows from composition of the unforced flow.
Differentiate in the initial state and integrate along
θ̇ = −ω. Taking the supremum in θ includes θ = 0, so

    |δy(t)| ≤ C(1 + ∫₀ᵗ |δI| ds)
        + C S⁻³ ∫₀ᵗ (r⁻³ |δy| + r⁻⁴ |δξ|) ds.

Here s is physical time. Divide by 1+t. The first perturbation
costs at most C S^(−3/2) Y₁ by section 2 and the second at most
C S⁻³ A. Thus Y₁ ≤ C(1 + S⁻³ A) for sufficiently large S.

For the outer variation the Kepler force derivative has norm
2/r³, so

    |δξ''| ≤ 2.1 r⁻³ |δξ| + C S^(−1/2) Y₁ r^(−5/2).

On r ≤ M/16, (r^(9/4))'' ≥ (5/2) r^(−3/4), since
r p² ≥ 9/5 and g ≤ 11/10. A large constant times
(1 + S^(−1/2) Y₁) r^(9/4) dominates the initial position and
speed norms by its value and slope. Its second derivative
strictly dominates the right side with that function substituted.
Integrate twice up to a supposed first contact. Integrating once
using dτ ≤ C √r dr also gives the velocity bound in (3) with
the same factor 1 + S^(−1/2) Y₁.

On M/16 ≤ r ≤ M, scale time by M^(3/2), δξ by M^(9/4)
and δζ by M^(3/4). The resulting first-order inequality has
bounded linear coefficients, a forcing bounded by C S^(−1/2) Y₁
and bounded duration. Gronwall gives the same estimates there.
If M < 16 start this argument at time zero. Consequently
A ≤ C(1 + S^(−1/2) Y₁). Combining with the inner estimate gives
(3) with constants independent of the prefix.

In δB' the three terms are bounded respectively by

    C S⁻² r^(−13/4),   C S⁻² |ζ| r^(−11/4),
    C S^(−1/2) |ζ| r^(−5/2).

By section 2 the integral on r ≥ L costs O(S^(−1/2) L^(−3/2)).
This strictly improves the temporary bound for S sufficiently
large. Continuity closes the argument on every prefix.

## 4. Crossing the parabolic boundary in C¹

For smooth χ equal to 1 up to 1 and 0 from 2 onwards, replace
the work in F by ∫ χ(r/L) B' dτ up to the same endpoint.
This gives a C¹ function locally at every input. A finite turn
is transverse because p' < 0. An infinite ascent crosses 2L
transversely and the integral can locally be stopped there.

When differentiating, the term from the cutoff costs
O(S⁻² L^(−7/4)) by (3) and section 2. At a turn,
|ζ| ≤ C/(√S M), |δp| ≤ C M^(3/4) and the variation of the
event time is O(M^(11/4)). Thus the moving upper limit costs
O(S^(−5/2) M^(−9/4)). For differences of two cutoffs this term
is absent below the smaller cutoff. Together with the tail
estimate of section 3 this gives uniform C¹ convergence to F.
In particular the fixed-time variation δB on a returning ascent
differs from δF by O(S^(−1/2) r^(−3/2)).

Here is the cancellation that sharpens the bound to (1).
Write a(t) = ∫₀ᵗ δω ds. The transport equation implies

    (∂t − ω ∂θ)(δP − a ∂θP) = δG − a ∂θG.

The right side is bounded by
C S⁻³ [r⁻³(1+t) + r⁻⁴ |δξ|]. Its physical-time integral costs
O(1 + log r), using section 2 on successive dyadic intervals.
At θ = 0 this gives

    δy = (a/ω) H(y) + O(1 + log r).

Set λ = a/(N ω). Then |λ| ≤ C r^(3/2), |λ'| ≤ C, since
|dω/dt| ≤ C S⁻³ r⁻³. As W depends only on positions,

    D_y W δy = λ (W' − D_ξ W ζ) + O(S⁻² r⁻⁴ (1+log r)).

Integrate λ ζ·W' by parts. The boundary term λ ζ·W,
and the integrals of λ' ζ·W, λ ζ'·W and λ ζ·D_ξ W ζ
are all O(S⁻²) by section 2, |ζ| ≤ C and |ζ'| ≤ C/r².
This replaces the only S^(−1/2) cost in section 3. Passing
to the endpoint, including its time correction, proves (1).
In particular F_x = x + O(S⁻²) is positive. The endpoint signs
at x = 1 and 2 and the implicit function theorem give the
claimed graph.

## 5. Differentiating the time to turn

In this section S is fixed and M tends to infinity. All little-oh
estimates are uniform on the chosen compact families. First

    |δh| ≤ C(1 + log r)

at fixed time. Differentiate h' = ξ ∧ W and use (3). The
integrand is bounded by C(r^(−7/4) + r^(−3/2)), giving the
claim by dyadic summation. At the maximum the event correction
is O(M⁻³ M^(11/4)), so the same estimate holds there. The
formula for F at a turn now gives both assertions for M in (2).

For the time calculation use a reference radial Kepler ascent
with binding β and speed p_K(r) = √(2/r−2β). On each reference
trajectory make a cut at c = M/2. **Freeze c** in all derivatives
at this trajectory. The time for the radial model from radius
zero to its maximum is π/(2√2 β^(3/2)), by the integral of
note 37. Starting instead at 1 removes a bounded term with
bounded derivative. We compare values up to o(M^(3/2)) and
differentials up to o(M^(5/2)).

**From 1 to c use radius as clock.** Throughout this range
both p and p_K are comparable to r^(−1/2). Furthermore p/p_K
tends uniformly to 1 as r grows, by section 2 and
β = 1/M + O(M⁻²). The change of clock contributes
δτ|r = −δr/p = O(r^(11/4)). As B' = O(r^(−9/2)) on returning
ascents, the derivative of B at fixed radius is δF + o(1)
as r grows, by section 4. The angular momentum derivative at
fixed radius is still O(1+log r). Consequently

    δ(p²/2)|r = δF + o(1),     δ(1/p)|r = −(δF + o(1))/p³.

The model has the same expressions without the little-oh terms.
Integration gives the claimed errors on this part, since
∫₁ᶜ r^(3/2) dr = O(M^(5/2)) and all contributions on fixed
compact radius intervals are bounded.

**From c to the maximum use p as clock.** The time is

    ∫₀^{p(c)} r²/g dp.

At fixed p the event time derivative costs O(M^(11/4)) by
(3) and |p'| comparable to M⁻². Thus again δB|p = δF + o(1)
and δh|p = O(1+log M). From B = p²/2 + |h|²/(2r²) − 1/r,

    δr|p / r² = δF + o(1).

Also δg|p = o(M). Indeed the derivative of |h|²/r costs
O(1 + log(M)/M). For the force term, the position derivative
costs O(M⁻³) times the variation of ξ at fixed p, at most
O(M^(9/4)) by (3) and the event correction. The inner term
costs O(M⁻²) times O(M^(11/4)), again o(M).

On this interval r is uniformly asymptotic to
r_K(p) = 1/(β+p²/2), since B−F = O(M⁻³) by work integration.
Thus the integrand differs from r_K² by o(M²), and its
differential from 2 r_K³ DF by o(M³). The interval length is
O(M^(−1/2)). The two upper endpoints differ by o(M^(−1/2))
and their differentials by o(M^(1/2)) from the first part.
The model formulas remain bounded by the same orders on the
union of the two intervals. The endpoint terms in the time
derivatives are c² δp(c)/g(c) and c² δp_K(c), differing by
o(M^(5/2)). This proves the time comparisons and hence (2).

## 6. Consequences for successive turns

The scaled gap x*−x and β are comparable by (1). Thus in the
near-threshold band the maximum is comparable to 1/(x*−x)
and the time to re-entry to (x*−x)^(−3/2). In fact the descent
has the same leading time as the ascent by the radial estimate
of section 2 integrated backwards from the maximum. One can
split off a fixed radius interval and make the relative error
on the rest arbitrarily small. These are sharper than the
cubic deadline in note 16. For a negative-energy orbit satisfying
NOHIT, note 16 section 6 supplies compact crossing ranges;
take a common sufficiently large section for the three pairs.
An ascent with x ≤ 1 turns at bounded radius by the acceleration
estimate of section 2 with g close to 1. One with x ≥ 2 escapes
on the same comparison, using the uniform exterior bounds for
the actual orbit. Thus all unbounded returns must sample the
band covered here, possibly with different far bodies.

There is also a phase count with a definite twist. Let

    P = ∫₀^{NT} ω(I(t)) dt

be the number of elapsed instantaneous Kepler periods up to
the maximum, without reduction modulo one. Then

    β^(5/2) DP − (3π N/(4√2)) ω(E/n) DF → 0.

Indeed the integral of δω at fixed time costs O(NT) by section
3. The upper endpoint contributes N ω(I_end) DT, with
I_end − E/n tending to zero by the energy formula. This counts
periods. It does not assert that the full return map is a
one-dimensional twist map.

Along any smooth one-parameter family crossing the graph
transversely, P is strictly monotone near the crossing on the
returning side. On the strip δ ≤ β ≤ 2δ the lengths in the
parameter of full single-period intervals of P are bounded above
and below by positive constants times δ^(5/2). The number of
such intervals is comparable to δ^(−3/2), by the mean value
theorem. This holds without adjusting masses as δ shrinks.

The missing step remains the **next interior passage**. No
estimate here keeps its outgoing image a fixed distance from
the graph, or shows that a given fraction lies on a sequence
of images approaching it.
