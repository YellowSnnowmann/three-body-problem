# r2-g2-m1-reversibility-sign-cancellation: what reversibility gives

Serves g2-m1, kind computation. Status: **reduced.** Part (a) as written is ill-typed. Part (b) as
written is false. Corrected statements are proved, apart from named hand joins. This version (round
2) adds the missing idea: **what makes signed losses cancel over many trips is conservation of total
angular momentum, not reversibility.**

- **(a) is ill-typed.** "Psi = rho Phi^-1 rho" cannot hold. Psi goes from re-entry states to launch
  states. rho Phi^-1 rho goes from launch states to re-entry states, and it equals Phi. What holds:
  Phi = rho Phi^-1 rho, and separately Psi = rho Psi^-1 rho. Then P = Psi Phi is a product of two
  involutions, and P^n is conjugate to its inverse by sigma = rho Phi. **Proved** (section 2; one
  flow-level hand join).
- **(b) is false.** The outward and inward legs of one trip do **not** cancel. The torque depends on
  positions only and keeps one sign, so the legs add. What reversibility gives is an exact odd
  symmetry: the trip from sigma x has the opposite Delta, for spin, I and e, at every order
  (Theorem 1, section 3). The leaf's sign remark follows from it. At leading order the same fact is
  the evenness in psi of the averaged tide (section 8, checked exactly).
