# h4-k7-clock-osculating-floor-assembly: the inner floor (b') from the two osculating clocks

Serves core k7-clock (the assembly that turns the periapsis hit into the inner
energy floor). Program:
[h4-k7-clock-osculating-floor-assembly.chem.py](h4-k7-clock-osculating-floor-assembly.chem.py).
It runs `not finished (8 assertions, 46 theorems; resting 3 on sorry, 41 on
assumptions)` and `--sorries` lists exactly the two clock lemmas (C1, C2) of
section 2, which are the reduction this leaf is about. Every scalar step is a
theorem or an `assert`; the analytic steps are hand proofs in section 2 and the
foundational calculus named in section 9.

**Status: proved-conditional, kind reduction.** The conditions are the two clock
lemmas (C1, C2) of section 2, the bootstrap J1, hypothesis (1) of note 89, and
h12 (i), (ii). Everything the leaf itself claims — the combination into (3\*),
the note-95 anchor conversion, `eps' = u.T`, the 19.9 drift, the three-case
assembly, and the ρB / I consequences — is shown here. No step uses (b') as an
input (section 8).

## Joins by reading, and sources

Sources, and whether I read them:

* [note 89, sections 1 to 5](../notes/89-b-binary-clock.md): **read in full**.
  Section 3 is the lifted-angle clock (C1), section 4 the forced oscillator
  clock (C2), section 5 the physical periapsis and spin inequalities. Nothing
  rests on section 3 beyond C1 and on section 4 beyond C2.
* [r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md): **read in
  full**. Its (3\*) is the statement assembled here; its sections 3 and 4 are the
  anchor conversion, re-derived here so the leaf is self-contained.
* [r3-k7-clock-energy-drift](r3-k7-clock-energy-drift.md): **read in full**.
  Its `eps' = u.T` and 19.9 drift are re-derived here from Newton.
* [r3-k7-clock-inner-floor-assembly](r3-k7-clock-inner-floor-assembly.md):
  **read in full**. The three-case cover and the constant C' are the same; the
  two clock lemmas here replace its A1, and the drift is its A2.
* [r2-g6a-clock-lemma](r2-g6a-clock-lemma.md): **read in full**. It is the
  note 89 section 4 clock proved in note-95 units. Its three calculus `sorry`
  (Duhamel, integrated twice, integrals over a turn) are the analytic content of
  C2; this leaf does not re-derive them and does not rest on them as a premise.
* [r2-g6a-bootstrap](r2-g6a-bootstrap.md) and
  [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md): **read in
  full**. They prove J1 (the bootstrap on [0,7]) from a classical solution, with
  no gap `d`. J1 enters here as a hypothesis, not re-proved.
* [r2-g6a-inner-floor-from-periapsis](r2-g6a-inner-floor-from-periapsis.md):
  **read in full**, for A4 (the h12 data at t = 0).
* [r2-g6a-units-dictionary](r2-g6a-units-dictionary.md): **read in full**
  (lengths over a, times over a^(3/2), velocities times sqrt(a); the floor 1 is
  1/a in axis units; the window is 7 a^(3/2)).
* h12 ([h12-nearest-pair-trapped](h12-nearest-pair-trapped.md)): **read in
  full**, parts (i), (ii). Note 89 (3) is **not** an input here: it is what
  section 2 proves.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md):
  **read in full**. Section 7 records that the window clause is respected and
  that no eccentricity claim is made here.
