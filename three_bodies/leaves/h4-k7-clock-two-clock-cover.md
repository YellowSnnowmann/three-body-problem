# h4-k7-clock-two-clock-cover: what each clock closes, and the exact region that stays open

Serves core `k7-clock` (Strategy 2, the two-clock osculating-element closure) and the note-95
anchor conversion. This file is the **assembly**: it takes a periapsis hit at an anchor, converts
it to `a(1-e) >= 1 - theta`, and feeds the three-case tiling for the inner floor `(b')`. It also
states **exactly** what each of the two clocks closes.

Program: [h4-k7-clock-two-clock-cover.chem.py](h4-k7-clock-two-clock-cover.chem.py). It runs
`not finished (50 theorems; resting 11 on sorry, 28 on assumptions)`; every number is an exact
rational, no float.

**Status: proved-conditional, kind assembly.** This file's own claims — the cover `B1`, the
*convexity coverage* of the angular clock (section 3), the fold, `theta = 157 a lambda`,
`theta <= C0 p^3`, the energy floor for every `theta >= 0`, the three-case tiling, and the
obstruction arithmetic — are shown below or in the program. Its conditions are (a) the **lifted
clock** `C1` (`|s0| <= 1/2`), read from the proved-conditional sibling
[h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md); (b) the **tau clock** `C2a`
(every spin), read from the proved sibling
[h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md); (c) the angular
clock's periapsis, which section 3 shows is the tau oscillator's (the same radial motion in the
angle variable), so the conclusion is covered by `C2a`; and (d) the foundational real-analysis base
every `k7` leaf names.

**What this escalation changes.** The previous pass recorded the angular clock's periapsis as
*open* — existence and timing — citing a fixed-`h0` Sturm bound `W1 > R0`. That bound belongs to
the **fixed-`h0`** Kepler comparison, which is the wrong reference (section 8). Compared instead
with the **osculating** clock, existence is **closed outside one phase window** for
`e0 > 392 lambda` by convexity of the oscillating tau-clock radius (section 3), a strict
improvement: the region left undecided is now exactly the phase window `a in (2 pi/3, pi)` and the
near-circular range `e0 <= 392 lambda` (section 8), not the whole branch. The timing is shown
(section 4) to need the integrated-twice (Fubini) identity, so the angular clock is **not**
Duhamel-free; the cover's own conclusion uses the tau clock.

Strict closure (a second agent, no `sorry`, no read-only join, no open reduction) is **not** met:
the hit is a read join, the window stays open, and the calculus is named.

## Sources, and whether I read them

* [h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md): **read in full.** The `C1`
  clock for `|s0| <= 1/2`: a periapsis by `t_m <= 6.53`, `r <= 1 - e0 + 44 lambda`,
  `e >= 0.837`. Proved-conditional (four calculus `sorry`, one read join). This is the `C1` read
  join.
* [h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md): **read in
  full.** `(3*)`, the note-95 conversion, `(PERI)`, the energy floor, the cubic bound. Proved;
  `--sorries` empty. This is the `C2a` read join.
* [h4-k7-clock-binet-periapsis](h4-k7-clock-binet-periapsis.md): **read in full.** The angular
  clock is genuine; the forced Binet system is derived from Newton; the periapsis constant is
  `r <= (1 - e0 + 29 lambda)/(1 - 15 lambda) <= 1 - e0 + 45 lambda` **given** a periapsis. Its
  section 6 is the **crude fixed-`h`** comparison obstruction (the wrong reference, section 8).
