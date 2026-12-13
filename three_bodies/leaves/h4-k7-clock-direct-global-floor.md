# h4-k7-clock-direct-global-floor: the inner energy floor on every safe prefix

Serves **k7-clock** (the core's inner-floor component; it closes note 89 (3), part **(b')** of
[h12](h12-nearest-pair-trapped.md)). It replaces the present chain of conditional note-89 leaves for
the inner floor by one self-contained argument: the calculus and the assembly are proved in the body,
the Newtonian and h12 inputs are derived or named, and the scalar program is a sorry-free check.

**Status: proved-conditional.** Every analytic step is shown below, by hand. The program
[h4-k7-clock-direct-global-floor.chem.py](h4-k7-clock-direct-global-floor.chem.py) checks the exact
scalar and polynomial glue: `uv run chemlean` says "ok (5 assertions, 35 theorems; resting 33 on
assumptions)" and `--sorries` lists **nothing**. The 33 "assumptions" are the `given` hypotheses of
the scalar implications, discharged in the prose. It is **not** "proved" only because three inputs
are read, not derived here: **J2** (h12 (i), (ii) and the t = 0 data), **J3** (the first-exit
bootstrap S3 of note 89 section 2), and the note-95 Jacobi setting **J1**. No `sorry` and no open
reduction remains.

## Joins by reading, and sources

* **J1. The note-95 / h12 Jacobi setting.** [note 95](../notes/95-b-forced-pair.md) section 1, as
  read in [h12](h12-nearest-pair-trapped.md) J1 and
  [r2-g6a-units-dictionary](r2-g6a-units-dictionary.md) sections 1 to 3: q, Y, u, V, r, R, s, h,
  eps, B, Psi, b, L, E and p = rho sqrt(K_J)/|L|, with the identities E = eps + rho B - Psi and
  L = s + rho h at every time, and the inner equation q'' = -q/r^3 + T. **Read**, not re-derived.
* **J2. h12 (i), (ii) and the t = 0 data.** [h12](h12-nearest-pair-trapped.md) parts (i) and (ii)
  (its proof, in full): r = d12 <= C1; R >= c1/p - 2 C1; |s| <= C; |h| = sqrt(K_J)/p + O(1);
  |Psi| <= C p^2; rho B >= -C p^2; eps <= -1/2 + C p^2 and a <= 1 + 4 C p^2, at every time of a
  safe prefix of any length; and at t = 0, |E + 1/2| <= eta p^2 and -rho B(0) >= b0 p^2 >= 0. These
  do **not** use (b'). **Read**. (h12's own part (b) is the step closed here.)
* **J3. The first-exit bootstrap S3.** [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md),
  section 1, items 1 to 4: under note 89 condition (1), lambda <= 1/1000 and a classical solution on
  the window, |rho - 1| < 15 lambda, r < 2.04, r|u| < 1.008, |T| <= lambda r, |B| <= lambda r^2, and
  every pair-segment point is at distance > D from body three. **Read in full**; its proof is not
  re-audited. Condition (1) is a hypothesis of the anchor lemma (section 7 below).
* **J4. Foundational real analysis**, applied to functions shown to be C^1 or C^2: the fundamental
  theorem of calculus, the chain rule, the product rule, the mean value theorem (a C^1 function with
  zero derivative on an interval is constant) and its integral form (the mean value inequality), the
  inverse function theorem, continuity of rho, R and the gaps, the intermediate value theorem, and
  cos^2 u + sin^2 u = 1 with every unit vector being (cos u, sin u). These are the bedrock of the
  whole k7 core. chemlean has no derivative and no integral, so they cannot be machine-checked; they
  are **named here, not hidden**. They are not a source.
* **J5. pi < 3.1416**, classical (Archimedes gives pi < 22/7), **quoted**, used only for the numbers
  6.53 and 7.
* **Sources read for the clock layer**, whose algebra is reused: [r3-k7-clock-duhamel](r3-k7-clock-duhamel.md),
  [r3-k7-clock-integrated-twice](r3-k7-clock-integrated-twice.md), [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md),
  [r3-k7-clock-regularised-ode](r3-k7-clock-regularised-ode.md), [r3-k7-clock-tide-field-bound](r3-k7-clock-tide-field-bound.md),
  [r3-k7-clock-energy-drift](r3-k7-clock-energy-drift.md), [r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md),
  [r3-k7-clock-continuation](r3-k7-clock-continuation.md), **read in full**. No outside paper is
  used and nothing rests on one. No float run is used.