* The three osculating siblings (these appeared while this leaf was being
  written): [h4-k7-clock-osculating-input-packet](h4-k7-clock-osculating-input-packet.md)
  (proved: the interface), [h4-k7-clock-osculating-element-tube](h4-k7-clock-osculating-element-tube.md)
  (proved: the element drift `|s - s(0)| <= 29 lambda`, `|e - e(0)| <= 29 lambda`,
  and the periapsis bound `r_peri <= 1 - e0 + 46 lambda`), and
  [h4-k7-clock-osculating-window-closure](h4-k7-clock-osculating-window-closure.md)
  (proved-conditional on this leaf's (3\*)). **Read in full.** C1 below uses the
  element-tube's `|e - e0| <= 29 lambda`; nothing else is imported. The clock-lemma
  files the window-closure names (`h4-k7-clock-lifted-periapsis`,
  `h4-k7-clock-binet-periapsis`) do not exist yet; C1 and C2 below *are* those two
  lemmas, left as the leaf's sorries.
* [H-ROUND3.md](H-ROUND3.md) (section k7), [H-README.md](H-README.md),
  [H-ROUND2.md](H-ROUND2.md) (G6a), `LEAF_B.md` sections H, H6, H7: **read**.
* Statements and status lines of [r3-k7-clock-duhamel](r3-k7-clock-duhamel.md),
  [r3-k7-clock-integrated-twice](r3-k7-clock-integrated-twice.md),
  [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md),
  [r3-k7-clock-regularised-ode](r3-k7-clock-regularised-ode.md),
  [r3-k7-clock-tide-field-bound](r3-k7-clock-tide-field-bound.md),
  [r3-k7-clock-continuation](r3-k7-clock-continuation.md),
  [r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md):
  **read** (first sections). None is used as a premise. No outside paper was
  read. No float run is used; every number below is exact.

Joins that no program here checks:

* **C1, C2** (section 2): the two clock lemmas. Named sorries.
* **J1.** The bootstrap on [0,7] (section 1). Source: h4-k7-clock-direct-first-exit,
  read; not re-proved.
* **J2.** h12 (i), (ii) and hypothesis (1) of note 89 (section 1). Read.
* **J3.** Foundational calculus: the chain rule, the fundamental theorem of
  calculus, the mean value inequality, the Lagrange identity (machine-checked
  here), and the existence of a polar angle. Section 9.

## 1. Setting

Masses m1, m2, m3 > 0. Put M = m1 + m2, mu_i = m_i/M (mu1 + mu2 = 1),
gamma = m3/M > 0, c = max(mu1, mu2) > 0. Length unit a = initial osculating
inner semimajor axis; time unit sqrt(a^3/(G M)); so G M = 1 and the initial
inverse axis is one. Write q = x1 - x2, u = q', r = |q|,
Y = x3 - (mu1 x1 + mu2 x2), V = Y', R = |Y|, and

    rho = 2/r - |u|^2,   eps = |u|^2/2 - 1/r,   so rho = -2 eps,
    s = q x u,   B = q.T,   w0 = Y(0).V(0)/R(0).

Here T is the pair tide: q'' = -q/r^3 + T with T = gamma (F(x1) - F(x2)),
F(z) = (Y - z)/|Y - z|^3 (section 4). In these units a = -1/(2 eps) = 1/rho at
the start, so rho(0) = 1 and eps(0) = -1/2.

**Hypotheses.**

* **(J1, bootstrap.)** On [0,7]: the classical solution exists, and
  |rho - 1| <= 15 lambda, r < 2.04, |B| <= lambda r^2, |Y''| <= K,
  R'' >= -K, K = (1+gamma)/D^2, with lambda = 2 gamma/D^3 <= 1/1000 and D > 0
  as in note 89 (1). (Proved in h4-k7-clock-direct-first-exit; used, not
  re-proved.)
* **(J2, h12 and note 89 (1).)** At every t of the safe prefix, of any length T:
  h12 (i), (ii): r <= C1, R >= c1/p - 2 C1, a <= 1 + 4 C p^2, |Psi| <= C p^2,
  E <= -1/4, and |E + 1/2| <= eta p^2, -rho B(0) >= b0 p^2 with b0 >= 0. And
  hypothesis (1) of note 89 at D = R/(2a) holds at every t, with lambda <= 1/1000
  and 1/2 <= a <= 2. (Read; h12 itself is proved-conditional elsewhere.)

**Two spin cases.** Put sigma^2 = |s(0)|^2 / a(0)^2, the squared spin of the
rescaled (axis-unit) state. The two cases of section 2 are:

* **small spin:** sigma^2 <= 1/2;
* **bounded below:** sigma^2 > 1/2.

These are exhaustive: every state is in exactly one. (No other split is used.)

## 2. The two clocks, and (3\*)

The periapsis hit is proved by two complementary osculating clocks, chosen
because each degenerates where the other is regular.

### C1. The lifted eccentricity-vector angle (small spin)

When the spin is small the angular momentum nearly vanishes, so a
polar-angle clock is unavailable; but then the eccentricity is bounded away
from zero, and the eccentricity-vector angle is a good clock.

With rho = 2/r - |u|^2, y = q.u, and

    X = 1 - rho r,   Z = sqrt(rho) y,   e = |b|,  b = u x s - q/r,

the identity X^2 + Z^2 = e^2 holds (r2-g6a-kepler-identities (i), read; the
square is checked here, `the_eccentricity_vector_has_square_one_plus_two_eps_s_squared`).
Let theta be the lifted angle of (X, Z), well defined even when the angular
momentum vanishes. Then (note 89 section 3, hand)

    theta' = l/r + [ X (l' y + l B) + Z rho' r ] / e^2,   l = sqrt(rho),