* [h4-k7-clock-binet-timing](h4-k7-clock-binet-timing.md): **read in full.** The engine of
  section 3: the tau-clock convexity comparison `(CV)` (a genuine periapsis for `e0 > 392 lambda`
  on every phase but `a in (2 pi/3, pi)`), the window `(W)`, the two named calculus `sorry`, and
  the bound-only reductions. The convexity argument of section 3 is **its**, restated and
  re-checked here (its program's scalars re-derived in mine); the phase algebra, the endpoint
  thresholds and the window boundary are re-derived here.
* [h4-k7-clock-osculating-floor-assembly](h4-k7-clock-osculating-floor-assembly.md),
  [h4-k7-clock-osculating-window-closure](h4-k7-clock-osculating-window-closure.md),
  [h4-k7-clock-osculating-element-tube](h4-k7-clock-osculating-element-tube.md),
  [h4-k7-clock-direct-sundman-oscillator](h4-k7-clock-direct-sundman-oscillator.md): **read in
  full.** The assembly's own `C2` is the tau clock (note 89 section 4); the element tube gives
  `|s - s0| <= 29 lambda`, `|e - e0| <= 29 lambda`; the oscillator gives `|f| < 39.2 lambda`,
  the turn integrals and `t(2 pi) < 6.53`. The mechanism of sections 3, 4 and 7 is theirs.
* [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md) (the integrals and `6.53`),
  [r3-k7-clock-inner-floor-assembly](r3-k7-clock-inner-floor-assembly.md) (the three-case tiling
  and `C'`), [r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md) (`(3*)`),
  [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) (the window
  clause): **read in full.** The conversion arithmetic, the tiling, the counterexample are
  theirs; re-proved here, not imported as a premise.
* [note 89, sections 1 to 5](../notes/89-b-binary-clock.md): **read in full.** Section 3 is the
  lifted clock, section 4 the tau/forced oscillator, section 5 the physical inequalities.
* [H-ROUND3.md](H-ROUND3.md) (section k7), [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md)
  (G6a), `LEAF_B.md` sections H, H6, H7: **read**.
* No outside paper was read; nothing rests on one. `pi < 3.1416` is the one quoted fact
  (Archimedes), used only for the numbers `6.53` and `7`, with `3.1415 < pi < 3.1416` as a bracket.
  Every number is exact; no float run.

## Joins that no program here checks

The read use of `C1` (named `sorry_lifted_clock_hit`) and of `C2a` (named
`sorry_single_clock_hit`). The two named calculus `sorry` of the angular clock (the IVT/convexity
crossing `sorry_analysis_base_ivt_convexity`, and the turn-integral/integrated-twice identity
`sorry_analysis_base_turn_integral_calculus`). The output of the convexity comparison is
binet-timing's, restated (a read join). The reading that `(3*)` at the anchor and the energy drift
give `(b')` on `[0,T]` (A3 of the sibling assembly). The tiling's inputs A1 (the hit) and A2 (the
drift over `19.9`) are the `given` of its theorems; the case-1 anchor `t` and the case-2 anchor
`T - 19.9` each need their forward window `[t0, t0 + W]` inside `[0,T]`, with `W = 7 a^{3/2} <
19.9`, and that scalar fit is now program-checked (`the_window_is_below_19_9`,
`the_anchor_window_in_case_one_ends_before_T`, `the_anchor_window_in_case_two_ends_before_T`), not
a reading. The branch selection is **not** made here, as
the hit does not branch. The bootstrap `J1` and the h12 data `J2` are taken as given (as in every
`k7` leaf), not re-derived.

## 1. Setting, and the cover B1

At a forward anchor `t0` of a safe prefix `[0,T]`, with `[t0, t0 + 7 a^{3/2}]` inside `[0,T]`,
note-95 units: pair floor `1`, `eps = |u|^2/2 - 1/r`, `w = -eps`, `a = 1/(2w)`, `R = |Y|`,
`gamma = m3/(m1+m2)`. Rescale to axis units (lengths `÷ a`, times `× a^{3/2}`); the rescaled state
has `rho0 = 1` and osculating eccentricity `e0^2 = 1 - rho0 |s_ax(0)|^2 = 1 - |s0|^2`, where
`s0 := s_ax(0)` is the axis-unit spin. `e0 >= 0` gives `|s0| <= 1` (program
`spin_is_at_most_one`).

> **Lemma B1 (cover).** For every real `s0`, `|s0| <= 1/2` or `|s0| >= 1/2`. With `|s0| <= 1` these
> cover every inner state.

*Proof.* `s0 <= -1/2`, `-1/2 < s0 <= 1/2`, `s0 > 1/2` are exhaustive (program
`two_spin_regimes_cover_every_spin`, by cases). `square` QED.

## 2. The two clocks, and the three branch hits

* **C1 — the lifted eccentricity-vector angle**, for `|s0| <= 1/2` (so `e0 >= sqrt(3)/2`, large
  eccentricity: the polar angle degenerates, but `e` is bounded below, and the angle of
  `(X, Z) = (1 - rho r, sqrt(rho) y)` — a lift that survives `s = 0` — is a clock).