## 1. Setting and statement

Masses m1, m2, m3 > 0. M = m1 + m2, mu_i = m_i/M, gamma = m3/M > 0, c = max(mu_1, mu_2) in (0, 1).
Units (note 95): lengths in the pair floor d = 1, time in sqrt(d^3/(G M)), energy in G m1 m2 / d. In
these units the inner equation is q'' = -q/r^3 + T and eps = |u|^2/2 - 1/r. Put K_J = 1 + gamma
(the Jacobi constant) and kappa = Sum mu_ij (the constant of h12 Step 1). A **safe prefix** [0, T]
means all three gaps are >= 1 at every time of [0, T] (h12 J3).

Constants, depending on the masses and eta only:
C0 = 321536 gamma / c1^3, K = 128 gamma C1 / c1^3, K3 = 128 gamma C1 sqrt(2 kappa) / c1^3 = sqrt(2 kappa) K,
C' = C0 + eta + C + (199/10) K3. Let p0 be the minimum of: p <= 1; p <= c1/(4 C1); C p^2 <= 1/4;
C0 p^3 <= 1/3; C' p^2 <= 1/2; and the p0 of h12 and of note 89 condition (1) (lambda <= 1/1000).

> **Lemma (the global inner floor).** Fix the masses and eta, and let 0 < p < p0. On every safe
> prefix [0, T] of any length T >= 0, for every t in [0, T]:
>
>     eps(t) >= -1/2 - C' p^2.                                    (G)
>
> Consequently rho B(t) = E - eps + Psi <= (eta + C + C') p^2, and the osculating axis
> a = -1/(2 eps) and its square root I = sqrt(a) satisfy a(t) >= 1 - 2 C' p^2 and I(t) >= 1 - 2 C' p^2.

This is h12 (b') with an explicit constant, for **every** T >= 0. The three task-named inputs are:
h12's t = 0 data (J2), the anchor (periapsis) bound A1 = section 7 below (proved here from the clock
of section 6 and the bootstrap S3 = J3), and the drift A2 = section 6 (derived here from Newton and
the tide bound of section 4). The window clause that the apoapsis counterexample forces is the
hypothesis of A1; section 11 records why nothing here contradicts that counterexample.

## 2. Component 1a. The equations, from Newton-J1

With GM = 1 and the mass fractions mu_i, Newton's law gives
x1'' = mu2 (x2-x1)/|x2-x1|^3 + gamma (x3-x1)/|x3-x1|^3 and cyclically. With x1 = mu2 q,
x2 = -mu1 q (so |x_i| <= c r) and Y = x3 - (mu1 x1 + mu2 x2), subtracting the two pair equations
cancels the mutual terms and gives

    q'' = -q/r^3 + T,     T = gamma (F(x1) - F(x2)),     F(z) = (Y - z)/|Y - z|^3.       (2.1)

This is (2.1) of h4-k7-clock-direct-first-exit, restated. For W != 0 put G(W) = W |W|^{-3}; then
DG(W) = I |W|^{-3} - 3 W W^T |W|^{-5} and

    |DG(W) v| <= 2 |v| / |W|^3,                                                          (2.2)

because with W = |W| n, v = a n + b (a = n·v, b·n = 0), DG(W) v = -2 a n/|W|^3 + b/|W|^3 and
|DG(W) v|^2 = (4a^2 + |b|^2)/|W|^6 <= 4|v|^2/|W|^6. The constant is sharp (v = W). The polynomial
form of (2.2), |3(W·v)W - |W|^2 v|^2 <= 4|W|^4|v|^2, is checked in the program
(`the_tide_is_cubic_in_p` uses its scalar consequence). [Component 1a: hand, J4.]

## 3. Component 1b. The kinetic bound |u|^2 <= 2 kappa

At time t, E = Tk + U with Tk the total kinetic energy over the CM frame, U = -Sum mu_ij/d_ij the
total potential. Every gap is >= 1, so U >= -Sum mu_ij = -kappa; and E <= -1/4 (because
|E + 1/2| <= eta p^2 <= 1/4 by h12 J2). Hence 0 <= Tk <= -1/4 - U <= -1/4 + kappa <= kappa. The
pair's relative kinetic energy (1/2) mu_red |u|^2 (mu_red the inner reduced mass, equal to 1 in
these units) is a term of Tk, so (1/2)|u|^2 <= Tk <= kappa and

    |u|^2 <= 2 kappa.                                                                    (3.1)