- **Reversibility does not make losses cancel over many trips.** Two compact-phase models, both
  reversible in the sense of (a), behave in opposite ways (sections 9 and 10):
  - the **wall** (Y' -> -Y') breaks angular momentum. The spin then drifts one way, at the full rate
    of order S^-3/2 per trip, until e = 1. Float run: s falls from 1.22 to 0.13 in 77 trips at S = 25;
  - the **radial mirror** (radial part of Y' flipped) keeps energy and total angular momentum. The
    spin then **oscillates**. The spin lost goes into the outer orbit's angular momentum h. That turns
    the outer axis against the pair's apse line, and the torque changes sign. The motion is a pendulum
    in (psi, h). The total spin change stays **O(S^-1/2) for all n**, with period of order S trips.
    The first integral is exact in the reduced model (chem). The float run agrees: s stays in
    [0.915, 1.353] over 225 trips at S = 25, against a prediction of [0.949, 1.366].
- So the cancellation needed by g2-m1 reduces to a statement about the compact phase, node S2: it
  must transport the outer axis and the angular momentum split well enough (sorry
  `compact_phase_is_a_radial_mirror_up_to_small_errors`). Reversibility alone gives nothing better
  than n times the one-trip bound (section 6).

## Joins by reading and sources

- **Read:** `LEAF_B.md` (top part), `leaves/README.md` (index), `m1o-reentry-same-pair-gap-floor.md`
  (all; called REENTRY), `m1o-quadrupole-secular-classification.md` sections 1, 2, 5.5 (called
  CLASS), `r2-g2-m1-leg-is-secular-flow.md` sections 0 to 2 (called LEG),
  `r2-g2-m1-secular-level-set-floor.md` (top part), and chemlean `language.md` and `sorry.md`.
- **Quoted, not read, nothing rests on them:** Devaney, and Lamb and Roberts (reversible systems);
  Poincare-Bendixson on the cylinder (any ODE text); Heisler and Tremaine 1986 (planar tides drive
  e to 1), recalled only. The facts used are re-derived here or named as sorries.
- HAND JOIN 1: the first-return segments reverse into each other (section 2). Needs transversal
  crossings of R = S and no collision. Sorry `flow_level_reversal_of_trips_and_compact_phases`.
- HAND JOIN 2: the leading spin rate is REENTRY Theorem B. Section 8 re-derives it from the
  averaged tide; the Kepler means are checked exactly, the averaging step itself is LEG (C3).
- HAND JOIN 3: symmetric trips exist; the section average of the drift is zero. Sorries.
- HAND JOIN 4: the frozen-axis trip map is the secular flow to O(S^-3) per trip (LEG C3, C4; sorry
  `frozen_axis_trip_map_is_the_secular_flow`). Poincare-Bendixson (sorry
  `no_periodic_orbit_in_the_open_strip`). The pendulum reduction and its error (section 10; sorry
  `pendulum_reduction_error_over_S_trips`). The leg turning angle psi = 2 phi is LEG (C1), read there.
- HAND JOIN 5: in `kepler_time_means_of_the_quadratic_moments` the identities are checked at 7
  values of e. They are polynomials of degree at most 3 in e, so 7 values fix them.
- **Chem file:** 24 theorems, 14 pass outright, 9 named sorries, plus the verdict that rests on them.
- **Float runs are evidence, not proof.** DOP853, masses 1, 1, 1, a0 = 1, e0 = 1/2, the pair starts
  at pericentre, and the third body is launched radially with speed sqrt(3/S), as in REENTRY. Scripts
  are in the scratch area and are not kept: `/tmp/claude-1000/s/537481961806/scratchpad/rv/run.py`
  (one trip), `/tmp/claude-1000/s/537481961806/scratchpad/rv3/wall.py` and `reset.py` (many trips).

## 1. Setting and the reversal

Planar case, Jacobi state z = (q, u, Y, Y') as in REENTRY section 1, R = |Y|. The accelerations
depend on positions only. So:

- **T**, time reversal, (q, u, Y, Y') -> (q, -u, Y, -Y'): if z(t) solves, T z(-t) solves.
- **M**, any reflection of the plane (det -1), on all four vectors: if z(t) solves, M z(t) solves
  (checked on exact points, `acceleration_commutes_with_every_reflection`).

Put **rho = M T**: (q, u, Y, Y') -> (Mq, -Mu, MY, -MY'). The task's "reflection about the line of
apsides plus time reversal" is one case. **M may be any reflection.** Effect (exact, chem):

| quantity | under T | under rho |
| --- | --- | --- |
| signed spin s = q x u | -s | s |
| I, e, a, p | same | same |
| A (eccentricity vector) | same | M A |
| R; h = Y x Y' | R; -h | R; h |
| R' | -R' | -R' |

So rho keeps every pair
number we track and flips R'. It maps the launch set L = {R = S, R' > 0} onto the re-entry set
E = {R = S, R' < 0}, and back. It is an involution and keeps Liouville volume.

## 2. Part (a): the maps and their inverses

Phi : L -> E is the first return to R = S (the leaf's trip). Psi : E -> L is the first outward
crossing (the compact phase, assumed to exist with the same pair nearest). P = Psi Phi : L -> L.

**Claim 1.** Phi^-1 = rho Phi rho, and Psi^-1 = rho Psi rho.

*Proof for Phi.* Let y = Phi(x) = phi_tau(x), with R != S strictly between. Since rho phi_t =
phi_-t rho, phi_tau(rho y) = rho phi_-tau(y) = rho x. The segment from rho y to rho x is the image of
the segment from x to y, with the same R, so no crossing lies strictly between. So Phi(rho y) = rho x.
*For Psi:* the same, with E and L exchanged. QED (HAND JOIN 1: transversal crossings, no collision.)

**The task's formula is ill-typed.** rho Phi^-1 rho maps L to E and equals Phi. It cannot be Psi. In
the model of the chem file tau != sigma is possible, and tau = sigma would force P = id.

**Claim 2.** sigma = rho Phi and tau = Psi rho are involutions of L, P = tau sigma, and
P^-n = sigma P^n sigma for all n >= 1.

*Proof.* sigma^2 = rho Phi rho Phi = Phi^-1 Phi = id. tau^2 = Psi rho Psi rho = id. P = (Psi rho)(rho
Phi). P^-1 = sigma tau = sigma P sigma, and P^-n = (sigma P sigma)^n. QED. Checked by exhaustion over
all pairs of involutions of up to 6 points (`reversible_trip_maps_are_products_of_two_involutions`).
The domain of P^n must be sigma-compatible. That is part of HAND JOIN 1.

## 3. Part (b): the exact odd symmetry

Let g satisfy g(rho z) = g(z): s, I, e, a, p, |A|. For x in L put D_g(x) = g(Phi x) - g(x).

**Theorem 1 (proved).** D_g(sigma x) = -D_g(x).

*Proof.* Phi(rho Phi x) = rho x by Claim 1. So D_g(rho Phi x) = g(rho x) - g(rho Phi x) = g(x) -
g(Phi x). QED

It holds at every order in S. So every losing trip has a gaining partner, the reversed and mirrored
trip. This is the exact form of the leaf's "the opposite orientation gains". Take M the reflection in
the P axis: it flips Q.N0 only. REENTRY's Delta s = (15/2) mu a0^2 e0^2 (P.N0)(Q.N0) L is odd in Q.N0,
with P, e0, L fixed. Same sign flip (`mirror_of_the_leaf_orientation_constant`).

**With plain T the sign is the same,** not opposite: for g with g(Tz) = -g(z), D_g(T Phi x) = +D_g(x).
The task's "equal and opposite increments from the outward and inward leg" mixes T with M T and legs
with trips.

**The two legs do not cancel.** The torque 3 mu (q.N)(q x N)/R^3 depends on positions only and keeps
one sign over the trip (N barely turns, REENTRY Theorem B step 3). So the legs add, and L in REENTRY
is the integral over the whole trip. Theorem 1 relates two trips, not two legs.

## 4. Symmetric trips: exact zero

**Corollary 1 (proved).** If Phi x = rho x (sigma x = x), then D_g(x) = 0 exactly, for every g as
above: no S^-3/2 term and no remainder. *Proof:* g(Phi x) = g(rho x) = g(x).

Such a trip turns (R' = 0) at a rho-fixed state: the pair at an apsis on the mirror line, with Y on
that line. Two conditions, two free parameters (pair orientation and launch phase). The count
suggests existence. It is not shown (sorry `symmetric_trips_exist_in_the_radial_family`).

Near a symmetric trip, D_g(x) = (D_g(x) - D_g(sigma x))/2 is bounded by Lip(D_g) |sigma x - x|/2.
The leaf has only an exponential C^1 bound (its section 7), so this is not used.

## 5. When does Delta sigma vanish at order S^-3/2, and what remains

On the REENTRY radial family, Delta s = (15/2) mu a0^2 e0^2 (P.N0)(Q.N0) L + O(S^-5/2), with
L = integral R^-3 dt = Theta(S^-3/2), and Delta sigma = 2 |s0| Delta s + (Delta s)^2.

**Statement (from REENTRY Theorem B).** Delta sigma = o(S^-3/2) **iff** e0 (P.N0)(Q.N0) = 0: e0 = 0,
or N0 along the major axis, or along the minor axis. "L_out = 0" is neither needed nor helpful.
The radial case is where the leading formula is proved, not where it cancels.

**The remainder** when the coefficient vanishes: the octupole, of order S^-5/2 and proportional to
m_i - m_j (zero for equal masses, LEG F3); the averaging boundary term [wG], of order S^-3 and
dependent on the Kepler phase at both ends; and the turning of N, of order S^-2 on the radial family.
So **O(S^-5/2) for unequal masses, O(S^-3) for equal masses**, with a coefficient generically not
zero. Not derived (sorries `next_order_remainder_when_the_quadrupole_coefficient_vanishes`,
`non_radial_leading_coefficient`). Section 10 shows this vanishing is not stable over many trips.

## 6. What reversibility does not give

For one orbit x, P x, P^2 x, ... the drifts are not paired by sigma. With x' = sigma P^n x, P^n x' =
sigma x, and g(sigma y) = g(y) + D_g(y):

    g(P^n x') - g(x') = -(g(P^n x) - g(x)) + D_g(x) - D_g(P^n x).

This relates two **different** orbits. It bounds neither.

**Integer model.** sigma(k) = -k, tau(k) = 1 - k: both involutions, P(k) = k + 1, P^-1 = sigma P
sigma, and g(k) = k gains 1 every return (`reversibility_alone_gives_no_better_than_linear_drift_bound`).
Section 9 gives a three-body version.

**Averages.** If sigma keeps the flux measure on L, the integral of D_g over any sigma-invariant set of
finite measure is zero (sorry `section_average_of_the_drift_is_zero`). That is an average over
launches, not over the trips of one orbit.

## 7. Float evidence for one trip (not a proof)

Equal masses, a0 = 1, e0 = 1/2, P = x axis, Q = y axis, radial launch.

| N0 in (P, Q) | S = 25 | 50 | 100 | 200 |
| --- | --- | --- | --- | --- |
| (3/5, -4/5): Delta s S^1.5 | -0.707 | -0.693 | -0.693 | -0.694 |
| (3/5, +4/5): Delta s S^1.5 | +0.677 | +0.686 | +0.691 | not run |

- The leading coefficient -0.693 reproduces the leaf's Delta p S^1.5 = -0.849, since
  |s0| Delta s/(kappa e0) = 1.2247 x 0.693 = 0.849.
- **Theorem 1, exact check.** S = 25, N0 = (3/5, -4/5): the trip from rho(re-entry state) has
  Delta s = +0.0056571639703 (M = reflection in the x axis) and +0.0056571639704 (M = reflection in
  y = x). Minus the original is +0.0056571639842. Agreement to 1.4e-11, the integration error.
- **Vanishing coefficient.** N0 along P: Delta s S^1.5 = +0.0053, -0.0043, -0.0017 at S = 25, 50,
  100. N0 along Q: -0.027, -0.0046, -0.0010. Delta s S^3 stays between -3.4 and +1.7, as guessed for
  equal masses, with no fixed sign.

## 8. Leading order: the sign remark is the evenness of the averaged tide

Write N = cos(psi) P + sin(psi) Q, so psi is the angle from the apse line to the axis, P.N = cos psi,
Q.N = sin psi. The Kepler time means, pericentre on P (checked exactly,
`kepler_time_means_of_the_quadratic_moments`):

    <(q.P)^2> = a^2 (1 + 4e^2)/2,   <(q.Q)^2> = a^2 (1 - e^2)/2,   <(q.P)(q.Q)> = 0.

So, exactly (`planar_averaged_tide_is_even_in_psi_and_its_slope_is_the_leaf_rate`):

    3 <(q.N)^2> - <r^2> = a^2 ( 1/2 + (3/4) e^2 (1 + 5 cos 2psi) ).

The averaged tide per unit reduced mass is <U> = -(mu/(2R^3)) times this. In planar Delaunay
variables (g, G = s), psi = theta_N - g, so ds/dt = -d<U>/dg = d<U>/dpsi. This gives

    ds/dt = (15/4) mu a^2 e^2 sin 2psi / R^3 = (15/2) mu a^2 e^2 (P.N)(Q.N) / R^3,

the rate of REENTRY Theorem B, exactly. The derivative is checked as a polynomial identity in
tan(psi/2). (The Delaunay step and the averaging are HAND JOIN 2 and LEG C3.)

**The point.** <U> is even in psi because the tide is symmetric under the reflection of the plane
about N. So ds/dt = d<U>/dpsi is odd in psi. A reflection about the apse line sends psi to -psi and
keeps e, a and s. So the gain changes sign. This is Theorem 1 read at leading order. It is a statement
about the mirror, not about legs. Both legs have the same psi, so they add.

The planar level function is **F = e^2 (1 + 5 cos 2psi)**. It is CLASS's Phi in the polar plane
h_CLASS = 0, since a planar pair always has the axis N in its own plane: Phi = 1 + (3/2) F, with
cos 2 omega_CLASS = -cos 2psi.

## 9. Many trips with the axis frozen: no cancellation, e goes to 1

**The wall model.** Take Psi = wall: (q, u, Y, Y') -> (q, u, Y, -Y'). It maps E to L and is an
involution. rho Psi rho = Psi for every M (exact, `wall_and_radial_mirror_are_reversible_compact_phases`).
So it meets every hypothesis of part (a). The third body retraces its path, h flips sign each time,
and the axis N stays put up to O(S^-2) per trip, alternating in sign. Total angular momentum is
**not** kept.

**Proposition 9 (proved for the frozen-axis secular flow; the step from the trip map is HAND JOIN 4).**
For the flow ds/dtau = 15 e^2 sin 2psi, dpsi/dtau proportional to s (1 + 5 cos 2psi), every orbit with
0 < e < 1 reaches e = 1 (s = 0) in finite tau.

*Proof.* F is constant. No equilibrium has 0 < e < 1: it would need sin 2psi = 0 and
1 + 5 cos 2psi = 0 at once (`planar_frozen_axis_flow_has_no_equilibrium_with_0_lt_e_lt_1`). A periodic
orbit in the open strip 0 < e < 1 would either bound a disc, and then enclose an equilibrium, or go
once round psi. The second is impossible when F != 0: e^2 = F/(1 + 5 cos 2psi) needs 1 + 5 cos 2psi
to keep the sign of F, and it does not over a full turn. When F = 0, psi is frozen on
1 + 5 cos 2psi = 0 and s moves monotonically. Poincare-Bendixson on the cylinder (sorry
`no_periodic_orbit_in_the_open_strip`) then makes the orbit leave every compact part of the strip.
It cannot approach e = 0, since e^2 >= |F|/6 > 0. So it approaches e = 1. There cos 2psi* = (F - 1)/5
lies strictly inside (-1, 1), so sin 2psi* != 0 and ds/dtau is bounded away from 0. So s reaches 0 in
finite tau. QED (This is CLASS part (F) and LEG (C5), re-proved in planar variables.)

**Consequence.** Each trip advances tau by a multiple of L = Theta(S^-3/2). So in the wall model the
spin goes to 0 after Theta(S^3/2) trips. The average loss per trip is s0/n = Theta(S^-3/2): **no
cancellation at all**. The coefficient vanishing of section 5 does not help: a launch with N along P
is just one point of a level curve that also runs to e = 1.

**Float evidence (wall, S = 25, N0 = (3/5, -4/5)).** F stays near -0.100 (between -0.087 and -0.102, the spread growing as e nears 1)
while s falls monotonically: 1.225, 1.161 (n = 10), 1.039 (24), 0.897 (36), 0.157 (76), 0.135 (77),
where e = 0.995. Predicted end: e = 1 at cos 2psi = (F - 1)/5 = -0.22, psi = -0.896; observed psi =
-0.895. N0 along P (coefficient zero at launch): F = 1.500 is kept and s falls to 1.056 by n = 40.

## 10. The missing idea: angular momentum feedback, a pendulum

The real flow keeps total angular momentum J = mu_in s + mu_out h, exactly (equal masses: mu_in =
1/2, mu_out = 2/3). The wall breaks this. The **radial mirror** Psi_r: Y' -> Y' - 2 (Y'.n) n,
n = Y/|Y|, keeps it. It also keeps the energy, is an involution, and satisfies rho Psi_r rho = Psi_r
(exact, chem). So it too meets every hypothesis of (a).

**Mechanism.** The spin a trip loses goes into h = (J - mu_in s)/mu_out. With h != 0, the outer leg
turns the direction of Y by 2 phi = B h, with B = 2 sqrt(2 (1 - rho_)/(gamma S)) (LEG C1; rho_ = S/M,
gamma the total mass). The radial mirror keeps the position, so these turns add up. The axis then
moves against the apse line, psi changes, and sin 2psi changes sign. Per trip, with n the trip count:

    ds/dn = K e(s)^2 sin 2psi,   dpsi/dn = B h(s),   K = (15/4) mu a^2 L,   e^2 = 1 - s^2/(kappa a).

**Proposition 10 (exact for this reduced model; the reduction is HAND JOIN 4).** The model has the first
integral

    E = (B/K) integral^s h(x)/e(x)^2 dx + (1/2) cos 2psi

(`pendulum_first_integral`). When the spin change is small (e frozen) it is the pendulum
dpsi/dn = B h, dh/dn = -D sin 2psi with D = (mu_in/mu_out) K e^2. The stable points are psi = 0 and pi
(axis along the major axis). Started at h = 0, the orbit librates between -psi0 and psi0, and

    h_max^2 = 2 (D/B) sin^2 psi0,   linear period 2 pi / sqrt(2 B D).

With K ~ S^-3/2 and B ~ S^-1/2: |s_n - s0| <= (mu_out/mu_in) h_max = O(S^-1/2) **for every n**, and
the period is of order S trips (`pendulum_amplitude_and_period_scale_as_S_minus_half_and_S`). So in
this model the per-trip loss S^-3/2 is real, but over a period it cancels, and the total never
exceeds O(S^-1/2). The neglected apse precession is O(S^-3/2) per trip against B h ~ S^-1. That is
small once h is of order S^-1/2 (sorry `pendulum_reduction_error_over_S_trips`).

**Numbers for S = 25** (rho_ = 1/2, gamma = 3, B = 0.2309, K = 2.888 S^-1.5 = 0.0231, taken from the
one-trip run, which matches (15/4) mu L with L S^1.5 = 0.770 from LEG C1). The first integral predicts
s between 0.949 and 1.366. Small-amplitude period: about 178 trips (elliptic factor for amplitude
0.93 included).

**Float evidence (radial mirror, not a proof).**

- S = 25, N0 = (3/5, -4/5): J = 0.612372 at every trip (6 digits). psi librates between -0.93 and
  +0.93. s oscillates between **0.915** (n = 42 and again n = 211) and **1.353** (n = 126). Period
  about 169 trips. Prediction [0.949, 1.366] and 178. The gap fits the neglected precession.
- S = 25, N0 along P (coefficient zero at launch): s still swings, between 1.043 and 1.225. The apse
  precession pushes psi off 0 and the pendulum takes over. The amplitude is expected to scale as S^-1
  (the equilibrium shift h* = precession/B). That is a guess and not checked.
- S = 50, N0 = (3/5, -4/5), 142 trips: J kept to 6 digits. s reaches its minimum **1.027** at
  n = 85 (psi = -0.005) and is back up to 1.159 at n = 142. Predicted minimum 1.044. The drop
  s0 - s_min is 0.198 against 0.309 at S = 25: ratio 0.64, against S^-1/2 ratio 0.71 and the
  first-integral ratio 0.66. The minimum comes at n = 85 against n = 42: ratio 2.0, as period ~ S.
  Two sizes only: evidence for the scaling, not a check of it.

**What this reduces g2-m1 to.** If the compact phase acts on (s, h, psi) like the radial mirror, up to
errors whose sum over S trips is o(S^-1/2) in s and o(1) in psi, then the spin, and so e and p, move
by O(S^-1/2) over all time, not by n S^-3/2. That is the sorry
`compact_phase_is_a_radial_mirror_up_to_small_errors`. It is a statement about node S2. **It is a hard
one.** With h of order S^-1/2, the third body's free Kepler pericentre is of order h^2/gamma ~ S^-1,
far inside the pair. So the real compact phase is a close three-body encounter, not a mirror. The wall
shows what happens if the encounter scrambles h: drift to e = 1. The mirror shows what happens if it
keeps h and the axis: libration. Which one the true flow is near is exactly the open question.

## 11. Verdict

- (a) corrected and **proved**: Phi = rho Phi^-1 rho, Psi = rho Psi^-1 rho, P = (Psi rho)(rho Phi),
  P^-n = sigma P^n sigma. (HAND JOIN 1 for the flow step.)
- (b) corrected and **proved**: D_g(rho Phi x) = -D_g(x), at every order. The sign remark follows. At
  leading order it is the evenness of the averaged tide in psi (section 8, checked). The legs of one
  trip add; they do not cancel. Delta sigma = o(S^-3/2) on the radial family iff e0 (P.N0)(Q.N0) = 0.
  The remainder is then O(S^-5/2), or O(S^-3) for equal masses (guess, sorry).
- **Refuted:** "reversibility makes the signed losses cancel". The wall is reversible and gives
  one-signed drift to e = 1 (Proposition 9, conditional on HAND JOIN 4; float).
- **The real cancellation mechanism** is J-conservation plus the outer leg's turning. It gives a
  pendulum with total spin change O(S^-1/2) for all n (Proposition 10, conditional on HAND JOIN 4;
  float). Whether it survives the true compact phase is the sorry
  `compact_phase_is_a_radial_mirror_up_to_small_errors` (node S2).

Named sorries in the chem file (9): flow-level reversal; symmetric trip existence; section average
zero; non-radial leading coefficient; next-order remainder; frozen-axis trip map is the secular flow;
no periodic orbit in the open strip; compact phase is a radial mirror up to small errors; pendulum
reduction error over S trips.