* **C2 — the true-anomaly (angular) clock**, for `|s0| >= 1/2` (so `h = |s| >= 1/2 - 29 lambda > 0`
  is bounded below, and `phi_dot = |s|/r^2` is genuine; the forced Binet system carries the radial
  motion). This is the clock the strategy says must be closed "by a Sturm/convexity comparison".
* A spin-free third clock, the **tau (Sundman) clock** `d tau/dt = 1/r`, is the assembly's own
  `C2` (note 89 section 4). The Binet system and the tau oscillator are **the same** radial motion
  in two variables: `u = 1/r` and `' = d/d phi`, with `phi_dot = h/r^2`, give
  `u'' + u = 1/h^2 - h' u'/h - T_r/(h^2 u^2)`, and the periapsis `y = q.u = 0` is `u' = -y/h = 0`
  in the angular clock and `r_tau = y = 0` in the tau clock. So the "Sturm/convexity comparison"
  for the angular clock acts on the tau oscillator. I keep two readings apart: **C2a** = the tau
  clock (closes, section 7), **C2b** = its coverage as the angular clock (sections 3, 4, 8).

What the parent consumes is `(3*)` — a small radius `r(t_m) <= 1 - e0 + 157 lambda` at some
`t_m < 7` axis units — and the floor `(b')`. It does not consume a genuine periapsis; the lemma's
*words* ("a periapsis") are the stronger claim, and sections 3 and 8 state exactly where the
stronger claim holds.

## 3. C2b: the angular clock closes existence outside the window (new)

The regime is `|s0| >= 1/2`, so `e0 = sqrt(1 - h0^2) <= sqrt(3)/2`. In the tau clock
(`d tau/dt = 1/r`, so `r_tau = y`), from Newton,

    r_tautau + r = 1 + f,   f = (1 - rho) r + r B,   |f| <= (15·2.04 + 2.04^3) lambda
                                                            = 39.089664 lambda < 39.2 lambda =: M

on `[0, 7]` (bootstrap `J1`; program `forcing_coefficient`). With the comparison
`k(tau) = 1 + (r0-1) cos tau + y0 sin tau` and `delta = r - k` (`delta'' + delta = f`, zero data),
Duhamel gives `|delta| <= M ∫_0^{2 pi}|sin| = 4M lambda = 156.8 lambda <= 157 lambda` and
`|delta_tau| <= 4M lambda` on `[0, 2 pi]` (program `delta_bound`). Write `r0 - 1 = e0 cos a`,
`y0 = e0 sin a`, so `k = 1 + e0 cos(tau - a)` and `k_tau = -e0 sin(tau - a)`.

**(i) Convexity.** `r_tautau = 1 + f - r = f - e0 cos(tau - a) - delta` (exact identity; program
`convexity_on_the_arc`/`radial_acceleration_is_X_plus_rB`). Wherever `cos(tau - a) <= -1/2`,

    r_tautau >= e0/2 - M lambda - 4M lambda = e0/2 - 5M lambda = e0/2 - 196 lambda > 0

exactly when `e0 > 2·5M lambda = 10 M lambda = 392 lambda` (program `convexity_threshold`,
`convexity_positive`). So on such an arc `r` is **strictly convex** and `r_tau` strictly
increasing. The two ends of the arc `J = [tau_m - pi/3, tau_m + pi/3]`, `tau_m = a + pi` (the
minimiser of `k`), have `k_tau = +-(sqrt(3)/2) e0`, so by `|delta_tau| <= 4M lambda`,

    r_tau(tau_m - pi/3) = -(sqrt(3)/2) e0 + delta_tau < 0,
    r_tau(tau_m + pi/3) = +(sqrt(3)/2) e0 + delta_tau > 0

when `(sqrt(3)/2) e0 > 4M lambda`, i.e. `e0 > 8M lambda/sqrt(3) = 181.1 lambda`, implied by
`e0 > 392 lambda` since `sqrt(3) > 173/100` (program `endpoint_sign_threshold`).

