# 90. The phase at a distant turn can decide a hit

There is a scale at which the position of the binary on
its ellipse matters even for very distant returns. Suppose
the third body turns at radius T, the osculating inner
pericentre misses the hit floor by order T⁻³ and the
leading averaged torque at the turn is small. On the
time scale T around this turn, **a quadratic in time**
gives the limiting minimum clearance. The intercept knows
the binary phase. The linear coefficient knows which end
of the pair carries the larger mass.

For a positive quadratic coefficient and a strict sign
the result decides clearance on both sides of the turn
down to a fixed large radius. It also applies separately
to each side. Section 7 gives rational launches with the
same negative energy and angular momentum where just one
of the two has a hit on the forward leg.

I read the force estimates in [note 41](41-b-matched-limits.md),
the averaging arguments in [note 87](87-b-grazing.md), the
turn constraint in [note 88](88-b-grazing-transition.md)
and the angle argument in [note 89](89-b-binary-clock.md).
No external source is used. The estimates, integrations,
limits and joins to [the scalar checks](../b_turn_phase.totum.py)
and [the rational examples](../../tests/test_b_turn_phase.py)
are by hand. The result is asymptotic. It does not give
a numerical cutoff on T.

## 1. The result

Use G times total mass one and the variables of note 87
without length normalization. Take q = position of body
two minus position of body one. Write κ for the mass
fraction of the pair, μ for that of the third and

    α = m₁/(m₁+m₂),       β = 1−α,      δ = α−β.

Work with a sequence of states at t = 0 with R = T tending
to infinity, R′ = 0 and bounded outer spin h. The masses
and d > 0 are fixed. Suppose the inner elements converge
to an ellipse of semimajor axis a, eccentricity 0 < e < 1
and pericentre d. Take limits of the directions, h and
binary phase, passing to subsequences if necessary.
A subscript T means evaluation at the turn. Put

    ε = |u|²/2 − κ/r,     s = q × u,     J = |s|² − 2κd − 2d²ε.

Let i point to periapse, j = (s/|s|) × i, N = Y/R,
X = N·i, Y₁ = N·j and D = h × N. Form

    F = X Y₁,          b = (D·i) Y₁ + X (D·j),
    C = 15 μ |s| a² e²,
    Q = (15/8) μ δ |s| a³ e Y₁
        [4+3e² − 5X²(1+6e²) − 5Y₁²(1−e²)].

Without subscripts use limiting values in the following
test. Let H be the periodic primitive specified in section
2 at the limiting binary phase. Suppose

    T³ J_T → A,        T F_T → f.

Define

    P(z) = A − H + (C f + Q) z + C b z²/2.                        (1)

For any fixed real z there are actual pericentre passages
at times zT + O(1). At all such passages,

    T³ J → P(z),          T³ (r−d) → P(z)/(2κe).                  (2)

If P takes a negative value, there is a strict hit.
If b > 0 and the minimum of P is positive, all gaps stay
strictly above d on the whole distant visit between the
two crossings of a sufficiently large fixed radius S,
for all large T. These statements hold separately on the
two half lines z ≥ 0 and z ≤ 0 for the corresponding
half visits. For a negative value at zero, use a nearby
point strictly on the desired side.

In particular for a sequence of safe returning visits
as in note 88 with T³ J_T bounded above, T F_T must be
bounded. At every subsequential limit with b > 0,

    A ≥ H + (C f + Q)²/(2 C b).                                    (3)

If b = 0, one needs C f + Q = 0 and A ≥ H. The negative
case b < 0 cannot occur. These restrictions use actual
safety on both sides of the turn. For b > 0 the equality
case in (3) is left open.

## 2. The primitive and the unequal mass term

The force on the binary beyond the central term is

    U = μ [g(Y−αq)−g(Y+βq)],        g(v) = v/|v|³.

Set l = N·q. On bounded inner ellipses its expansion is

    U = U₂/R³ + U₃/R⁴ + O(R⁻⁵),
    U₂ = μ(3l N−q),
    U₃ = μ δ [(15l²−3r²)N/2−3l q].

This follows by expanding (1−2x l + x²r²)^(−3/2) at
x = 0 for x = α/R and −β/R. Put

    Gₖ = 2s·(q × Uₖ) − 2d² u·Uₖ,       k = 2,3.

Then J′ = G₂/R³ + G₃/R⁴ + O(R⁻⁵). In a Kepler time
average with N fixed, the second term of each Gₖ averages
to zero since the Uₖ are gradients in q. Their potentials
are μ(3l²−r²)/2 and μδ(5l³−3lr²)/2 respectively.