Program: `the_total_kinetic_energy_is_at_most_kappa`, `the_inner_speed_is_bounded`. This derives the
first input of A2 that r3-k7-clock-energy-drift took as a hypothesis. [Component 1b: hand, J2 + J4;
the identification of kappa with the pair's constant is J2.]

## 4. Component 2. The segment tide bound |T| <= K p^3

Write D for the least distance from body 3 to the pair segment [x1, x2]. For z on the segment,
z = x_c + s q with s in [-mu1, mu2], so |z - x_c| = |s| r <= c r <= C1. With R = |Y| >= c1/p - 2 C1
(h12 (ii)), the triangle inequality gives

    D >= R - c r >= R - C1 >= c1/p - 3 C1 >= c1/(4p),                                  (4.1)

since 3 C1 <= (3/4)(c1/p) for p <= c1/(4 C1). By the mean value inequality (J4) along the segment,
using (2.2), |F(x1) - F(x2)| <= 2 r / D^3; multiplying by gamma and using |T| = gamma |F(x1) - F(x2)|,
r <= C1, and 1/D <= 4p/c1 from (4.1),

    |T| <= 2 gamma r / D^3 <= 2 gamma C1 (4p/c1)^3 = 128 gamma C1 p^3 / c1^3 = K p^3.    (4.2)

Program: `the_segment_is_far_from_body_three`, `the_tide_is_cubic_in_p` (it multiplies through by
c1^3 and uses c1 <= 4 p D, 2 * 4^3 = 128). This derives the second input of A2. The constant 128 is
not the sharp one for the segment hypothesis (2 gamma r/D^3 with r <= C1 and D >= c1/(2p) gives 16);
128 is the value the task names and it is valid. [Component 2: hand, J2 + J4.]

## 5. Component 3. The energy drift A2: eps' = u.T

Where r >= 1, r is C^1 with r' = (q·u)/r, so (1/r)' = -(q·u)/r^3 and (|u|^2/2)' = u·q''. Hence eps
is C^1 and

    eps' = u·q'' + (q·u)/r^3 = u·(-q/r^3 + T) + (q·u)/r^3 = u·T;                          (5.1)

the Kepler terms cancel. The sign convention of q is irrelevant ((q,u,T) -> (-q,-u,-T) keeps u·T).
Program: `the_kepler_terms_cancel_in_the_energy_rate`. Put V = sqrt(2 kappa), M3 = K p^3. By the
Lagrange identity |u|^2|T|^2 - (u·T)^2 = |u x T|^2 >= 0 (checked, `lagrange_identity_for_three_components`),
and |u|^2 <= V^2 (3.1), |T|^2 <= M3^2 (4.2), there is u·T >= -V M3 (program
`the_rate_is_at_least_minus_speed_times_tide`, `the_squared_bounds_multiply`). By the fundamental
theorem of calculus applied to eps on [t0, t] and the mean value inequality (J4), for
0 <= t0 <= t <= T,

    eps(t) >= eps(t0) - (t - t0) sqrt(2 kappa) K p^3.                                    (5.2)

For t - t0 <= 19.9 this is eps(t) >= eps(t0) - (199/10) K3 p^3, since V M3 = sqrt(2 kappa) K p^3 =
K3 p^3 (program `the_drift_over_at_most_nineteen_nine`, `the_drift_constant_is_k3`). This is A2,
there stated as a hypothesis. [Component 3: hand, J1 + J4.]

## 6. Component 4. The Sundman clock and the hit test (3*)

Fix an anchor t0 with the forward window [t0, t0 + W(t0)], W = 7 a^{3/2}, inside [0, T]. Rescale the
solution on that window to axis units of a = a(t0) (lengths over a, time over a^{3/2}, velocities
times sqrt(a); gamma does not rescale). The rescaled state at the anchor has rho = 1 (H0), by
definition of a and eps. On the window the hypotheses of the anchor lemma hold: h12 (ii) gives
R >= c1/p - 2 C1 and eps <= -1/2 + C p^2 < 0; the floor gives all gaps >= 1; and condition (1) of
note 89 holds at D = R_ax/2 = R/(2a) with lambda = 2 gamma/D^3 <= 1/1000 (a hypothesis here). Then:

1. **Clock.** tau(t) = int_0^t ds/r is C^1 with tau' = 1/r > 0, a bijection [0, 7] -> [0, T*] with
   inverse t(tau), dt/dtau = r. Hence d/dtau = r d/dt.
2. **Regularised ODE.** With rho = 2/r - |u|^2, y = q·u, B = q·T, f = (1-rho) r + r B, the clock
   gives dr/dtau = y and r_tautau + r = 1 + f. With k = 1 + (r0-1) cos tau + y0 sin tau, delta = r - k
   solves delta'' + delta = f, delta(0) = delta'(0) = 0. (Hand: r^2 = q·q, y' = |u|^2 - 1/r + B.)