**(ii) The crossing.** If `J ⊂ [0, 2 pi]` (`tau_m in [pi/3, 5 pi/3]`), convexity plus the two
endpoint signs give **exactly one** zero `tau*` of `r_tau` in `J`, a `-`-to-`+` crossing, a strict
local minimum of `r` (named calculus `sorry_analysis_base_ivt_convexity`: IVT and a one-step
convexity/Taylor sign split).

**(iii) It is a genuine periapsis.** At `tau*`, `y(tau*) = r_tau(tau*) = 0`, and
`r_tautau(tau*) = X(tau*) + r(tau*) B(tau*) > 0` gives `X(tau*) >= -lambda r^3 >= -(2.04)^3 lambda
= -8.489664 lambda`. Since `y = 0` gives `X^2 = e^2`, i.e. `X = +- e`; if `X = -e` then
`e <= 8.489664 lambda`, but `e >= e0 - 29 lambda > 392 lambda - 29 lambda = 363 lambda >
8.489664 lambda`. Hence `X(tau*) = +e(tau*)`: a **genuine periapsis** (program `min_is_plus_e`).

**(iv) Coverage.** `J ⊂ [0, 2 pi]` iff `pi/3 <= tau_m <= 5 pi/3`, i.e.
`a in [0, 2 pi/3] u [4 pi/3, 2 pi)`. The boundary cases `a = pi` (the start is itself a genuine
periapsis, `X(0) = e(0)`) and `a in (pi, 4 pi/3)` (a half-arc `J' = [0, tau_m + pi/3]`) extend the
covered set to `a in [0, 2 pi/3] u [pi, 2 pi)`. The single uncovered window is
`a in (2 pi/3, pi)` (program `window_is_the_only_gap`).

**(v) Time and constant.** `tau* in J ⊂ [0, 2 pi]`, and `t` is strictly increasing, so
`t(tau*) <= t(2 pi) < 6.53` by `(T)` (section 4). The periapsis constant is
`r(tau*) = (1 - e)/rho <= (1 - e0 + 29 lambda)/(1 - 15 lambda) <= 1 - e0 + 45 lambda` (program
`periapsis_constant_is_45_lambda`; the element tube gives `|e - e0| <= 29 lambda`,
`|rho - 1| <= 15 lambda`). This folds into `157 lambda` (section 5).

> **Lemma C2b-CV.** For `|s0| >= 1/2` with `e0 > 392 lambda`, on every phase `a` outside the window
> `(2 pi/3, pi)` there is a **genuine periapsis** of the inner pair at `t_m = t(tau*) < 6.53` with
> `r(t_m) <= 1 - e0 + 45 lambda`.

Program `the_angular_clock_closes_outside_the_window` (the scalar cover, thresholds and window,
resting on the named calculus crossing). Source of the argument:
[h4-k7-clock-binet-timing](h4-k7-clock-binet-timing.md); it is restated and its arithmetic
re-derived here.

## 4. The timing needs the integrated-twice identity (the honest correction)

The angular clock's period over one turn is the tau clock's: `∫_0^{2 pi}(r^2/h) d phi =
∫_0^{2 pi} r d tau` (program `angular_action_equals_tau_time`, the integrand identity
`(r^2/h)(h/r) = r`). And `t(2 pi) = 2 pi + ∫_0^{2 pi} delta d tau`. Two bounds on the second term:

* **Pointwise.** `|∫_0^{2 pi} delta d tau| <= 2 pi · 4M lambda` gives
  `t(2 pi) <= 2 pi (1 + 156.8 lambda)`, and even the lower edge `2·3.1415·1.1568 = 7.268 > 6.53`
  (using `pi > 3.1415`, the direction a refutation needs) (program
  `the_pointwise_timing_bound_is_too_weak`). So `|delta| <= 157 lambda` **alone does not reach
  the target**.
* **Integrated-twice (Fubini).** `∫_0^{2 pi} delta d tau = ∫_0^{2 pi} f(z)(1 - cos(2 pi - z)) dz`,
  and the kernel integrates to `2 pi`, so `|∫ delta| <= M lambda · 2 pi`, giving
  `t(2 pi) <= 2 pi (1 + 39.2 lambda) < 6.53` (program `time_of_one_turn`).