and the bracket has magnitude below 14 lambda: |l'| <= 2.016 lambda/(2 sqrt(.985)),
|y| < 1.008, |B| <= lambda r^2 give the two coefficients bounded by 5.24 lambda
and 4.12 lambda, and sqrt(5.24^2 + 4.12^2) < 14 * (e>=1/2). Hence

    dt/dtheta <= (1 - e cos theta) / (rho^(3/2) - 14 lambda rho r)
              <= (1 - e0 cos theta + 29 lambda |cos theta|) / .94,

using rho r <= 2 and |e - e0| <= 29 lambda (the element-tube drift, read). A whole turn
takes at most (2 pi + .116)/.94 < 6.81 < 7. At a multiple of 2 pi, r = (1 - e)/rho, so
r <= 1 - e0 + 157 lambda at that time.

**C1 (statement).** Under J1 and small spin (sigma^2 <= 1/2), there is
t_m in [0, 6.81] with r(t_m) <= 1 - e0 + 157 lambda, e0 = sqrt(1 - |s(0)|^2).
**Named sorry `clock_one_lifted_eccentricity_angle`.** Its content is note 89
section 3. Its analytic steps (the theta' bound, the polar-angle existence, the
turn integral) are hand, not machine-checked.

### C2. The forced Binet / angular clock (spin bounded below)

When the spin is bounded below the polar angle phi is a regular clock
(d phi/dt = |s| / r^2, and |s| >= h0 > 0), and the radial motion is read from
Binet's forced equation in phi rather than from any time-integral: writing
u = 1/r and priming by d/d phi, the pair distance obeys a second-order ODE
whose forcing is the tide. Because the independent variable is the angle, the
periapsis is reached after exactly one turn in phi, and **no Duhamel step and
no double time-integration is used** — this is the point of the osculating
route. Its arithmetic is the same as note 89 section 4, which states the
equivalent tau-clock form (d tau = dt/r) and bounds it by variation of
constants:

    dr/dtau = y,   d^2 r/dtau^2 + r = 1 + f,   f = (1 - rho) r + r B,

with |f| <= (15 * 2.04 + 2.04^3) lambda < 39.2 lambda (J1). With
k(tau) = 1 + (r0 - 1) cos tau + y0 sin tau, the radial error is at most
157 lambda on [0, 2 pi], and t = int r dtau <= 2 pi (1 + 39.2 lambda) < 6.53 < 7.
So one turn is completed before time 6.53, and at the periapsis
r <= 1 - e0 + 157 lambda.

**C2 (statement).** Under J1 and spin bounded below (sigma^2 > 1/2), there is
t_m in [0, 6.53] with r(t_m) <= 1 - e0 + 157 lambda, e0 = sqrt(1 - |s(0)|^2).
**Named sorry `clock_two_forced_binet`.** Its content is the Binet angular
clock; the equivalent tau-clock arithmetic is written out in
r2-g6a-clock-lemma (read), whose three calculus steps (Duhamel, integrated
twice, integrals over a turn) this leaf does not use.

### The combination into (3\*)

C1 and C2 apply to complementary spin ranges, exhaustive by section 1. But their
time constants differ: C1 gives 6.81 and C2 gives 6.53. The **risk** flagged by
the strategy is exactly this — the small-spin clock gives 6.81, not 6.53, so a
*uniform* t_m <= 6.53 needs the small-spin branch refined or the Binet clock
extended to zero spin. Record it honestly:

**(3\*) assembled.** Under J1 and J2, for the spin-bounded-below case there is
t_m in [0, 6.53] with r(t_m) <= 1 - e0 + 157 lambda; for the small-spin case the
same holds with 6.53 replaced by 6.81 < 7. In both cases r(t_m) <= 1 - e0 + 157
lambda. If C1 is refined to 6.53, then (3\*) holds with t_m <= 6.53 for every
state.

The rest of the leaf is stated for the branch t_m <= 6.53, and applies verbatim
to the small-spin branch on replacing 6.53 by 6.81 (< 7). Nothing downstream
uses the value 6.53 itself, only t_m < 7 (section 5). So the assembly closes for
both branches, and the 6.53/6.81 distinction is recorded as residual R1.

## 3. The note-95 anchor conversion

In axis units (lengths over a, velocities over sqrt(a); the floor 1 is d = 1/a),
the rescaled state has rho_ax = 1 (H0), and the periapsis defect is

    theta = 2512 gamma a^4 / R^3 = 157 a * lambda_ax,   lambda_ax = 16 gamma a^3 / R^3.

This is the same as r3-k7-clock-anchor-hit-test section 2, re-derived here as
program theorems: `the_rescaled_inverse_axis_is_one`, `the_tide_coefficient_in_95_units`
(lambda_ax D^3 = 2 gamma with D = R/(2a)), `theta_is_157_a_lam` (2512 = 157 * 16,
and the extra factor a from R = 2 a D). With r_m = a r_max >= 1 (the floor at t_m)
and r_max <= 1 - e0 + 157 lambda_ax, we get, for every theta >= 0,

    a (1 - e) >= 1 - theta,   a >= 1 - theta,   w = -eps <= 1/2 + theta.

The last identity is `1/2 + theta - w = w (a - 1 + theta) + theta w (2a - 1)`,
both terms non-negative for a >= 1/2, a >= 1 - theta, theta >= 0 — no case split
and no smallness of theta (`the_energy_floor_from_the_axis_all_theta`). And
theta is cubic in p:

    theta c1^3 <= 321536 gamma p^3,   C0 = 321536 gamma / c1^3,

from a <= 2 (`the_axis_to_the_fourth_is_at_most_sixteen`), 2 p R >= c1
(`the_distance_to_the_third_body_is_half_the_scale`), and
8 * 2512 * 16 = 321536 (`the_periapsis_defect_is_cubic_in_p`,
`the_floor_in_terms_of_c0`). So eps(t0) >= -1/2 - C0 p^3 at an anchor.

## 4. eps' = u.T, from Newton

The pair equation is q'' = -q/r^3 + T (section 1). Where r > 0, r^2 = q.q gives
r' = q.u/r, so (1/r)' = -q.u/r^3; and (|u|^2/2)' = u.u' = u.q''. Hence eps is
C^1 and

    eps' = u.q'' + q.u/r^3 = u.(-q/r^3 + T) + q.u/r^3 = u.T.

The Kepler terms cancel: -(u.q)/r^3 + (q.u)/r^3 = 0. Checked at one instant
(`the_kepler_terms_cancel_in_the_energy_rate`) and sign-invariant under
q -> -q, u -> -u, T -> -T (`the_sign_flip_leaves_u_dot_tide_alone`). The
derivative itself is hand (J3).

## 5. The drift over 19.9, with K3

Put |u|^2 <= 2 kappa and |T| <= K p^3 with K = 128 gamma C1 / c1^3 (note 89
section 2, J1: |T| <= lambda r <= lambda C1 and 1/D^3 <= 64 p^3/c1^3 give
K = 2 gamma * 64 C1/c1^3). With V = sqrt(2 kappa), M = K p^3, the Lagrange
identity |u|^2 |T|^2 - (u.T)^2 = |u x T|^2 >= 0 gives |u.T| <= V M
(`lagrange_identity_for_three_components`, `the_rate_is_at_least_minus_speed_times_tide`).

By section 4 and the fundamental theorem of calculus, for 0 <= t0 <= t <= T,

    eps(t) - eps(t0) = int_{t0}^{t} u.T ds >= -(t - t0) V M.