The mean of G₂ is C F by note 87. Define H for any
instantaneous ellipse and N by integrating G₂−C F along
that Kepler orbit **from periapse to the current phase**
in physical time. The result is periodic, independent
of the number of turns used. Define H₃ the same way
with G₃ and its mean. These primitives vanish at every
periapse. They are smooth with bounded derivatives on
compact sets of elliptic elements away from e = 0,1.
Indeed parametrize q by its two components

    x = a(cos η−e),     y = a√(1−e²) sin η,

and integrate with dt/dη = √(a³/κ)(1−e cos η).
The full integral of each centred expression is zero
for every parameter, so derivatives agree across the
phase cut too. The components of q recover cos η and
sin η smoothly. This construction works in space.

For G₃ the two nonzero third moments are

    Ux = mean(x³) = −5a³ e (3+4e²)/8,
    Vx = mean(x y²) = −5a³ e (1−e²)/8.

Use the weight 1−e cos η, the cosine moments 1/2 and
3/8 at powers two and four, and parity for odd sine
powers. Thus the mean of G₃ divided by μ |s|, without
dividing by the possibly zero mass difference, is

    δ Y₁ [15(X²(Ux−2Vx)+Y₁² Vx)−3(Ux+Vx)].

Multiplying back gives exactly Q above.

## 3. The exterior calculation with its endpoint terms

Continue under Newton's equations even after a breach of
d for this calculation. Choose a compact neighbourhood
of the limiting inner elements still away from zero
spin, circularity and zero binding. Allow an extra unit
in the outer spin bound. Up to a first exit while R ≥ S,
use w = −R′. As in note 41,

    w′ = Λ/R²,      Λ = 1 + O(1/R),      1/2 < Λ < 2.

Indeed the acceleration of the third body relative to
the pair centre differs from −N/R² by O(R⁻⁴) since the
first moment about the centre vanishes. The centrifugal
term is |h|²/R³. Hence the turn is a strict maximum and

    d(1/R)/dw = w/Λ,
    1/T + w²/4 ≤ 1/R ≤ 1/T + w².

Throughout write W = 1/T + w². The inner elements
excluding phase, and h, have derivatives O(R⁻³) in
physical time by the same force estimates. Thus they
differ from the turn data by O(|w| W). This excludes
a first exit for S sufficiently large, since |w| ≤ 2/√S.
Both crossings of S occur in finite time by the radial
acceleration bound and positive gaps give continuation.
Throughout the visit we have

    N = N_T + w D_T + O(w² + |w| W),

by integrating dN/dw = (h × N)/Λ. This gives
F = F_T + b_T w + O(w² + |w| W).

Along the actual solution,

    H′ = G₂−C F + O(R⁻²),        H₃′ = G₃−Q + O(R⁻²).

Indeed in the Kepler part of the vector field these are
the defining primitive identities. The perturbation in u′
is O(R⁻³) and N′ is O(R⁻²). Subtract the weighted primitives
to obtain

    K = J − H/R³ − H₃/R⁴,
    K′ = C F/R³ + Q/R⁴ + O(R⁻⁵ + |w| R⁻⁴).                      (4)

The last term includes the derivatives of the weights.
In particular at a pericentre K equals J exactly.

## 4. Times of order T

On |t| ≤ M T for any fixed M the preceding estimates give

    w = t/T² + O_M(T⁻²),            R = T + O_M(1),
    C = C_T + O_M(T⁻²),            Q = Q_T + O_M(T⁻¹),
    F = F_T + b_T t/T² + O_M(T⁻²).

For example up to R = T/2 one has |R″| ≤ 8/T², which
keeps R within 4M² of T on this interval, and then
w′ = T⁻² + O_M(T⁻³). Integrating (4) to t = zT + O(1)
gives, with the bounded time offset allowed in the error,

    T³ K(t) = T³ J_T − H_T + C_T T F_T z
              + C_T b_T z²/2 + Q_T z + O_M(|F_T| + 1/T).          (5)

The eccentric anomaly continues increasing at a rate
bounded below. Its Kepler derivative has this property
on our compact set, and the perturbation is O(R⁻³) by
the smooth phase coordinates in section 2. Thus there
is a pericentre within bounded time on either side
of every indicated time. At each such passage r is
the osculating pericentre, and the factorization

    J = κ(r−d)(2−(r+d)/a)

there has final factor tending to 2e. This proves (2).

For a safe sequence with T³ J_T bounded above, note 89
bounds it below, since the axes stay bounded and so do
the velocities. Apply (5) at z = ±1 **before** assuming
a bound on T F_T. Both left sides are nonnegative at
the chosen passages, H_T is bounded, the error is bounded
and C_T stays positive and bounded below. Thus T F_T
is bounded. Passing to convergent subsequences proves
the necessary conditions by minimizing the quadratic.

## 5. Why a positive minimum suffices through the crossings

Assume b > 0, T F_T bounded and T³ J_T bounded.
Return to w and W of section 3. By (4),

    dK/dw = C_T b_T w/(RΛ) + O(W²).