So the sharp `6.53` is the value of the **integrated-twice identity** — the tau clock's Fubini
input, which is Duhamel applied twice (program `the_timing_needs_the_integrated_twice_identity`,
resting on the named calculus `sorry_analysis_base_turn_integral_calculus`). Consequently the
angular clock is **not** a Duhamel-free route: the convexity comparison of section 3 supplies the
**existence** of the periapsis, and the **timing** is the tau clock's, sharing its integrated-twice
identity. Strategy 2's premise ("no Duhamel and no time integrals") is met for the lifted clock
`C1` only; on the `|s0| >= 1/2` branch the timing is the tau clock's.

**Correction to carry.** The sibling
[h4-k7-clock-osculating-floor-assembly](h4-k7-clock-osculating-floor-assembly.md) describes its
`C2` as using "no Duhamel step and no double time-integration … this is the point of the osculating
route". That is true of the periapsis's **existence** (which the osculating/convexity comparison
supplies, section 3), but the sharp **timing** bound `t(2 pi) < 6.53` **is** the integrated-twice
identity (the double time-integration of the comparison error), as the same leaf's displayed
arithmetic `t = ∫ r dtau <= 2 pi (1 + 39.2 lambda)` in fact uses. So the "no Duhamel" description
overstates the angular route for the timing; the honest reading is the one in this section.

## 5. The fold

`44 < 157` and `45 < 157` (program `the_two_clock_defects_fold_to_157`): either branch's own defect
feeds the same `theta`. The cover is then met by `C1` (lifted, `|s0| <= 1/2`) together with `C2a`
(the tau clock, every spin): for `|s0| >= 1/2` the tau clock supplies the hit with `t_m <= 6.53`
and `r_ax(t_m) <= 1 - e0 + 157 lambda` (program `the_cover_is_met`, resting on
`sorry_lifted_clock_hit` and `sorry_single_clock_hit`). So the cover is exhaustive and the
conclusion uses **no uncovered case**; the angular clock's own reading `C2b` is closed outside the
window (section 3) and open in it (section 8), recorded by
`the_two_clock_route_status`.

## 6. Conversion: `theta`, and its cubic bound

The hit `r_ax(t_m) <= 1 - e0 + 157 lambda` and the floor at `t_m` (`rm = a r_ax(t_m) >= 1`, all
gaps `>= 1`) give, program `periapsis_from_the_hit`,

    a (1 - e0) >= 1 - 157 a lambda = 1 - theta,     theta := 157 a lambda.                 (PERI)

With `R = 2 a D` and `lambda = 2 gamma/D^3` (`lambda D^3 = 2 gamma`),
`theta = 157 a lambda = 157 a * 16 gamma a^3/R^3 = 2512 gamma a^4/R^3` (program
`theta_is_157_a_lam`, exact `157*16 = 2512`). Then `theta >= 0` (program `theta_is_not_negative`),
and with `a <= 2` (`a^4 <= 16`) and `2 p R >= c1` (`c1^3 <= 8 p^3 R^3`),

    theta c1^3 <= 2512 gamma * 16/R^3 * 8 p^3 R^3 = 321536 gamma p^3,   C0 := 321536 gamma/c1^3,

(program `the_periapsis_defect_is_cubic_in_p`, exact `8*2512*16 = 321536`), so `theta <= C0 p^3`.

## 7. Floor: `(b')` on every safe prefix

From (PERI), `a >= 1 - theta` (program `the_axis_is_at_least_one_minus_theta`, only `e0 >= 0`
used). With `2 a w = 1` and `a >= 1/2` (the floor `r >= 1`, `eps < 0`),

    1/2 + theta - w = w (a - 1 + theta) + theta w (2a - 1) >= 0

terms non-negative for every `theta >= 0` — no case split, no smallness (program
`the_energy_floor_from_the_axis_all_theta`, `eps_is_at_least_minus_half_minus_c0_p_cubed`). So
`eps(t_m) >= -1/2 - C0 p^3`. Feeding this anchor value into the **three-case tiling** of
[r3-k7-clock-inner-floor-assembly](r3-k7-clock-inner-floor-assembly.md) (cover of `[0,T]`; anchor
`t` / `T - 19.9` / `0`; drift of `19.9` units), with `C' = C0 + eta + C + (199/10) K3`:

    eps(t) >= -1/2 - C' p^2      for every t in [0,T]                    (b')