If t - t0 <= 19.9 then, with K3 = V K = 128 gamma C1 sqrt(2 kappa)/c1^3,

    eps(t) >= eps(t0) - (199/10) K3 p^3.        (Drift)

Check: K3 c1^3 = 128 gamma C1 sqrt(2 kappa), and V K = sqrt(2 kappa) * 128 gamma C1/c1^3
(`the_drift_constant_is_k3_p_cubed`, `the_drift_over_at_most_nineteen_nine`).

## 6. The three-case assembly

Let C' = C0 + eta + C + (199/10) K3 and let 0 < p <= p0 (section 6.1).
For every t in [0, T]:

    eps(t) >= -1/2 - C' p^2.

**Cover** (`the_three_cases_cover_every_time`). W(t0) = 7 a(t0)^(3/2) < 19.9
(`the_window_is_below_19_9`: W^2 = 49 a^3 <= 392 < 396.01). For 0 <= t <= T:
either t + 19.9 <= T; or not, and then T >= 19.9 (case 2) or T < 19.9 (case 3).
The test t > T - 19.9 in case 2 is the negation of case 1.

1. **t + 19.9 <= T.** Anchor t0 = t. Its window ends at t + W < t + 19.9 <= T,
   so (3\*) applies and, by section 3, eps(t) >= -1/2 - C0 p^3. Since p^3 <= p^2
   (p <= 1) and the other terms of C' are >= 0, eps(t) >= -1/2 - C' p^2
   (`case_one_t_is_its_own_anchor`).
2. **T >= 19.9 and t > T - 19.9.** Anchor t0 = T - 19.9 >= 0. Its window ends
   before T (`the_anchor_window_in_case_two_ends_before_T`), so (3\*) applies
   and eps(t0) >= -1/2 - C0 p^3. Also 0 < t - t0 <= 19.9, so the drift gives
   eps(t) >= -1/2 - (C0 + (199/10) K3) p^3 >= -1/2 - C' p^2
   (`case_two_anchor_t_minus_19_9`). The anchor is not t itself: t has no window.
3. **T < 19.9.** Anchor t0 = 0, no window needed. By J2 (A4),
   eps(0) = E - rho B(0) + Psi >= -1/2 - eta p^2 + b0 p^2 - C p^2
   >= -1/2 - (eta + C) p^2 (b0 >= 0). Then 0 <= t <= T < 19.9, so the drift at
   t0 = 0 gives eps(t) >= -1/2 - (eta + C) p^2 - (199/10) K3 p^3 >= -1/2 - C' p^2
   (`case_three_short_prefix_anchor_zero`).

The three theorems and the cover are `the_inner_floor_assembly`.

### 6.1 The explicit p0

p0 = min of the five conditions (constants depend on masses and eta only):

1. p <= 1;
2. p <= c1/(4 C1) (so 2 p R >= c1 and the pair segment is >= c1/(4p) from body three);
3. C p^2 <= 1/4, i.e. p <= 1/(2 sqrt C) (so a <= 1 + 4 C p^2 <= 2 and eps < 0);
4. C0 p^3 <= 1/3, i.e. p <= (1/(3 C0))^(1/3) (so theta <= 1/3);
5. p <= the p0 of r2-g6a-hypothesis-check (hypothesis (1), lambda <= .001).

`p0_implies_the_five_conditions` and the two monotonicity theorems check that
p <= min(b_i) gives each condition.

## 7. The apoapsis counterexample

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md)
refutes the unconditional bound `e <= C p^2` at every time of a short safe prefix
(a sequence p_n -> 0 with e(0) = 1/2 exactly). Nothing here claims such a bound:
the eccentricity form holds only at a time with a window on one side inside the
prefix (its leaf), and (3\*) is a statement about r at the minimum t_m, not about
e. The energy floor (section 6) uses only rho(0) = 1 and J1, in agreement with
the counterexample.

## 8. The ρB and I consequences, and no circularity

From section 6, eps(t) >= -1/2 - C' p^2 on [0,T]. With the Jacobi identity
E = eps + rho B - Psi (h12 J1, read) and |Psi| <= C p^2, E <= -1/4:

    rho B = E - eps + Psi <= -1/4 + 1/2 + C' p^2 + C p^2 = 1/4 + (C' + C) p^2,

