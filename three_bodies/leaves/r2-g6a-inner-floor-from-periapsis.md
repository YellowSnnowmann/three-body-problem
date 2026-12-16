# r2. Inner energy floor from the periapsis bound (serves G6a-note89)

Status: **reduced**, and sharper than round 1. Program:
[r2-g6a-inner-floor-from-periapsis.totum.py](r2-g6a-inner-floor-from-periapsis.totum.py).
It runs: "not finished (25 theorems; resting 5 on sorry, 22 on assumptions)". `--sorries` lists
three named steps: the sibling hit test at a forward anchor, a hand drift step written out in
section 3, and time reversal (used only for the eccentricity form). The other two "resting on
sorry" are the summary theorems that wait on them.

What is new in round 2:

* **(b') holds on every safe prefix, of any length T.** The constant tau1 of h12 is not needed
  at all: not 40 (round 1), not 20 (r2-g6a-window-geometry). The missing idea is a short drift
  step: the inner energy moves at the rate u.T, which is O(p^3), so over at most 19.9 time units
  it moves by O(p^3). Every time t is within 19.9 of an anchor that has the floor: either a time
  whose forward window fits, or t = 0, where the hypotheses of h12 give the floor directly.
* No time reversal, no bootstrap item, no continuity argument is needed for (b').
* The eccentricity form is **not** true at every time of a short prefix (section 5). It holds at
  every time that has a window on one side inside the prefix.
* The round 1 open item "note 87 unread" is closed: the 2512 form does not come from note 87.
  It comes from D = R/(2a) and the units dictionary (sibling leaves, read).

I do not write "proved": the hit-test leaf is itself reduced (to four leaves that are proved or
proved-conditional), and the hypothesis-check leaf is proved-conditional.

## Joins by reading, and sources

* **J1. The hit test in physical form, at an anchor.** If the forward window
  [t0, t0 + 7 a^(3/2)] lies in the safe prefix, then at t0:
  a(1-e) >= 1 - theta, theta = 2512 gamma a^4/R^3. Source: r2-g6a-hit-test-contrapositive,
  **read in full**. Its claim (3') has only d > 0 as a hypothesis, so d = 1/a (the floor 1 in
  axis units) is allowed. Its physical form (its section 5) is derived there from D = R/(2a):
  lambda = 16 gamma a^3/R^3, and 157 * 16 = 2512. **So note 87 is not needed**; I did not read it
  and nothing rests on it. Its own status: reduced to S1 (proved), S2 tide bound (proved, hand
  joins), S3 bootstrap (proved by hand), S4 clock lemma (proved-conditional). I read the first
  lines and status of each of those four, not their proofs.
* **J2. Hypothesis (1) of note 89, D = R/(2a), at every t of the prefix.** Source:
  r2-g6a-hypothesis-check, **read in full**, proved-conditional (joins to h12 and note 95). It
  checks the form with -(21/2) V0 >= -7|w'|, so it covers both sides of a window
  (r2-g6a-window-geometry Step 4b, read). It also gives lambda <= .001, eps < 0, 1/2 <= a <= 2.
* **J3. h12 (i), (ii)** (read in full): r = d12 <= C1, R >= c1/p - 2 C1, a <= 1 + 4 C p^2,
  |Psi| <= C p^2, E <= -1/4, at every time of a safe prefix of **any** length, with no use of
  (b'). Hypotheses at t = 0: |E + 1/2| <= eta p^2 and -rho B >= b0 p^2 with b0 > 0.
* **J4. Units** (r2-g6a-units-dictionary, read in full): the floor 1 of note 95 units is
  d = 1/a in axis units; the window of 7 axis units is 7 a^(3/2) note-95 time units; the inner
  equation in note 95 units is q'' = -q/r^3 + T with the tide T of its formula (T), coefficient
  gamma.
* **J5. The drift step** (hand, section 3): d eps/dt = u.T and the mean value inequality, with
  the tide bound |T| <= 2 gamma r/D^3 when every point of the pair segment is at least D from
  body three (r2-g6a-tide-bound S2, read through the hit-test leaf and the dictionary section 3,
  which checks the mean value bound by hand), and |u|^2 <= 2 kappa (r2-g6a-hypothesis-check Step
  E, read). Named sorry `hand_the_inner_energy_moves_at_the_rate_u_dot_tide`.
* **J6. e >= 0.** In the hit-test leaf e0 = sqrt(1 - |s0|^2) is a square root, so e >= 0 is
  shown there (its Step 1), not assumed.
* **J7. Time reversal** (r2-g6a-window-geometry Step 3, read; hand there). Used only for the
  eccentricity form at a time whose window is in the past.
* Other sources read: h12 part (b) and the hypotheses list; h14 section 4 and h311 section 4 (the
  consumers of the eccentricity form; round 1). Note 89 sections 1 to 5 (round 1). No outside
  paper. No float run. Every number below is exact.

## The statement, checked and corrected

> **Lemma.** Under h12's hypotheses, for 0 < p < p0 (p0 depends on masses and eta), on a safe
> prefix [0,T] of **any** length T >= 0, and every t in [0,T]:
>
> * (b') eps(t) >= -1/2 - C' p^2, hence rho B(t) <= C'' p^2 and I(t) >= 1 - C' p^2;
> * at every t whose forward window [t, t + W(t)] lies in [0,T] (W = 7 a^(3/2) < 19.9):
>   a(1-e) >= 1 - theta, a >= 1 - theta, theta <= C_0 p^3, eps >= -1/2 - theta;
> * at every t with a window on either side inside [0,T]: e <= (3/2)(4 C p^2 + theta).
>   This covers all t once T >= 2 sup W (39.8; or 20 once 4 C p^2 <= 13/200).
>
> C_0 = 321536 gamma/c1^3. C' = C_0 + eta + C + (199/10) K3 with
> K3 = 128 gamma C1 sqrt(2 kappa)/c1^3.

The task's statement is true as given **at times with a window**. Its claim "This is h12 (b')"
needs the drift step to cover all times; with it, (b') holds with no condition on T.

## 1. The periapsis step (as in round 1, rechecked)

Fix an anchor t0 whose forward window lies in [0,T]. By J2, hypothesis (1) holds at t0. By J4
the floor is d = 1/a in axis units, and all gaps are >= 1 on the window. By J1:

    a(1-e) >= 1 - theta,    theta = 2512 gamma a^4/R^3   (at t0).                (P)

* **theta is cubic.** For p <= c1/(4 C1): R >= c1/(2p)
  (`the_distance_to_the_third_body_is_half_the_scale`). With a <= 2, a^4 <= 16:
  theta <= 2512 * 16 * gamma (2p/c1)^3 = C_0 p^3, C_0 = 321536 gamma/c1^3
  (`the_periapsis_defect_is_cubic_in_p`). The same constant as r2-g6a-hypothesis-check:
  157 * a * lambda with a <= 2 and lambda <= 1024 gamma p^3/c1^3 gives 157*2*1024 = 321536.
* **Axis.** a e >= 0, so a >= a(1-e) >= 1 - theta (`the_axis_is_at_least_the_periapsis`).
  Kepler check theta = 0: a >= 1 (`with_zero_tide_the_kepler_orbit_has_a_at_least_one`).
* **Energy.** eps = -1/(2a). With 0 <= theta <= 1/2: -eps <= 1/2 + theta
  (`the_energy_floor_from_the_axis`; it is theta(1 - 2 theta) >= 0).

So eps(t0) >= -1/2 - C_0 p^3 at every anchor. The observation of the task is right: e >= 0 makes
the floor a one-line corollary of (P), with no drift analysis of e. All three gaps are used
in (P): the hit test needs the solution to exist with no collision on the window, and the gap
it pushes below the floor is d12 (round 1, section 3; hit-test leaf section 1, H2).

## 2. Why the anchor is the obstacle, and how it goes away

(P) needs a full window after t0. A time t near the end of the prefix has none. Round 1 used
past windows, so it needed T >= 2 * 19.9 and reversal. r2-g6a-window-geometry Route B needs
T >= 19.9, the bootstrap, and a continuity argument. For T < 19.9 neither gives anything, and
h12's "a shorter prefix is trivial" is about H, not (b').

The fix: the inner energy is nearly conserved over short times, so the floor can be carried
from an anchor to any t within 19.9 of it, at a cost of O(p^3).

## 3. The drift step (hand, J5)

In note 95 units (mu = 1, floor 1), eps = |u|^2/2 - 1/r and q'' = -q/r^3 + T (J4). On the
prefix r >= 1, so eps is C^1 and, by the chain rule,

    d eps/dt = u.q'' + (q.u)/r^3 = u.(-q/r^3 + T) + (q.u)/r^3 = u.T.

The sign convention of q does not matter (q -> -q, T -> -T leaves u.T alone). By the mean value
inequality, for t0 <= t in the prefix:

    eps(t) >= eps(t0) - (t - t0) sup |u| sup |T|.                                  (D)

* **|u|.** All gaps >= 1 give U >= -kappa; E <= -1/4 gives kinetic energy <= kappa, so
  |u|^2 <= 2 kappa (J2 Step E) and |u| <= Vu := sqrt(2 kappa) (`the_inner_speed_is_bounded`).
* **|T|.** A point of the pair segment is at (s - alpha) q from the pair centre, of length at
  most c r <= r <= C1 (dictionary section 2). So it is at distance >= R - C1 >= c1/p - 3 C1
  >= c1/(4p) from body three, for p <= c1/(4 C1)
  (`the_pair_segment_is_a_quarter_scale_from_body_three`). The tide bound with D = c1/(4p)
  (for every D' < D, then let D' -> D) gives |T| <= 2 gamma r/D^3. With 1/D <= 4p/c1:
  1/D^3 <= 64 p^3/c1^3 (`a_smaller_inverse_distance_has_a_smaller_cube`) and
  |T| <= 128 gamma C1 p^3/c1^3 (`the_tide_is_cubic_in_p`).
* **Drift.** For 0 <= t - t0 <= 19.9: eps(t) >= eps(t0) - (199/10) Vu 128 gamma C1 p^3/c1^3
  = eps(t0) - (199/10) K3 p^3 (`the_drift_over_at_most_twenty_time_units`).

Hand joins in this section: the chain rule, the mean value inequality, and the tide bound of
the tide-bound leaf applied in note 95 units (the dictionary shows the equation has the same form
with coefficient gamma). They are the named sorry `hand_the_inner_energy_moves_at_the_rate_u_dot_tide`.

## 4. The anchor for each t, and (b')

W(t0) = 7 a(t0)^(3/2) < 19.9 since W^2 = 49 a^3 <= 392 < 396.01 (`the_window_is_below_19_9`).
Fix t in [0,T]. Three cases, each a program theorem:

1. **t + 19.9 <= T.** Anchor t0 = t; its window fits (`anchor_at_t_when_its_forward_window_fits`).
   Section 1: eps(t) >= -1/2 - C_0 p^3.
2. **T >= 19.9 and t > T - 19.9.** Anchor t0 = T - 19.9 >= 0. Its window ends before
   t0 + 19.9 = T, and 0 <= t - t0 <= 19.9 (`anchor_at_t_minus_19_9_late_in_a_long_prefix`).
   Section 1 at t0, then (D): eps(t) >= -1/2 - (C_0 + (199/10) K3) p^3.
3. **T < 19.9.** Anchor t0 = 0 (`anchor_at_zero_in_a_short_prefix`). At t = 0,
   eps = E - rho B + Psi with E >= -1/2 - eta p^2, -rho B >= b0 p^2 >= 0 and Psi >= -C p^2, so
   eps(0) >= -1/2 - (eta + C) p^2 (`the_inner_energy_floor_at_the_start`). Then (D):
   eps(t) >= -1/2 - (eta + C) p^2 - (199/10) K3 p^3.

For p <= 1, p^3 <= p^2 (`cubic_defect_is_below_quadratic`,
`the_floor_survives_a_drift_of_order_p_cubed`). So in every case

    eps(t) >= -1/2 - C' p^2,    C' = C_0 + eta + C + (199/10) K3.                  (b')

This is h12 (b') for every T >= 0. Consequences, as in round 1: rho B = E - eps + Psi
<= (eta + C + C') p^2 (`the_outer_binding_is_bounded_above`); a >= 1/(1 + 2C'p^2)
>= 1 - 2 C' p^2 and so I = sqrt(a) >= 1 - 2 C' p^2 (for times with an anchor at t,
`the_axis_floor_gives_the_inner_scalar_floor` gives I >= 1 - theta directly).

**Not circular.** (b') uses h12 (i), (ii), which do not use (b') and hold for any T; the
hit test (J1) and (1) (J2), which use h12 (ii) and the floor, not (b'); and the drift, which
uses (i), (ii) and E <= -1/4. Case 3 uses -rho B(0) >= 0, a hypothesis of h12 at t = 0 that
h12 itself listed as unused. It is used only here, for short prefixes.

**What tau1 does now.** Nothing. h12 may drop "T >= tau1" from (b').

## 5. The eccentricity form, and where it fails

At a time t whose forward window fits, (P) gives a e <= a - 1 + theta. With a >= 1 - theta
>= 2/3 (theta <= 1/3) and a - 1 <= 4x, x = C p^2 (h12 (ii)):
e <= (3/2)(4x + theta) (`the_eccentricity_bound_from_the_periapsis`). At a time whose past window
fits, the same holds through time reversal (J7), since reversal keeps a, e, R and the gaps, and
(1) in the -7|w| form (J2) is kept. This is the form h14 and h311 use.

**It is not true at every time of a short prefix.** The drift trick carries eps, not e. The
eccentricity does not carry: e^2 = 1 + 2 eps |s|^2 drifts by O(p^3) per unit time, and near e = 0
that moves e by O(p^(3/2)), not O(p^2). And it can genuinely fail. Sketch (hand, not a checked
orbit): take the inner pair on a Kepler ellipse with a = 1, e = 1/2, at apoapsis r = 3/2, and body
three far away on a near-circular outer orbit with R of order 1/p^2, so that rho B is about
-b0 p^2, |E + 1/2| <= eta p^2 and p is small. Along the inner ellipse r >= 1 exactly while the
eccentric anomaly has cos <= 0, which lasts pi + 1 > 4 time units; the tide changes this by
O(p^3). So a safe prefix of length 4 exists with e = 1/2 at t = 0. The hypotheses of h12 at
t = 0 do not bound e. So "e <= 50 d p^2 at every t" needs a window at t, that is T >= 2 sup W
for all t (39.8; 20 once a <= 1.26), as r2-g6a-window-geometry Route A says. The consumers
h14 and h311 use it at times of a long prefix; I did not recheck where they apply it.

## 6. Corrections to the statement as given

1. Smallness of p, all depending only on masses and eta: p <= 1; p <= c1/(4 C1); C p^2 <= 1/4
   (a <= 2, eps < 0); C_0 p^3 <= 1/3 (theta <= 1/3); and the p0 of h12 and of
   r2-g6a-hypothesis-check (for (1) and lambda <= .001).
2. "(b') for p < p0" needs the drift step of section 3 to hold at every time; the periapsis
   step alone gives it only at times with a window. With the drift, no condition on T.
3. The eccentricity form holds only at times with a window on one side (section 5).
4. The constant: theta <= C_0 p^3 with C_0 = 321536 gamma/c1^3, exact.

## 7. What is open (precise)

* **O1.** `sibling_hit_test_at_a_forward_anchor`: J1 with J2 and J4. The hit-test leaf is
  reduced to S1 to S4; S4 (clock lemma) is proved-conditional on three calculus sorries
  (Duhamel and two integrals). Forward windows only, so the hit-test leaf's own reversal
  join J4 is not used here.
* **O2.** `hand_the_inner_energy_moves_at_the_rate_u_dot_tide`: chain rule, mean value
  inequality, and the tide bound in note 95 units. Written out in section 3.
* **O3.** `sibling_time_reversal_for_a_past_window`: only for the eccentricity form at late
  times. Not used by (b').
* Closed from round 1: note 87 (not needed); prefixes shorter than 40 (now all T).

## Checks run

`uv run totum three_bodies/leaves/r2-g6a-inner-floor-from-periapsis.totum.py`: "not finished
(25 theorems; resting 5 on sorry, 22 on assumptions)". `--sorries` lists the three steps of
section 7. Negative controls, on copies in the scratch folder: 127 in place of 128 in
`the_tide_is_cubic_in_p` is rejected; W < 19.7 in place of 19.9 is rejected (it is false at
a = 2, W = sqrt(392) = 19.799...). Two theorems needed `example=` to show their givens can hold.
The full suite and ruff were not run, by instruction.