(program `the_floor_at_an_anchor`, `case_one_t_is_its_own_anchor`,
`case_two_anchor_t_minus_19_9`, `case_three_short_prefix_anchor_zero`,
`the_three_cases_cover_every_time`, `the_inner_floor_b_prime`). The case-1 anchor `t` and the
case-2 anchor `T - 19.9` need their forward windows inside `[0,T]`: with `W = 7 a^{3/2}` and
`a <= 2`, `W < 19.9`, so `t + 19.9 <= T` gives `t + W <= T`, and `T >= 19.9`, `t0 = T - 19.9`
give `t0 >= 0`, `t0 + W < T` (program `the_window_is_below_19_9`,
`the_anchor_window_in_case_one_ends_before_T`, `the_anchor_window_in_case_two_ends_before_T`), so
`(A1)` applies at those anchors as a checked scalar fact, not a reading. (Case 3 needs no window:
it uses the direct data at time `0`, not an osculating hit.) The tiling's input A1 is `(3*)`,
now supplied for every spin (section 5); A2 is the energy-drift leaf; both enter as `given`, as in
the sibling assembly. Program `the_two_clock_cover_assembly` packages the hit and the floor.

## 8. The precise obstruction: the window, and why the fixed-`h0` bound is the wrong reference

**(a) The window is exactly the convexity gap.** For `a in (2 pi/3, pi)` the comparison minimum is
`tau_m = a + pi in (5 pi/3, 2 pi)`, so the convex arc `J` extends above `2 pi`. On the part
`[tau_m - pi/3, 2 pi]` convexity holds and `r_tau(tau_m - pi/3) < 0`, but the right endpoint

    r_tau(2 pi) = e0 sin a + delta_tau(2 pi)

is **not signed** by the bounds once `e0 sin a <= 4M lambda` (and `e0 sin a -> 0` as
`a -> pi`). Extending the arc to `tau_m + pi/3` would need the solution past `2 pi`, where the time
is already `> t(2 pi) ~ 6.53`. For `e0 <= 392 lambda` the convexity threshold itself fails
(`e0/2 - 5M lambda <= 0`). So the bound-only method cannot decide the window, and it cannot decide
near-circular states — a **reduction**, not a closure (program
`the_window_is_the_precise_obstruction`, resting on `sorry_angular_clock_hit`). The sibling
[h4-k7-clock-binet-timing](h4-k7-clock-binet-timing.md) `(W)` exhibits an admissible forcing
(`|f| <= M lambda`, `e0 = 5M lambda`, phase `a = 3.043`) whose tau-clock radius has a single
maximum and **no** periapsis in `[0, 2 pi]`; that is a float run, **evidence**, and refutes the
**bound-only** proof, not the lemma for real orbits.

**(b) The fixed-`h0` Sturm comparison is the wrong reference.** The previous pass cited a Sturm
comparison of the forced Binet system with the **fixed-`h0`** Kepler orbit `u_K = 1/h0^2 + A cos +
B sin`: the forcing integral `W1 = ∫|G| d phi` against `R0 = sqrt(A^2+B^2) = e0/h0^2`. On the
branch `e0^2 <= 3/4`, `R0^2 <= 12`, while the available bound on `W1` is of order `3.55`
(`3.555^2 = 12.64 > 12`), so that comparison does not establish the periapsis — correctly recorded
by the previous pass (program `the_fixed_h0_sturm_comparison_is_too_weak`). But the fixed-`h0`
reference is the wrong one: the dominant term `1/h^2 - 1/h0^2` is **resonant** (at the oscillator's
own frequency `1`), reaching order `1` over a turn, so the fixed-`h0` error does not track the
orbit. Comparing instead with the **osculating**, oscillating clock (section 3) closes existence
outside the window. So the previous pass's "existence open" is superseded: what is open is the
window and `e0 <= 392 lambda`, a strictly smaller set.

## 9. The apoapsis counterexample is respected

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) refutes
`e <= C p^2` at every time of a short safe prefix (`a = 1`, `e(0) = 1/2`, prefix `[0,4]`). This
lemma makes **no** all-time eccentricity bound. `(3*)` is a statement about `r` at the single time
`t_m` within one turn of the clock, and the energy floor uses only `e0 >= 0`, never a pointwise
eccentricity bound. The counterexample is consistent and is exactly why the hit is windowed.