3. **Forcing bound.** S3 (J3) gives |rho - 1| < 15 lambda, r < 2.04, |B| <= lambda r^2, so
   |f| <= (15 * 2.04 + 2.04^3) lambda = 39.089664 lambda < 39.2 lambda =: M. Program:
   `the_forcing_bound_is_below_thirty_nine_point_two_lambda`.
4. **Duhamel.** For tau in [0, T*], delta(tau) = int_0^tau f(z) sin(tau - z) dz. (Hand: split the
   kernel, differentiate the two resulting integrals by the product rule, and compare with delta by
   the uniqueness energy argument (w')^2 + w^2 constant.) With |f| <= M and int_0^tau |sin| <= 4,
   |delta(tau)| <= 4 M = 156.8 lambda <= 157 lambda. Program: `the_clock_error_is_at_most_157_lambda`.
5. **Integrated twice.** int_0^{T1} delta = int_0^{T1} f(z)(1 - cos(T1 - z)) dz; the kernel is >= 0,
   and int_0^{T1}(1 - cos u) du = T1 - sin T1 <= 2 pi for T1 <= 2 pi, so |int delta| <= 2 pi M.
6. **Turn integrals.** int_0^{2pi}(1 + A cos u + B sin u) du = 2 pi; and k >= 0 (below), so
   int_0^{T1} k <= 2 pi for T1 <= 2 pi.
7. **Time and continuation.** t(T1) = int_0^{T1} k + int_0^{T1} delta <= 2 pi (1 + 39.2 lambda) < 6.53
   for lambda <= 1/1000 (pi < 3.1416). Program: `total_time_of_one_turn_is_below_6_53`. If T1 = min(T*, 2 pi)
   equalled T* then t(T1) = 7 > 6.53, a contradiction; so T* > 2 pi, T1 = 2 pi. Program:
   `clock_must_reach_a_full_turn`.
8. **The polar-angle minimum.** rho = 1 at the anchor gives (r0 - 1)^2 + y0^2 = 1 - |s0|^2, so with
   e0 = sqrt(1 - |s0|^2) >= 0, k = 1 + (r0-1) cos tau + y0 sin tau >= 1 - e0, with equality at the
   phase (cos, sin) = (-(r0-1)/e0, -y0/e0) (if e0 = 0, k = 1). Hence there is tau_m in [0, 2 pi]
   with k(tau_m) = 1 - e0, and r(tau_m) = k(tau_m) + delta(tau_m) <= 1 - e0 + 157 lambda. Program:
   `minimum_of_the_gap_within_one_turn`, `hit_test_contrapositive_axis_units`.

This is the hit test (3*) in axis units: **there is t_m in [0, 6.53] (axis time) with
r(t_m) <= 1 - e0 + 157 lambda**, and it is true for every solution on the window with H0, condition
(1) and the floor. Its only dynamical input is S3 (J3, proved). [Components 4 and 5: hand, J3 + J4.]

## 7. Component 5 (continued). The anchor conversion A1

Rescale back to note-95 units: t_m (axis) is a^{3/2} t_m <= a^{3/2} * 6.53 < 7 a^{3/2} = W(t0) of
note-95 time, inside the window, so the pair gap there is >= 1 and r_m := a r_max >= 1. With
r_max <= 1 - e0 + 157 lambda, multiply by a:

    a (1 - e0) >= 1 - 157 a lambda = 1 - theta,     theta = 2512 gamma a^4 / R^3,            (7.1)

where lambda = 16 gamma a^3/R^3 (from D = R/(2a)) and 157 * 16 = 2512: program `theta_is_157_a_lam`,
`periapsis_from_the_hit_test`. The osculating eccentricity e equals e0 (both are sqrt(1 - |s|^2/a) in
axis units, by the Kepler identity |A|^2 = 1 + 2 eps |s|^2, A = u x s - q/r; program names in
h4-k7-clock-direct-anchor-conversion), so a(1 - e) >= 1 - theta. Only e >= 0 is then used:
a >= a(1 - e) >= 1 - theta. Program: `the_axis_is_at_least_one_minus_theta`. And theta is cubic:
a <= 2 gives a^4 <= 16 (`the_axis_to_the_fourth_is_at_most_sixteen`), R >= c1/(2p) gives
c1 <= 2 p R, so theta c1^3 <= 321536 gamma p^3, i.e.

    theta <= C0 p^3,                                                                        (7.3)

program `the_periapsis_defect_is_cubic_in_p`. With 2 a w = 1 and a >= 1/2 (`the_axis_is_at_least_one_half`,
from the floor and eps < 0), the identity 1/2 + theta - w = w (a - 1 + theta) + theta w (2a - 1)
gives w <= 1/2 + theta for **every** theta >= 0 (program `the_energy_floor_from_the_axis_all_theta`,
`the_floor_in_terms_of_c0`), that is

    eps(t0) = -w >= -1/2 - theta >= -1/2 - C0 p^3,   hence eps(t0) >= -1/2 - C0 p^2.       (7.4)

So **A1** holds at every windowed anchor, and its proof is the clock of section 6 plus the bootstrap
J3: the anchor lemma, turned from a given into a proved input. [Component 5: hand, J2 + J3 + J4.]

## 8. Component 6. The three cases and the global floor

W(t0)^2 = 49 a^3 <= 392 < 396.01 = 19.9^2, so W < 19.9 (program `the_window_is_below_nineteen_nine`).

**Cover.** For 0 <= t <= T exactly one of the three cases holds (program `the_three_cases_cover_every_time`):

1. **t + 19.9 <= T.** Anchor t0 = t. Its window [t, t + W] lies in [0, T], since W < 19.9 <= T - t.
   By (7.4), eps(t) >= -1/2 - C0 p^3 >= -1/2 - C0 p^2 >= -1/2 - C' p^2. Program:
   `case_one_t_is_its_own_anchor`.
2. **T >= 19.9 and t > T - 19.9.** Anchor t0 = T - 19.9 >= 0. Its window ends strictly before
   t0 + 19.9 = T (program `the_anchor_window_in_case_two_ends_before_T`), so it lies in [0, T] and
   (7.4) gives eps(t0) >= -1/2 - C0 p^3. Also 0 < t - t0 <= 19.9, so (5.2) gives
   eps(t) >= -1/2 - (C0 + (199/10) K3) p^3 >= -1/2 - C' p^2, as p^3 <= p^2 and the other terms of C'
   are >= 0. Program: `case_two_anchor_t_minus_19_9`. The anchor is **not** t itself: t has no
   window (t + W may exceed T), which is why the drift step is needed.
3. **T < 19.9.** Anchor t0 = 0, no window needed. At t = 0, eps(0) = E - rho B + Psi
   = E + (-rho B) + Psi >= -1/2 - eta p^2 + b0 p^2 - C p^2 >= -1/2 - (eta + C) p^2 (using the h12
   t = 0 data J2 and b0 >= 0). Then 0 <= t <= T < 19.9, so (5.2) gives
   eps(t) >= -1/2 - (eta + C) p^2 - (199/10) K3 p^3 >= -1/2 - C' p^2. Program:
   `case_three_short_prefix_anchor_zero`.

The three cases exhaust [0, T], so (G) holds for every t. Program `the_floor_at_an_anchor`,
`the_global_inner_floor`.

## 9. The consequences rhoB and I

* **Outer binding from above.** rho B = E - eps + Psi <= (-1/2 + eta p^2) - (-1/2 - C' p^2) + C p^2
  = (eta + C + C') p^2, using |E + 1/2| <= eta p^2 (J2) and Psi <= C p^2 (J2). Program:
  `the_outer_binding_is_bounded_above`.
* **Inner axis from below.** eps <= -1/2 (J2) and (G) give -1/2 - C' p^2 <= eps <= -1/2, so
  a = -1/(2 eps) satisfies 1 <= a <= 1/(1 - 2 C' p^2) ... in the lower direction
  a = 1/(-2eps) >= 1/(1 + 2 C' p^2) >= 1 - 2 C' p^2 (for C' p^2 <= 1/2), and then
  I = sqrt(a) >= sqrt(1 - 2 C' p^2) >= 1 - 2 C' p^2 ((1 - y)^2 <= 1 - y for 0 <= y <= 1). Program:
  `the_axis_floor_gives_the_inner_scalar_floor`. This gives I = 1 + O(p^2) in **both** directions,
  closing the lower half that h12 (ii) left open.

## 10. Non-circularity: none of the inputs uses (b')

(b') = (G) is used by no hypothesis of this lemma. The inputs are: h12 (i), (ii) and the t = 0 data
(J2), which h12 proves for any T >= 0 **without** (b') (h12 J3, section "What tau1 does now"); the
bootstrap S3 (J3), proved from condition (1), lambda <= 1/1000, rho(0) = 1 and the existence of a
classical solution, none of which mentions eps or a; the drift A2, proved in section 5 from
|u|^2 <= 2 kappa (section 3, from E <= -1/4) and the tide bound (section 4, from h12 (ii) and the
floor); and the anchor bound A1, proved in sections 6 and 7 from S3 and h12 (ii) through the clock,
which bounds r below the floor, not eps. From (G) one then recovers rho B <= C p^2 and I = 1 + O(p^2),
which are what later leaves want; those are consequences, not inputs. Case 3 uses -rho B(0) >= 0 and
the E-hypothesis at t = 0, both h12 hypotheses, and nothing at later times. So (b') is not an input
to any of its own hypotheses. (One residual reading: if the hit test (3*) itself were later found to
use (b') at the anchor, the reduction would be circular; the anchor lemma of sections 6 and 7 states
it uses only H0, condition (1), the floor and S3.)

## 11. The apoapsis counterexample is respected

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) refutes "e <= C p^2 at
every time of a short safe prefix" for 0 < b0 < min(eta, lambda/2): a sequence with a = 1, e(0) = 1/2
exactly, R of order 1/p^2, safe prefix [0, 4], inner energy eps = -1/2 exactly. This lemma makes no
eccentricity claim; it claims only (G), and eps = -1/2 is consistent with (G) at every p. The window
clause that the counterexample forces is exactly the hypothesis of A1 (a window inside [0, T]); the
counterexample's prefix has T = 4 < W = 7, so **no** time of it has a window and A1 is vacuous there:
the counterexample is covered by case 3 (T < 19.9), whose anchor is t = 0 and whose input is the
h12 t = 0 data, not a window. So the counterexample is not contradicted and is not dodged: it is the
reason the three cases are stated separately and A1 requires a window.

## 12. The explicit p0

p0 = the minimum of: p <= 1; p <= c1/(4 C1); C p^2 <= 1/4; C0 p^3 <= 1/3; C' p^2 <= 1/2; and the p0
of h12 and of note 89 condition (1). All constants depend on the masses and eta only. Program:
`the_window_is_below_nineteen_nine` and the smallness `given`s of the case theorems check the
monotone steps (p <= b gives C p^2 <= C b^2 and C0 p^3 <= C0 b^3).

## 13. What is shown, and what is open

* **Shown by hand, in the body:** the Newtonian equations and the field bound (2.1), (2.2); the
  kinetic bound (3.1); the segment tide bound (4.2); the energy drift (5.1), (5.2); the Sundman
  clock, the regularised ODE, Duhamel, the integration twice, the turn integrals, the time bound
  T* > 2 pi, the polar-angle minimum and the hit test (3*) (section 6); the anchor conversion A1
  (section 7); the three-case assembly and (G) (section 8); and the consequences (section 9).
* **Checked by the program, no sorry:** all the exact scalar and polynomial glue above (35 theorems,
  5 assertions, `--sorries` empty).
* **Read, not derived (Joints J1, J2, J3):** the note-95 Jacobi setting; h12 (i), (ii) and the t = 0
  data; the first-exit bootstrap S3. These are the only dynamical inputs; none uses (b').
* **Foundational, not sources (J4, J5):** the calculus and topology of section "Joins", and
  pi < 3.1416.
* **Open:** none in this leaf beyond J1 to J3. h12 (b') is closed here (as proved-conditional on
  J1 to J3). A **second reader** is needed for strict closure: to check the clock chain of section 6
  against the four calculus leaves, the first-exit proof (J3), and the three cases, for missing
  cases. That independent check has not been performed here.

## 14. Checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-direct-global-floor.chem.py`: "ok (5 assertions, 35
theorems; resting 33 on assumptions)". `uv run chemlean --sorries ...`: the same line; it lists no
`sorry`. The program is self-contained: it does not `use` any sorried program. Negative controls
(exact, at the end of the program): the extremal configuration attains the tide constant 128 = 2 *
4^3 (so 127 is too small), and 2511 is too small for the periapsis defect. The full suite and ruff
were not run, by instruction.