and (with rho B bounded below by h12 (ii) as -rho B <= C p^2, i.e. rho B >= -C p^2)
the two-sided bound on rho B. Since a = 1/rho = -1/(2 eps) and eps <= -1/4, I = sqrt(a)
satisfies I = 1 + O(p^2) in both directions (`the_rho_times_B_bound`,
`the_I_bound`). These are the same ρB and I consequences as h12 (b).

**(b') is not an input.** The two clock lemmas (C1, C2) use only J1 and
hypothesis (1), i.e. the floor at the anchor, not (b'). The drift (section 5)
uses only |u|^2 <= 2 kappa (from E <= -1/4) and the tide bound (from R, r). Case 3
uses -rho B(0) >= 0, an h12 hypothesis at t = 0. So (b') is not among its own
inputs. Read from r2-g6a-inner-floor-from-periapsis section 4 ("Not circular");
h12 (i), (ii) were not reproved here. **Residual R2:** if C1 or C2 were found to
use (b') on the window, the reduction would be circular; the clock lemmas as
stated do not.

## 9. Program, and what is shown

`uv run chemlean three_bodies/leaves/h4-k7-clock-osculating-floor-assembly.chem.py`:
`not finished (8 assertions, 46 theorems; resting 3 on sorry, 41 on assumptions)`.
`uv run chemlean --sorries` on it lists exactly the two clock lemmas:

    theorem 'clock_one_lifted_eccentricity_angle'   (C1, note 89 section 3)
    theorem 'clock_two_forced_binet'                (C2, note 89 section 4)
      waiting for them: theorem 'the_inner_floor_assembly'

The program checks, with exact rationals and no float: the constants 157 * 16 = 2512,
2 * 157 * 16 = 5024, 8 * 2512 * 16 = 321536, 15 * 2.04 + 2.04^3 < 39.2,
4 * 39.2 <= 157, 2 * 3.1416 * (1 + 39.2/1000) < 6.53 < 7, 14.112 < 15; the
forcing bound both signs; the clock error <= 157 lambda; the time 6.53; the
minimum 1 - e0 + 157 lambda; the two spin cases and their exhaustiveness; the
anchor conversion theta = 157 a lambda; theta <= C0 p^3; eps' = u.T; the drift
constant K3; and the three-case assembly.

Foundational calculus (J3), named and not machine-checked, as everywhere in k7:
the chain rule for r = |q| and 1/r; the fundamental theorem of calculus; the
mean value inequality; the Lagrange identity (machine-checked as a polynomial
identity); and the existence of a polar angle. chemlean has no derivative or
integral of a function, so these cannot be carried by the program.

## 10. What is open

* **R1 (the flagged risk).** C1 gives 6.81, C2 gives 6.53. A uniform (3\*) with
  t_m <= 6.53 needs C1 refined to 6.53, or the Binet clock extended to zero spin
  (where the polar angle degenerates). This is the "retain 6.53 rather than
  note 89's weaker 7" risk of the strategy.
* **R1' (a sharper defect is already available).** The
  [element-tube](h4-k7-clock-osculating-element-tube.md) (proved) gives the
  periapsis bound r_peri <= 1 - e0 + 46 lambda, sharper than the 157 lambda used
  here and carried by the task. If C1 and C2 are replaced by that element
  argument for the defect (keeping the clocks only for the time bound), (3\*)
  improves to defect 46 lambda. This leaf keeps 157 lambda as stated, in the
  note 89 / task form.
* **Consumer.** [h4-k7-clock-osculating-window-closure](h4-k7-clock-osculating-window-closure.md)
  consumes this leaf's (3\*) as its named sorry `N`; it is proved-conditional on
  this leaf, which is proved-conditional on C1 and C2.
* **C1, C2 themselves** are named sorries: their analytic arguments (note 89
  sections 3 and 4, implemented as the lifted-angle and Binet clocks) are hand,
  with the calculus of section 9. No second agent has checked them here.
* **J1, J2** are read from sibling leaves (bootstrap; h12). h12 (i), (ii) is
  proved-conditional elsewhere.
* Strict closure additionally needs a second agent to read the whole argument;
  that has not been done here. So `status = proved-conditional` and
  `strict_closed = false`.
