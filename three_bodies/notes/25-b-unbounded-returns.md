# 25. The same launch curve also gives unbounded returns

Fix one of the rational systems in [note 24](24-b-steering.md).
On the very same line of launch data one can choose a computable
parameter for which the third body goes arbitrarily far out, returns
every time, and no distance ever reaches 1/1000. One can do this
arbitrarily close to a computable bounded parameter. The masses,
positions, energy and angular momentum are identical in the two cases.

This gives an obstruction to algorithms for **computable** inputs,
even under the promise of no hit and no escape of either kind. The
parameters are given by arbitrarily accurate approximation programs.
There is still no conclusion about deciding the problem when all
inputs are handed over as fractions.

This is a hand argument for review. It uses the force and phase
equations of [note 23](23-b-long-flight.md), the steering and search
in note 24 and the approximation idea of [note 5](5-is-there-a-method-for-every-start.md),
sections 1 and 2a. I read those parts. No external paper is used.
The limiting and computability arguments are not checked by a program.
In particular I do not assume any uniform derivative estimate from
note 23 as the maximum radius tends to infinity at fixed masses.

## 1. Crossing from return to escape

Use the same β,S,λ,ε as in notes 23 and 24, increasing S and decreasing
the mass parameters in that order as necessary. The estimates here
are uniform on the allowed region for z. Consider **any continuous
arc** of outgoing states at R = S, parametrized on a closed interval,
with z allowed by note 24 section 4 and

    −3β ≤ b ≤ 3β,       b = 2β at one end, b = −2β at the other.

Call the end with b positive the left end. The arc need not be a graph.
Note 24 section 6 gives such an arc from any outgoing graph of
that note, by extending a returning child through b₂ = −2β.
The strict inequalities at the phase window endpoints give room
to extend a little past both values. The region for z is respected
across the whole extension by the same field estimate.

Here are estimates valid throughout an arbitrarily long returning
flight. Use physical time, p = R' and the notation of note 23.
In the exterior, while the elements remain in fixed enlarged collars,

    −2K/R² ≤ p' ≤ −K/(2R²),     |V| ≤ |p| + C/R,
    |b'| ≤ C |V|/R⁴,            |h'| + |z'| ≤ C ε/R³.

Indeed (3) of note 23 gives these bounds, using |V| bounded and
|A| near 1. For the latter, |A|² = 1 + 2B h²/K², B = −ε b.
The factor 1/λ in z cancels the corresponding factor in the
inner perturbation. The constants can be chosen uniformly in the
small masses. Use |b| ≤ 4β, h near H and |z| ≤ 8 as collars.

On any ascending prefix and on the descent back to S, separately,

    ∫ ds/R² ≤ C/√S,        ∫ |p| ds/R⁴ ≤ 1/(3S³).

For the first inequality integrate −p', using |p| ≤ C/√S
from the energy B and εβ ≤ 1/S. For the second change variables
to R. The transverse term in the integral of |V|/R⁴ costs at most
C ∫ ds/R⁵ ≤ (C/S³) ∫ ds/R² = O(S^(-7/2)). The torque and eccentricity
bounds use ∫ ds/R³ ≤ (1/S) ∫ ds/R². It follows that

    |b−b_start| ≤ C/S³,    |z−z_start| + |h−h_start| ≤ C ε/S^(3/2).     (1)

Take the first bound below β/8 and the second within the steering
tolerance times ε. The energy relation and near-circular coordinates
of note 23 now exclude a first exit, including failure of the
inner separation bound. This also proves (1) for an infinite ascent.
No differentiability in the arc parameter is used.

A strict turn leads to re-entry at S in finite time by the negative
radial acceleration. A forever increasing R goes to infinity by
that same estimate and p has a nonnegative limit. If it is positive
the orbit eventually satisfies p² > 4K/R, a strict open witness
for escape since p² − 4K/R cannot decrease on ascent. A strict
turn is also open. The positive b endpoint must turn since (1)
keeps B bounded below zero. The negative b endpoint escapes fast
by note 23 section 6.

Follow the connected interval of returning points containing the
left endpoint up to its right boundary t*. Neither open outcome
holds at t*. Hence the boundary orbit escapes with speed tending
to zero. Its starting |b| is at most C/S³ by (1). As t approaches
t* from this returning interval, the maximum and duration tend to
infinity. Indeed every fixed prefix of the limiting outward motion
has strictly positive radial speed, so all sufficiently close orbits
reach the same arbitrarily large finite radii before turning.
By (1) and continuity we can arrange |b_in| < β/2 at the next
inward crossing throughout a sufficiently short interval on that side.