## 10. What is shown, what is open

**Shown by program (exact rationals):** the cover and `|s0| <= 1`; the angular clock's coverage
outside the window (convexity threshold `392 lambda`, endpoint threshold, `min = +e`, the window
boundary `(2 pi/3, pi)`); the fold `44 < 157`, `45 < 157`; `theta = 157 a lambda = 2512 gamma
a^4/R^3`; `theta >= 0`; `theta c1^3 <= 321536 gamma p^3`; `a(1-e0) >= 1 - theta`; `eps >= -1/2 -
theta` for every `theta >= 0`; the three-case cover and the three case arithmetics to `(b')`; the
case-1 and case-2 window fits `W = 7 a^{3/2} < 19.9`, `t + W <= T`, `t0 + W < T`; and
the obstruction arithmetic (the pointwise timing `7.268 > 6.53`, `12 < 3.555^2`, the window
boundaries).

**Shown by hand:** the readings that `(3*)` at an anchor and the drift give `(b')` on `[0,T]`
(A3); the section-3 convexity argument (binet-timing's, restated); the section-4 timing analysis;
and the mechanism of sections 5, 6, 7 (quoted from the proved siblings).

**Open, named:**

* **`sorry_lifted_clock_hit` (read join, C1).** Home:
  [h4-k7-clock-lifted-periapsis](h4-k7-clock-lifted-periapsis.md), proved-conditional.
* **`sorry_single_clock_hit` (read join, C2a).** Home:
  [h4-k7-clock-direct-anchor-conversion](h4-k7-clock-direct-anchor-conversion.md), proved,
  `--sorries` empty.
* **`sorry_angular_clock_hit` (open reduction, C2b).** The angular clock's periapsis in the phase
  window `a in (2 pi/3, pi)` and for `e0 <= 392 lambda` (near-circular). Home:
  [h4-k7-clock-binet-timing](h4-k7-clock-binet-timing.md) `(W)`. Outside the window it is closed
  (section 3); the conclusion does not use this reading.
* **`sorry_analysis_base_ivt_convexity`, `sorry_analysis_base_turn_integral_calculus`** (the named
  calculus: IVT/convexity, the turn integrals, the integrated-twice identity). The ambient base
  every `k7` leaf names.
* **Residual (honest).** Strict closure needs a second agent to read the whole argument; not
  performed here.

| route | clock | hit | time | status |
|---|---|---|---|---|
| one clock | tau / Sundman (Duhamel) | `r_ax <= 1-e0+157 lam` | `<= 6.53` | **proved** (sibling `(3*)`), every spin |
| two-clock, lifted | lifted angle (`\|s0\| <= 1/2`) | `r_ax <= 1-e0+44 lam` | `<= 6.53` | proved-conditional (leaf) |
| two-clock, angular | true anomaly / tau oscillator (`\|s0\| >= 1/2`) | `r_ax <= 1-e0+45 lam` | `<= 6.53` | **proved outside the window** for `e0 > 392 lam`; open in `(2 pi/3, pi)` and for `e0 <= 392 lam` |

## 11. Checks run

`uv run chemlean three_bodies/leaves/h4-k7-clock-two-clock-cover.chem.py` prints
`h4-k7-clock-two-clock-cover: scalar checks pass (cover, branch hits, angular-clock region, timing
obstruction, fold, theta, cubic, floor)` then `not finished (50 theorems; resting 11 on sorry, 28
on assumptions)`, exit 0. `uv run chemlean --sorries` on the same file lists exactly five steps:

    sorry_lifted_clock_hit            (C1, read join)
    sorry_single_clock_hit            (C2a, read join)
    sorry_angular_clock_hit           (the window (2 pi/3, pi) and e0 <= 392 lambda)
    sorry_analysis_base_ivt_convexity (IVT/convexity -> the crossing)
    sorry_analysis_base_turn_integral_calculus (turn integrals + integrated-twice identity)

No other `sorry`. `uv run ruff check` and `uv run ruff format --check` on the program: pass. The
`28` assumptions are the `given` hypotheses of the scalar implications, discharged in the prose.
Full-repo checks (`pytest`, repo-wide ruff, `--sorries` on `general_theorem.chem.py`) belong to the
final judge and were not run.