Indeed F_T = O(1/T), the remainder in F is O(W)
and C−C_T = O(|w|W). Both signs of w give the same
lower bound after integrating from zero. For some
constant k > 0 independent of T and S sufficiently
large, use 1/(RΛ) ≥ W/8 to obtain

    J ≥ k w² W − O(|w| W² + W³).

Here K(0) = O(T⁻³) and the endpoint primitives cost
O(W³). The ratio of the first error to w² W is
W/|w| = 1/(T|w|) + |w|, and that of the second is
its square. Choose L large, then S large. We have
strict J > 0 wherever L/T ≤ |w| ≤ 2/√S on the visit.
Take the neighbourhood in section 3 small enough that
a > d throughout. The spin identity at the osculating
pericentre now implies r > d everywhere on this part.

The remaining region |w| ≤ L/T lies in |t| ≤ 2LT
because w′ ≥ 1/(2T²). On this fixed range of t/T,
(5) converges uniformly to (1) at all pericentres.
If P is strictly positive on the half line in question,
it is positive with room to spare on the corresponding
compact interval. Include a small extension at both ends
by continuity, in particular just across t = 0. Thus all
pericentres there have r > d for large T. Between two
pericentres the minimum is at an endpoint. Indeed r′
has the sign of sin η by the osculating ellipse identities,
and η increases strictly. The extensions contain at least
one passage each. This covers the whole interval, including
a possibly incomplete revolution at the turn. The other two
gaps exceed d by the bounded pair size and R ≥ S.

## 6. Periapse or apoapse at the turn

Take G = 1, masses 1/12, 1/6, 3/4 and binary centre and
velocity zero at the turn. Use planar data with

    κ = 1/4,    μ = 3/4,   d = 2/5,   e = 3/5,   i = (1,0),
    g = 1+c/T³,        a_T = g².

Take any sufficiently large integer T. At the turn use
either periapse or apoapse with the following relative data.

| Phase | q | u |
| --- | --- | --- |
| Periapse | (2g²/5,0) | (0,1/g) |
| Apoapse | (−8g²/5,0) | (0,−1/(4g)) |

The first two positions are −βq and αq, and similarly
for velocities. Both have the same osculating ellipse
and specific spin 2g/5 along the positive normal. For
either choice,

    J_T = κ d (a_T−1) (2−d−d/a_T),       A = 6c/25.

The centre energy is strictly negative for all large T
since the inner binding tends to a positive constant
and the outer speed will be 1/T. Taking distances divided
by 400, velocities multiplied by 20 and time divided by
8000 gives rational starts at the original floor 1/1000.

First use c = 1 and Y = (T,0), V = (0,1/T).
Then f = 0, b = 1, Q = 0. At periapse H = 0. For
apoapse integrate the two parts of G₂ separately.
The torque part is −6μ|s| xy. With v = cos η, the
integral of xy from periapse to apoapse is

    a²√(1−e²) √(a³/κ) I,
    I = ∫₋₁¹ (v−e)(1−e v) dv = −8e/3.

Use |s| = √(κa(1−e²)). For the work part take the
difference of the endpoint potentials from section 2.
Since d = a(1−e) at the limit, this gives

    H = μ a⁴ [−6(1−e²) I − 8e(1−e)²]
      = 8 μ a⁴ e (1−e)(1+3e) = 504/125.

Thus A = 6/25 lies strictly between the two intercept
corrections. Starting at periapse gives clearance through
both crossings of S. Starting at apoapse gives a hit on
each side of the turn on the continued motion. This
occurs even though the instantaneous pericentre at the
turn exceeds d in both cases.

## 7. Equal energy and spin, different forward outcomes

Now use periapse in both cases, c = 1/40 and for each
sign σ = ±1 set

    Y = (0, σ T),        V = (σ/T, 0).

Reflecting the third body across the first axis preserves
both its distances to the pair. The centre kinetic energy
is unchanged and h is the negative unit normal in both
cases. Thus both E and total angular momentum agree
exactly. Again f = 0 and b = 1. The quadratic terms of
the two tidal potentials agree for every q since N changes
sign. But δ = −1/3 and the mean of G₃ changes sign.

    A = 3/500,       H = 0,       C = 81/50,
    Q = σ μ δ |s| (15/8) e (8e²−1) = −σ 423/2000.

We have 0 < A < Q²/(2C). Hence on z ≥ 0 the positive
ray gives a strict hit near time (−Q/C)T, while the
negative ray gives strict clearance all the way down
to S. On the past half the roles reverse. Here the
time formula locates a passage below d, without specifying
the first one.

The tests check the coefficients and example fractions.
The dynamical conclusions use sections 1 to 5. The same
level and leading tide therefore cannot by themselves
decide safety on the forward leg. Nothing here yet bounds
the next turn after the close encounter.