## 2. Choosing another arbitrarily long trip

The inward phase has a continuous real lift on the returning interval,
using a continuous starting lift and integrating its rate. It tends to
+∞ at t*. The inertial mean longitude rate is at least 1/2 by note 23
and the rate of the outer apsis is uniformly small by (3) there.
All angles here are in radians. The starting lift is bounded near
the boundary since the arc extends across it in the section chart.

Choose the branch of note 24 section 4 using the outgoing z at t*.
Take a short enough interval that all starting z are in the required
neighbourhood and the flight exceeds any prescribed finite size.
The incoming ψ = φ_in + T_S then traverses the chosen phase window
modulo 2π as often as desired. Monotonicity is unnecessary. For a
sufficiently large translate, take the first attainment of its upper
edge after starting below its lower edge, then the last attainment
of the lower edge before it. The intervening compact arc stays in
the window. For strict slack take the two edges slightly inside the
original phase window, still with endpoint work below −9β and
above 9β. This is possible by the strict bounds in note 24.

Apply the close passage of note 24 to the arc. Estimate (1) replaces
the slow changes used for the bounded flights. The new outgoing z
lies strictly inside the allowed region. The two endpoint values of
the new b are above 3β and below −3β by the work signs. Restrict by
the same first and last attainment argument to obtain a new arc as
in section 1. It lies strictly inside the preceding parameter interval
and can be made arbitrarily short. The new arc has a small extension
with b strictly past the two desired endpoint values and |b| < 3β.
For example use endpoints 5β/2 and −5β/2 for the extended arc.
No slope estimate is required.

Take a nested sequence of these closed intervals with lengths tending
to zero, requiring the k-th maximum to exceed k + 2S. The unique
limiting parameter makes every trip. The elapsed times cannot accumulate
since speeds stay bounded and every flight goes out past 2S. The
trajectory returns to a common bounded region at each re-entry and
its diameter has infinite limsup. The distance floor holds everywhere.
This is the unbounded-return alternative of note 16. Further, stopping
instead in the open fast-escape part of a passage gives rational
velocities for any finite list of lower bounds on the maxima followed
by fast escape.

## 3. Computable choices and the decision problem

The finite searches in note 24 section 8 work for this argument too.
Search for compact intervals with rational endpoints realizing the
extended arcs. Use strict endpoint inequalities b > 2β and b < −2β,
|b| < 3β throughout and the open z test there. Check a new outward
crossing after the preceding one, a return from beyond the requested
size, safe distances throughout the finite prefix and duration at
least one for the new flight. These tests can be made on finitely
many small boxes by transverse event brackets. Use the **next**
crossing on each step, excluding additional crossings by strict
radius signs away from the bracket windows and strict speed signs
in them. Check these conditions on the entire closed interval, so
that its limit point inherits the same first return. These strict
checks hold on the constructed arcs. If needed
pass to the subarc between b = 2β and b = −2β by continuity for
the existence proof. The search itself need never locate those
equalities or t*. The endpoint and length slack allows rational
endpoints. Thus one can require lengths below successive powers
of 1/2 and compute the limiting parameter.

More explicitly choose a computable bounded path by note 24 section 8.
After any finite stage its selected interval holds a full graph.
Within that interval the first construction in section 1 above
produces an extended arc. Searching there and continuing section 2
therefore computes an unbounded-return path in the same interval.
The bounded intervals shrink effectively. For each n we can compute
a launch parameter t_n of the unbounded type within 2^(−n) of
the bounded choice t₀*.

This gives a direct reduction. For a program M put t = t₀* if it
never halts, and t = t_n if it first halts at step n. To answer
an approximation request to error 2^(−j), run M for j+2 steps.
If it halted, approximate the selected t_n to half the error.
Otherwise approximate t₀* to half the error. A later halt changes
the target by less than the remaining half. The rational launch
formulas then compute all initial velocities. The system constants
are fixed rationals in the proved regime, so a single finite choice
can be hard-coded throughout this reduction. It need not be possible
to identify that choice from a numerical experiment.

A terminating decision procedure for these approximation programs
would decide nonhalting. This strengthens the input restriction in
note 5 by fixing the physical invariants and promising that every
excursion comes back. It does **not** give such a reduction with
ordinary fractions as the input. The missing step for Leaf B remains
an arithmetic one on this family.
