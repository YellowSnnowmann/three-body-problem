# r2-g2-m1-reversibility-sign-cancellation: what reversibility gives

Serves g2-m1, kind computation. Status: **reduced, with two parts of the
task refuted and a corrected statement proved (hand proof, joins marked)**.

- **(a) as written is ill-typed.** "Psi = rho Phi^-1 rho" cannot hold: Psi goes
  from re-entry states to launch states, while rho Phi^-1 rho goes from launch
  states to re-entry states, and it equals Phi. The true statements are
  Phi = rho Phi^-1 rho and, separately, Psi = rho Psi^-1 rho. Each of the two
  half-steps is reversible on its own. Then the full return map
  P = Psi Phi is a product of two involutions, and P^n is conjugate to its
  inverse by the involution sigma = rho Phi. **Proved** (hand proof of the
  flow-level step, section 2; the algebra is checked).
- **(b) as written is false.** A single trip does **not** have its outward and
  inward legs cancel. The reentry leaf proves a nonzero Delta s of exact order
  S^-3/2 for a whole trip, and reversibility cannot contradict that. What
  reversibility does give is an exact odd symmetry: the trip that starts at
  rho(reentry state) has the opposite Delta, for the spin, the energy I, and
  the eccentricity, at every order (section 3). That is why "the opposite
  orientation gains" (the leaf's sign remark). This is **proved**.
- **No cancellation over trips follows.** Delta sigma sums to zero to order
  S^-3/2 only when the leading coefficient vanishes (section 5), or on a
  symmetric trip (section 4), or on a periodic symmetric orbit. Reversibility
  alone gives no bound better than n times the one-trip bound (section 6, a
  model). So the "sharp S^-3/2" is not made into a smaller effective loss by
  this lemma. **The task's hoped-for mechanism does not follow.**
- The surviving remainder when the quadrupole coefficient vanishes is
  O(S^-5/2) for unequal masses, and O(S^-3) for equal masses, **guessed and not
  derived** (section 5). Named sorry.

## Joins by reading and sources

- **Read:** `LEAF_B.md` (top part), `three_bodies/leaves/README.md` was not
  needed in detail, `m1o-reentry-same-pair-gap-floor.md` (all of it, as the
  version in this branch), the chemlean specs `language.md` and `sorry.md`.
- **Quoted, not read, and nothing rests on them:** Devaney (reversible
  systems), Lamb and Roberts (time-reversal symmetry in dynamical systems).
  The two facts used here, (i) the flow of q'' = f(q) commutes with
  v -> -v followed by t -> -t and (ii) products of two involutions are
  reversible, are re-derived below.
- HAND JOIN 1: that the first return, the first outward crossing after a
  re-entry, and their reversals correspond (section 2). Needs transversal
  crossings of R = S and no collision. Named sorry.
- HAND JOIN 2: the leading rate of the spin change, taken from the reentry
  leaf, Theorem B (read there, not re-derived). Only its **sign structure** is
  used.
- HAND JOIN 3: the existence of symmetric trips (section 4) and the Liouville
  average (section 6) are not shown. Named sorries.
- The chem file checks the algebra only: 8 theorems pass, 5 named sorries
  (`uv run chemlean --sorries`). It checks the field on exact rational
  points, the transformation of the pair elements, and the group algebra on
  all involutions of up to 6 points.
- **Float run (evidence, not proof).** DOP853, rtol 1e-12, masses 1, 1, 1,
  pair at pericentre with a0 = 1, e0 = 1/2, third body launched radially
  with speed sqrt(3/S), as in the reentry leaf. Script (scratch, not kept):
  `/tmp/claude-1000/s/537481961806/scratchpad/rv/run.py`, `run2.py`.
  Numbers are in section 7.

## 1. Setting and the reversal

Planar case. State z = (q, u, Y, Y') in Jacobi variables, as in the reentry
leaf (section 1 there), with R = |Y|. The exact accelerations depend on
positions only. Two maps act on solutions:

- **T** (time reversal): (q, u, Y, Y') -> (q, -u, Y, -Y').
  If z(t) solves the flow, T z(-t) does. Proof: q'' = f(positions), and
  positions are equal while the velocities change sign.
- **M** (a reflection of the plane, det M = -1) acts on all four vectors.
  If z(t) solves, M z(t) does. Proof: the field is built from dot products
  and norms of positions. Checked on exact points (`acceleration_commutes_...`).

Put **rho = M T**, i.e. rho(q, u, Y, Y') = (Mq, -Mu, MY, -MY'). The task wrote
"reflection about the line of apsides plus time reversal". That is rho with M
the reflection in the apsidal line, but **M may be any reflection**. Plain T
(without M) is also a reversing symmetry, and M alone is a symmetry. The
difference matters in section 3.

Effect on the pair elements (checked exactly on rational points):

| quantity | under T | under rho |
| --- | --- | --- |
| signed spin s = q x u | s -> -s | s -> s |
| I = |u|^2/2 - kappa/r | same | same |
| A | same | A -> M A |
| e, a, p | same | same |
| R, h = |Y x Y'| | same | same |
| R' | -R' | -R' |

So rho keeps every number we track (spin, I, e, a, p) and flips only R'. It
maps the launch set L = {R = S, R' > 0} onto the re-entry set E = {R = S,
R' < 0} and back. It is an involution, and it preserves the Liouville volume.

## 2. Part (a): the maps and their inverses

Definitions, as in the reentry leaf (sections 3 and 8).

- Phi : L -> E. Follow the flow from x in L until the first return to R = S
  (with R' < 0). This is the leaf's trip.
- Psi : E -> L. Follow the flow from y in E until the first outward crossing
  of R = S. This is the compact phase. The task assumes it exists and that
  the same pair stays nearest.
- P = Psi Phi : L -> L.

**Claim 1.** Phi^-1 = rho Phi rho, and Psi^-1 = rho Psi rho, on their domains.

*Proof, for Phi.* Let y = Phi(x) = phi_tau(x), with R(phi_t x) != S for
0 < t < tau. By section 1, rho phi_t = phi_-t rho. So phi_tau(rho y) =
rho phi_-tau(y) = rho x. Here rho y is in L. The points of the segment from
rho y to rho x are the images under rho of the points of the segment from x
to y, with R unchanged. So no point strictly between has R = S. So Phi(rho y)
= rho x, i.e. Phi rho Phi = rho on L, i.e. rho Phi rho = Phi^-1.

*Proof, for Psi.* Same, with E and L exchanged: y in E, z = Psi(y) in L.
The segment from y to z has no crossing in between. Its image under rho goes
from rho z in E to rho y in L, with no crossing, so Psi(rho z) = rho y. QED

The proof uses: no collision on the segment and that crossings of R = S are
transversal (R' != 0 at the crossing). A tangential touch of R = S would
break the first-return convention. That is HAND JOIN 1. The leaf's Theorem A
gives transversality on the outer trip, and the same holds for Psi when the
compact phase is assumed to be a clean passage.

**The task's formula is a type error.** Phi^-1 maps E to L. So rho Phi^-1 rho
is defined on L (apply rho to L to get E, then Phi^-1 to get L, then rho
to get E): it maps L to E, and Claim 1 says it is Phi. It cannot be Psi. In
the model of the chem file, tau != sigma is possible, so Psi = rho Phi^-1 rho
is not implied (and it would mean P = id; see below).

**Claim 2.** Put sigma = rho Phi : L -> L and tau = Psi rho : L -> L. Both
are involutions. Then P = Psi Phi = tau sigma, and

    P^-1 = sigma P sigma     and     P^-n = sigma P^n sigma   for all n >= 1.

*Proof.* sigma^2 = rho Phi rho Phi = Phi^-1 Phi = id. tau^2 = Psi rho Psi rho =
Psi Psi^-1 = id. P = Psi Phi = (Psi rho)(rho Phi) = tau sigma (rho^2 = id).
P^-1 = sigma tau = sigma (tau sigma) sigma = sigma P sigma. Then
P^-n = (sigma P sigma)^n = sigma P^n sigma. QED
(Checked by exhaustion in the chem file for all pairs of involutions on up
to 6 points: `reversible_trip_maps_are_products_of_two_involutions`.)

So the n-trip composition P^n is conjugate to its own inverse, by sigma.
The domain of P^n must be sigma-compatible: sigma maps x in L to rho Phi x, and
P^n needs to be defined there. That is part of the domain statement, since the
leaf's K_ret is not shown sigma-invariant. Named inside HAND JOIN 1.

**Corollary (the only exact "cancellation" at the level of maps).** If the
orbit is **symmetric**, i.e. Psi(y) = rho(y) at y = Phi(x) (equivalently
tau(sigma x) = x with ... see section 4), then P = sigma on x, P^2 x = x, and the
orbit is periodic. Every invariant then returns exactly. This is
Devaney's symmetric periodic orbit, trivial to state, and not generic.

## 3. Part (b): the exact odd symmetry of the drifts

Let g be any function on states with g(rho z) = g(z). By section 1 these
include the signed spin s, I, e, a, p, |A|. For x in L put

    D_g(x) = g(Phi x) - g(x).

**Theorem 1 (odd symmetry; proved).** D_g(sigma x) = -D_g(x), where
sigma x = rho Phi x.

*Proof.* Phi(rho Phi x) = rho x (Claim 1). So
D_g(rho Phi x) = g(rho x) - g(rho Phi x) = g(x) - g(Phi x) = -D_g(x). QED

This holds at every order in S, for every launch x for which the trip is
defined. It is exact. In particular for the spin and the pericentre distance:

    Delta s(sigma x) = -Delta s(x),     Delta p(sigma x) = -Delta p(x).

**What this says.** The trip that starts at rho(y) is the trip x run backwards,
with the mirror image of N. Its spin change is exactly the negative. So for
every losing trip there is a gaining trip. This is the exact form of the
leaf's remark "the opposite orientation gains spin", and it fixes the
leading-order rule: rho changes the sign of Q.N0 only (take M the reflection in
the P axis: it keeps P, flips Q). At leading order (reentry leaf, Theorem B
step 4), Delta s = (15/2) mu a0^2 e0^2 (P.N0)(Q.N0) L, odd in Q.N0 and with P,
e0, L unchanged. This is the same sign flip. So the **sign remark is a
consequence of Theorem 1** (it is then a statement about the exact map, not
only at leading order). The check of the leading constants is
`mirror_of_the_leaf_orientation_constant`.

**With plain T the relation is different.** For g with g(T z) = -g(z) (the
signed spin under T alone), D_g(sigma_T x) = +D_g(x), with sigma_T = T Phi. The
sign of the trip's spin change is then **equal**, not opposite. That is not a
cancellation, and it is consistent: T also flips the sense of rotation, so
the formula in the oriented frame gives the same sign. The task's reading
"equal and opposite signed increments from the outward leg and the inward
leg" confuses these two cases, and it also confuses legs and trips.

**The two legs do not cancel.** For the radial family of the leaf, the
torque integrand 3 mu (q.N)(q x N)/R^3 depends on positions only and has one
sign through the whole trip (N barely turns; step 3 of Theorem B). The inward
leg is the time reverse of the outward leg of the reversed trip, and a
position-only torque integrated over the reversed path gives the same value.
So the two legs add. That is why L = integral over the **whole** trip appears
in the leaf with weight 1. Theorem 1 relates **two trips**, not two legs of
one trip.

## 4. Symmetric trips: exact zero

Fixed points of sigma are the trips with Phi x = rho x: the reentry state is
the mirror reversal of the launch.

**Corollary 1 (proved, given Theorem 1).** If Phi x = rho x, then
D_g(x) = 0 for every g with g(rho z) = g(z). In particular Delta s = Delta I =
Delta e = 0 exactly, with no S^-3/2 term and no remainder.

*Proof.* g(Phi x) = g(rho x) = g(x). QED

**Midpoint criterion.** The trip x -> Phi x with R' changing sign has its
turning point z_m (R' = 0) at the middle time, if Phi x = rho x. Then z_m
is a fixed point of rho: q on the mirror line, u perpendicular to it, Y on the
mirror line, Y' perpendicular to it. Conversely, if the flow reaches such a
state z_m (a rho-fixed state) with R' = 0, the trip through it is symmetric.
In words: the pair is at an apsis, on the mirror line, at the instant the
third body turns, and the third body's position lies on that line. That is two
conditions on the pair (its line of apsides must be the mirror line, and the
phase must be an apsis at the turning time), and it also needs Y on the line.
For a radial launch it forces (P.N0)(Q.N0) = 0 at that moment, which matches
the vanishing of the leading coefficient in section 5. Existence of such
trips with S arbitrarily large is not shown: HAND JOIN 3, named sorry
(`symmetric_trips_exist_in_the_radial_family`). A count of unknowns: the pair
orientation relative to N0 and the launch phase, two parameters, for two
conditions. That count suggests existence, and it is not a proof.

**Corollary 2 (approximate).** If |sigma x - x| <= delta then
|D_g(x)| <= (1/2) Lip(D_g) delta, since D_g(x) = (D_g(x) - D_g(sigma x))/2.
It needs a Lipschitz constant of the trip map. The leaf gives the C^1 bound
only as an exponential (its section 7). So this is not a usable bound at
large S. Named, not used.

## 5. When does Delta sigma vanish to order S^-3/2, and what remains

Take the leaf's radial family (read there), with e0 > 0 and the launch at
pericentre. The leaf's Theorem B gives

    Delta s = (15/2) mu a0^2 e0^2 (P.N0)(Q.N0) L + O(S^-5/2),
    Delta sigma = 2 |s0| Delta s + (Delta s)^2,   (Delta s)^2 = O(S^-3).

where L = integral R^-3 dt = Theta(S^-3/2) (the leaf's Lemma L).

**Statement (hand, read from the leaf).** For this family Delta sigma =
o(S^-3/2) **if and only if** e0 (P.N0)(Q.N0) = 0, i.e.
e0 = 0, or N0 along the major axis, or N0 along the minor axis. In every
other case Delta s is of exact order S^-3/2 and has the sign of (P.N0)(Q.N0).
Nothing about "L_out = 0" is needed or helpful: the leaf's L is positive. The
radial limit is not the cancelling case, it is the case where the leading
formula was proved.

**The remainder.** If the coefficient vanishes, the next terms in the leaf's
proof are:

- the octupole part of the torque: of order mu r^3/R^4, integrated against
  time it gives O(S^-5/2). It is proportional to (m_i - m_j) and **vanishes
  for equal masses** (W is then even in q: alpha = beta, and the terms odd in q
  cancel);
- the averaging boundary term [w G], of order S^-3, depending on the Kepler
  phase at the launch and at the re-entry;
- the turning of N, of relative order S^-1/2 for launches with h != 0, so
  absolute order S^-2 for the radial family (step 3 of Theorem B);
- the term (Delta s)^2 = O(S^-3) in Delta sigma, but this is zero when
  Delta s is smaller.

So the surviving remainder is **O(S^-5/2) for unequal masses and O(S^-3) for
equal masses**, with a coefficient that depends on the Kepler phase at both
ends and is generically **not zero**. The guess "O(S^-3)" of the task is
right for equal masses only. Not derived: the octupole averaged rate and
the coefficient of [w G] are named sorries. For non-radial launches (h != 0)
the leading coefficient is expected to be unchanged up to a relative
O(S^-1/2); this is also a sorry (`non_radial_leading_coefficient`).

**Where Theorem 1 meets this.** By Theorem 1 the remainder at sigma x is
minus the remainder at x, so on the sigma-orbit they cancel exactly in pairs.
That does not say they are small for a single x.

## 6. What reversibility does not give

**No linear-in-n cancellation along one orbit.** Corollary: for an orbit
x, P x, P^2 x, ..., the drifts D_g(P^k x) are not paired by sigma, because
sigma P^k x is a different point from P^j x in general. The identity
g(P^n x) - g(x) = sum of D_g(P^k x), together with P^-n = sigma P^n sigma, gives
only: the orbit of sigma P^n x runs backwards over the same points reflected,
with total drift minus the drift of x, **plus the boundary terms**
D_g(x) and D_g(P^n x)-type corrections (because g(sigma x) = g(Phi x) is not
g(x)). Explicitly, with x' = sigma P^n x one has P^n x' = sigma x, and since
g(sigma y) = g(Phi y) = g(y) + D_g(y):

    g(P^n x') - g(x') = [g(x) + D_g(x)] - [g(P^n x) + D_g(P^n x)]
                      = -(g(P^n x) - g(x)) + D_g(x) - D_g(P^n x).

So the n-trip drift of x' is minus that of x, up to the two end trips, each of
size S^-3/2. This relates two **different** orbits. It does not bound either one.

**A model with pure drift and reversibility.** On the integers take
sigma(k) = -k and tau(k) = 1 - k. Both are involutions, P = tau sigma is
k -> k + 1, P^-1 = sigma P sigma, and the observable g(k) = k changes by +1
at every return, with the same sign each time (checked:
`reversibility_alone_gives_no_better_than_linear_drift_bound`). So
"P conjugate to P^-1" is compatible with linear drift of every return. It is a
model of the maps, not of the three-body flow. A genuine three-body example
of linear drift is not claimed, and neither is its absence. (The Chirikov
standard map is also reversible and has orbits whose action wanders: textbook,
recalled, not read.)

**Averages over a section.** If sigma preserves the flux measure on L (it
should: Phi preserves it and rho preserves volume; a hand step, named sorry
`section_average_of_the_drift_is_zero`), then for any sigma-invariant L' of
finite measure, the integral of D_g over L' is zero by Theorem 1. This is an
average over **launches**, not over successive trips of one orbit. A bound for
the n-trip sum of one orbit would need the ergodic theorem for P with an
invariant measure that nobody has shown to exist here. Not claimed.

**What this means for the claim "sharp S^-3/2 looks like a divergent drift".**
The reentry leaf proves the one-trip bound C S^-3/2 and its sharpness for a
family. This lemma adds:

1. the sign is **not** fixed: there is an exact reflection pairing of trips
   with opposite signs (Theorem 1);
2. a sufficient condition for exact zero (symmetric trips);
3. **no** proof that the signed losses along one orbit cancel. The
   independent-sum bound n C S^-3/2 stays the only one in hand. The M1 problem
   (propagation through re-entry and next launch with one common margin) is
   unchanged by this lemma.

## 7. Float evidence (not a proof)

Equal masses 1, 1, 1, a0 = 1, e0 = 1/2, pair at pericentre (P = x axis,
Q = y axis, counter-clockwise), launch radial with speed sqrt(3/S).
Delta s is the signed spin change over the whole trip.

| N0 in (P, Q) components | S = 25 | 50 | 100 | 200 |
| --- | --- | --- | --- | --- |
| (3/5, -4/5): Delta s S^1.5 | -0.707 | -0.693 | -0.693 | -0.694 |
| (3/5, +4/5): Delta s S^1.5 | +0.677 | +0.686 | +0.691 | (not run) |

- The leading coefficient is about -0.693. The leaf's pericentre figure
  Delta p S^1.5 = -0.849 equals |s0| Delta s S^1.5/(kappa e0) with
  |s0| = sqrt(1.5), kappa = 2, e0 = 1/2: 1.2247 x 0.693 = 0.849. So this
  run reproduces the leaf's number.
- The mirrored N0 gives the opposite sign and nearly the same size, as in
  section 3. The two are **not** exact images: the mirrored launch is not rho
  of the first reentry state (that has a small tangential part of Y'), so the
  difference is of relative order S^-1, consistent with the table. This is
  only agreement with the leading formula.
- **Exact check of Theorem 1.** For S = 25, N0 = (3/5, -4/5), the original
  trip has Delta s = -0.00566. The trip started from rho(reentry state)
  has Delta s = +0.0056571639703 for the reflection in the x axis and
  +0.0056571639704 for the reflection in y = x. Minus the original Delta s is
  +0.0056571639842. They agree to about 1.4e-11, the integration error, and
  the two reflections agree, as Theorem 1 predicts (it holds for every M). A
  line "end vs rho(x0)" printed by the script is meaningless (it compared
  absolute positions while the centre of mass drifts) and is not used.
- **Coefficient vanishing.** N0 along P: Delta s S^1.5 = +0.0053, -0.0043,
  -0.0017 at S = 25, 50, 100. N0 along Q: -0.027, -0.0046, -0.0010.
  Delta s S^3 stays between about -3.4 and +1.7. So the remainder is about
  S^-3, as guessed for equal masses. It does **not** have a fixed sign and
  does not go to zero faster. The oscillation fits the Kepler-phase boundary
  term. This is evidence only, over three sizes.
- The scripts and outputs are in the scratchpad and are not kept.

## 8. Verdict and what to do next

- (a) corrected and **proved**: Phi = rho Phi^-1 rho, Psi = rho Psi^-1 rho,
  P = (Psi rho)(rho Phi), P^-n = sigma P^n sigma. (Flow-level step: hand join.)
- (b) corrected and **proved**: the exact odd symmetry
  Delta g(rho Phi x) = -Delta g(x). The sign remark follows from it. The
  claim that the **legs** cancel is false, and the claim that Delta sigma
  cancels over a round trip to order S^-3/2 is false unless
  e0 (P.N0)(Q.N0) = 0 (or the trip is symmetric).
- Remainder: O(S^-5/2) unequal masses, O(S^-3) equal masses, guessed, with
  float support for equal masses.
- Consequence for g2-m1: do not expect the effective loss per trip to be
  small from reversibility. What would help: (i) a proof that successive
  launches have independent-looking orientation, which is a statement about
  the compact phase (node S2); (ii) a normal form (averaging over many trips)
  for the slow variables; (iii) symmetric-orbit existence for exact
  statements.

Named sorries in the chem file: flow-level reversal, symmetric trip existence,
section average zero, non-radial leading coefficient, next-order remainder.
