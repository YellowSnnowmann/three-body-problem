# b4-x-integration-parabolic-geometry: the P1/P3 geometric layer around the P2 decision

Serves the P1/P3 geometric layer of node P of [LEAF_B.md](../../LEAF_B.md). Covers the
x-integration residuals **r42** (r1 parabolic asymptotics), **r61** (P1 zero-speed crossing),
**r68** (P3 limit binary), **r69** (P3 strict clearance) and **r70** (P3 degenerate equality rho_inf = d).
Companion program: `three_bodies/leaves/b4-x-integration-parabolic-geometry.chem.py`.

## Status

**proved-conditional.** The layer is assembled from vehicle lemmas that are themselves
conditional. Two of the three named hypotheses of `p3-strict-limit-clearance` are **discharged
here** from the proved leaf `r1-parabolic-asymptotics` (H_conv and H_R, section 4). The
strict floor when `rho_inf > d` is the arithmetic of that leaf (section 5). The equality case
`rho_inf = d` is **reduced**: the sign rule when the leading coefficient `G != 0` is proved
conditional on the remainder estimate H_avg; the degenerate `G = 0` case and the
rational-limit-binary exclusion are open (sections 6, 7). No node is closed and no rational
start is decided either way.

This leaf **supersedes** the hypotheses H_conv and H_R of `p3-strict-limit-clearance.md`, which
that file lists as sorries; it does not edit that file. It rests on `r1-parabolic-asymptotics.md`
(proved, three hand joins), on notes 15 and 16 (hand proofs under review, the shared base of
P1 and P2), and on `p1-certified-prefix.md` (soundness only).

## 0. What is claimed, and what is corrected

The task asks, in one lemma: discharge r1's joins J1 to J4 (zero-speed time law, limiting
binary, spatial extension, `R^(-3/2)` asymptotics with constants); prove p1 part (a) and
corrected part (b'), and show hypothesis A on every accepting P1 path; prove existence and
bounds of the limiting bound binary in all corrected P3 cases; prove H_conv, H_R, H_prefix and
the strict all-time floor `rho_inf > d`; then settle `rho_inf = d`, including `G = 0` and the
rational-limit-binary condition; return a finite P3 clearance witness or an exact exclusion.

Corrections already established by the vehicle leaves and used here unchanged:

1. **r1.** The outer tide is `O(R^-4)` and the inner tide `O(R^-3)`; `omega_inf` exists only
   when `e_inf > 0` (use the vector `A_inf`); the limit is never a collision (`s_inf != 0`,
   `e_inf < 1`). The time-law constant is `(9K/2)^(1/3)` in `R = (9K/2)^(1/3) t^(2/3)` with a
   correction that depends on the orbit through the start time `t1`.
2. **P3 limit binary.** `R' = O(R^(-1/2))`, not the `R^-3` claimed for averaged elements;
   the `R^-3` claim is unsupported (r1 section 7, p3-limit-binary-exists section 6).
3. **P3 strict clearance.** Needs `S0 >= d + 2 a_hi`, not `S0 >= d`; and `rho_inf` is known
   only through a rational lower bound `delta <= rho_inf - d`.
4. **P3 equality.** The sign of the tail is eventually constant **only** when the leading
   coefficient `G != 0`; `G = 0` is open here. `rho_inf = d` is not certifiable from any finite
   enclosure.

## 1. Setting

Three bodies, masses `m_i > 0`, `G = 1`, centre of mass at rest, total energy `E < 0`, no hit
(NOHIT, all distances `>= d > 0`). For `t >= t0` the pair `{1,2}` is the nearest pair; `m = m1+m2`,
`K = m + m3`, `M_in = m1 m2/m`, `M_out = m m3/K`, `n = m1 m2/m^2`. Pair data `q = x2 - x1`,
`u = q'`, `r = |q|`, `s = q x u`; outer data `Y = x3 - (m1 x1 + m2 x2)/m`, `R = |Y|`, `N = Y/R`,
`h = Y x Y'`. Inner energy `eps = |u|^2/2 - m/r`, semimajor axis `a = m/(2|eps|)`, Runge-Lenz
`A = u x s/m - q/r`, `e = |A|`, periapse `rho = a(1-e)`. Total angular momentum `L = M_in s + M_out h`.

The **departure** (the P2 conclusion, taken here as the hypothesis of P3) is: `R(t) -> infinity`
and `R'(t) -> 0` (zero limit speed). Write `eps_inf`, `s_inf`, `A_inf`, `N_inf`, `h_inf` for the limits,
`a_inf = m/(2|eps_inf|)`, `e_inf = |A_inf|`, `rho_inf = a_inf(1 - e_inf)`.

## 2. Part A: the r1 layer, and its four joins

The engine is `r1-parabolic-asymptotics` (status **proved**, no `sorry`; program `r1-parabolic-asymptotics.chem.py`,
14 theorems). It is not re-run here; its scalar identities are re-derived in the companion program
(part A) so the assembly does not rest on the other file's run. Its four hand joins, which no
program checks, are:

- **J1 (tidal Taylor bounds).** `|U| <= 2 m3 r/(R-r)^3` from `||DF|| = 2/|x|^3`; `|Z| <= 3K nu r^2/(R-r)^4`
  and `|Phi| <= 8 m m3 a^2/R^3` from `||D^2 F|| <= 6/|x|^4`. The constant 6 is the operator norm of the
  third derivative of `1/|x|` on the diagonal.
- **J2 (integrations and limits).** `integral_t^inf R^(-3) dt <= (2/(3 sqrt K)) R^(-3/2)`, and the
  limits `eps_inf, s_inf, A_inf, N_inf, h_inf` exist.
- **J3 (concavity).** `r'' <= s^2/d^3 - kappa/a^2 + |U|` with `d <= r <= a` and `|U| -> 0` forces
  `s_inf^2 >= kappa d^3/a^2 > 0`, so `e_inf < 1`.
- **J4 (spatial extension).** Every vector identity holds in `R^3`; the program checks planar
  components only.

The program re-checks J1's algebra-free scalar consequences (Lagrange identity; `A.q = s^2 - kappa r`;
`|A|^2 = kappa^2 + 2 eps s^2`; the Kepler cancellation of `A'`; the dipole cancellation and `fK = m m3`;
the Jacobi splits; `A0^2 = 9K/2`; `c/R <= K/2`; the quarter-loss; the radial error below half the
Kepler term; the eccentricity identity; the circular condition `s^2 = kappa a`). The three analytic
joins J1, J2, J3 are the named sorries `the_tidal_taylor_bounds`,
`the_integrations_and_limits_give_the_element_rates`, `the_limiting_spin_is_not_zero_by_concavity`.

r1 gives, under its hypotheses only (H1 to H5 of `p3-limit-binary-exists`), all of the following,
which the P3 layer needs:

- **(a)** `R' > 0` on the final ascent and `3K/(2R) <= R'^2 <= 5K/(2R)`; hence the time law
  `R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(t^(-2/3)))`.
- **(b), (c), (d)** `R R'^2 = 2K + O(1/R)`; `|eps| <= c/R^2`; and for `X` in `{eps, s, A}`,
  `|X - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2)`.
- **(e)** `|s_inf| >= kappa d^3/a^2 > 0` (J3) and `e_inf^2 = 1 - 2|E| s_inf^2/(m1 m2 m) < 1`.
- **(f)** `|N - N_inf| <= 2H K^(-1/2) R^(-1/2)`.

## 3. Part B: P1 part (a) and corrected part (b')

Vehicle: `p1-zero-speed-iff-gap-zero` (status proved-conditional, adversarial review passed). Its
conclusions are restated; its two sorries are notes 15/16 (join J1 there = our J1/J2 base).

**Part (a).** If a crossing of `R_p = S` at `S >= S0` has `g := v* - R' = 0`, then the shot after
it is the critical shot: `R -> infinity`, `R' -> 0`, `R' > 0` throughout, and every later outward
crossing of every `S' > S` again has `g = 0`. Uses only existence and uniqueness of `v*`.

**Part (b'), corrected.** Assume `R -> infinity`, NOPOS (no positive-speed escape) and **hypothesis A**
(the last outward crossing `t_c` of `R_p = S1` is admissible: `r_p <= a` and the inner state is in
the compact family). Then for each `S >= S1` the orbit has exactly one outward crossing after
`tau = sup{t : R(t) <= S1}`, and it has `g = 0` and `R' -> 0`. This is R's concavity plus
uniqueness of `v*`. The statement "(b) every crossing" is false in general (an early turn
followed by a later escape is not excluded) and is dropped.

**Hypothesis A on every accepting P1 path.** An accepting P1 path certifies, at the chosen
crossing, that P2 (the crossing is at the threshold `Delta = 0`) and P3 (the remaining binary
clears for all later time) hold. P3 is a statement about a **bound pair** that never hits; the
third body is the one that leaves. So on an accepting path the pair `p` is the bound pair. Then
`r_p <= a` because the inner energy is negative (r1 section 1, `U_pot <= P/r` gives `r < a`), and
the inner state is in the compact family by J2 of `p1-effective-section` (the family constants do
not depend on `S`). Hence A holds. This is a join by reading (section 9, join K-A), not a program.

## 4. Part C: the P3 limit binary, and H_conv and H_R discharged

Vehicle: `p3-limit-binary-exists` and `p3-strict-limit-clearance`. The strict-clearance leaf names
three hypotheses; two are discharged here.

**Existence and bounds of the limiting bound binary.** Under H1 to H5 (= r1's hypotheses) and the
explicit `S0` of `p1-effective-section`, r1 section 3 supplies (a) to (f). In particular the pair
stays bound (`eps <= -|E|/(2M_in) < 0`, so `a <= a_max`, `r <= 2 a_max <= R/8`), the elements
converge, and the limit is a Kepler ellipse with `rho_inf >= sigma^2/(8m) > 0` (r1 (e)). This is
`p3-limit-binary-exists` with the corrections of its section 1; nothing new is needed beyond r1.

**H_conv (discharged from r1).** `p3-strict-limit-clearance` asks for rationals `rho_inf, a_hi, K, T0`
with `a(t) <= a_hi` and `|rho(t) - rho_inf| <= K/t` for all `t >= T0`, the pair bound. r1 gives
`|eps - eps_inf| <= c_eps (2/(3 sqrt K)) R^(-3/2)` and the same for `A`, with `r1` section 4 giving
`R^{3/2} = A0 t (1 + o(1))`, `A0 = (3/2) sqrt(2K)`, and `R(t) >= ((3/4) A0 (t - t1))^(2/3)`. So for
`t >= 2 t1`, `R^(-3/2) <= 8/(3 A0 t)` and, since `rho = a(1-e)` is smooth on the compact set that
r1 (a), (e) give,

    |rho(t) - rho_inf| <= C_rho (|eps - eps_inf| + |A - A_inf|) <= K_rho / t,

with `K_rho` computable from `(m_i, E, d, t1)`. `a_hi = a_max` is r1 (a). The companion program
checks the conversion `c R^(-3/2) = (c/A0)/t` exactly (`the_r_to_the_minus_three_halves_error_is_a_constant_over_t`)
and the constant `c (2/(3 sqrt K)) R^(-3/2) = c (2 sqrt 2/(9K))/t`
(`the_h_conv_constant_is_two_root_two_over_nine_k_times_c`). **This is the new content of the leaf:
H_conv is no longer an independent sorry.**

**H_R (discharged from r1).** With the crossing at `R = S0 >= max(Sc, d + 2 a_hi)` (Sc the threshold
of r1 section 3), r1 (a) gives `R' > 0` on `[t_c, infinity)`; so `R(t) >= R(t_c) = S0` for all
`t >= t_c`. The program checks the monotonicity step
(`the_outer_radius_never_falls_below_the_crossing_value`). **H_R is no longer an independent sorry.**
The remaining sorry of `p3-strict-limit-clearance` is H_prefix and the vector triangle inequality.

**H_prefix (kept open).** The floor on the finite prefix `[0, T_tail]` is `p1-certified-prefix`,
whose completeness is only a sketch (Gronwall step not shown for the interval algorithm). It is
the named sorry `the_prefix_floor_H_prefix`. Its soundness is proved there.

## 5. Part D: the strict all-time floor when rho_inf > d

Vehicle: `p3-strict-limit-clearance` sections 2, 3 (its arithmetic is checked there and re-checked
in our program, part C). With `H_conv` and `H_R` now supplied by section 4 and `H_prefix` a named
sorry, the corrected claim is: given rational `d > 0` and `delta` with `0 < delta <= rho_inf - d`,
put `T_tail = max(T0, 2K_rho/delta)`. Then for all `t >= T_tail`:

1. `r(t) >= rho(t) >= rho_inf - K_rho/t >= d + delta/2 > d` (osculating periapse clears the
   midway level);
2. the other two distances `|x_k - x_i| >= R - r > S0 - 2 a_hi >= d` (strict, `e < 1`);

and with H_prefix every gap exceeds `d` on `[0, infinity)`. The floor is on `r(t)` at **every**
time, not only at periapses, because `r >= rho` at every time (the osculating orbit passes through
the true position). The chain of inequalities is exact and is checked by the program
(`the_kepler_distance_is_at_least_the_osculating_periapse`,
`the_rate_K_over_t_clears_the_midway_level`,
`the_far_body_clears_d_once_R_exceeds_d_plus_twice_a`). This is a P3 clearance witness for the
strict case, conditional on H_prefix and r1's joins.

## 6. Part E: the equality rho_inf = d

Vehicle: `p3-limit-periapse-equality` (reduced). Write `e_hat = A_inf/e_inf`, `s_hat = s_inf/|s_inf|`,
`y_hat = s_hat x e_hat`, `n_x = N_inf.e_hat`, `n_y = N_inf.y_hat`, and (exact, from
`p3-limit-binary-exists`) the leading periapse drift

    <rho'> = G R^-3,   G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2) n_x n_y.

The turning point (`rho_inf = d`) is the exact condition `eps_inf d^2 + m d - S/2 = 0` with
`S = |s_inf|^2` and `d < a_inf` (strict, since `e_inf > 0`).

- **`G != 0` (proved conditional on H_avg).** The tail is `rho(t_k) - rho_inf = -G (2/(3 sqrt(2K))) R_k^(-3/2) (1 + o(1))`,
  so the sign of `delta_k = rho(t_k) - d` is `-sign G` for large `k`. Thus `G < 0` **grazes without
  hitting** (the gap `-> d` from above), and `G > 0` **crosses the floor** at a finite time. The
  program checks the sign lemma (`a_nonzero_leading_coefficient_fixes_the_tail_sign`). Conditional on
  the remainder estimate H_avg (`the_remainder_estimate_H_avg`), which no program shows.
- **`G = 0` (open).** `G = 0` iff `e_inf = 0` (circular limit, not covered by this leaf), or
  `n_x = 0`, or `n_y = 0` (spin parallel to `N`, `N` along periapse, or `N` along `y_hat`). The
  program checks the factorisation (`the_leading_coefficient_vanishes_on_a_union_of_three_faces`).
  The sign then needs the `R^-2` term from the drift of `N` (`N - N_inf = -(2/sqrt(2K)) R^(-1/2) w`,
  `w = h_inf x N_inf`, coefficient `D = (w.e_hat) n_y + n_x (w.y_hat)`), and, if `D = 0` too, the
  octupole at `R^(-5/2)`. Both are **stated, not derived** (`the_next_two_orders_at_rho_inf_equals_d`).
  No oscillating-sign example was found or excluded. This is a genuine open reduction.
- **Not certifiable.** `rho_inf = d` is one real equation on a flow limit; no finite enclosure
  separates it from `rho_inf = d ± tiny`. So the equality case is not semi-decidable from the
  inside, and P2 (which decides the equality) cannot be replaced by the layer.

## 7. Part F: the rational-limit-binary condition

Vehicle: `p3-limit-binary-rational-condition` (reduced). Under r1's hypotheses and the equality,
the Jacobi split gives `eps_inf = E/M_in`, so `a_inf = m1 m2/(2|E|)` is fixed algebraic (degree at
most 8; the program checks the algebra: `equality_fixes_the_limit_semimajor_axis_from_the_energy`).
Then `rho_inf = a_inf(1 - e_inf) = d` fixes `e_inf = 1 - 2 d |E|/(m1 m2)`
(`equality_fixes_the_limit_eccentricity`), and "noncircular" is the strict inequality
`2 d |E| < m1 m2` between data (`noncircular_limit_is_decided_by_two_numbers_of_the_start`). The
limit spin is fixed by `s_inf^2 = m^2(1 - e_inf^2)/(2|eps_inf|)`
(`the_limit_spin_square_is_fixed_under_equality`). So **under equality every limit element except
the phase and the apse angle is a fixed algebraic number.**

The route to **exclude** equality via note 132 is **invalid**: it needs `X(R)` (a state depending
on the mean anomaly at time `t(R)`, and on the `O(R^(-1/2))` angle to `N`) to lie within `R^(-C)`
of an algebraic tuple, which does not follow from the algebraic limit elements. That is H_phase
(`the_phase_statement_of_the_rational_condition`), and no rational point of `Sigma` is decided
either way. So the layer returns **no finite witness and no exclusion** for the equality case.

## 8. Assembly: the premises of P1 & P2 & P3 => P

The layer plus the separate pieces supplies the following, for the pair `p` on an accepted P1 path:

1. **P1.** A certified finite prefix `[0, T_tail]` with floor `> d` and exactly one outward crossing
   per `S >= S0` (p1-certified-prefix soundness; completeness = H_prefix, open).
2. **P2.** The crossing is at the threshold (`Delta = 0`, the separate P2 lemma). The layer does
   **not** decide P2.
3. **P3.** The tail after the crossing: the limit binary exists with bounds (r1), and every gap is
   `> d` for all later time (section 5), or, at `rho_inf = d`, the sign rule of section 6.

The layer therefore supplies **every P3 premise** (existence, bounds, clearance and the equality
fate) and the P1 geometric facts, given r1's three joins, H_prefix, and (for the equality sign)
H_avg. It does not decide P2. Combined with a validated P1 and the separate P2 lemma, it supplies
every premise of `P1 & P2 & P3 => P`. That is a reduction of the P node, not a closure.

## 9. Joins made by reading (no program checks them)

- **K-A.** Hypothesis A holds on every accepting P1 path (section 3): the accepting path certifies
  P3 for a bound pair, and energy gives `r_p <= a`. Read from the P1 acceptance semantics.
- **K-B.** r1's J1, J2, J3 (section 2) and the spatial extension J4.
- **K-C.** The rho_inf = d drift coefficient `G` and the remainder estimate H_avg (section 6),
  read from `p3-limit-periapse-equality` sections 5, 6; the orbit average is checked only at four
  rational samples there and in our program is not re-averaged.
- **K-D.** H_conv and H_R discharge (section 4): the substitution `R^(-3/2) = (1/A0)/t` and the
  smoothness of `rho` on the compact set. The scalar identities are checked; the completeness of the
  constant list is read.
- **K-E.** The rational-limit-binary algebra of section 7, read from
  `p3-limit-binary-rational-condition` part A (A1 to A4).

## 10. Sources and read status

- **Read in this repo.** `LEAF_B.md` (node P rows P1, P2, P3; the P, O and termination table);
  `CONTINUE.md`; `three_bodies/leaves/README.md`; `CORE-c3-p2.md` (sections 1, 2 S1/S2, 4, 6);
  `B-NONH-AUDIT.md` (sections 1, 8, 11). Vehicle leaves restated, not re-run:
  `r1-parabolic-asymptotics.{md,chem.py}`; `p1-zero-speed-iff-gap-zero.md`; `p1-effective-section.md`;
  `p1-certified-prefix.md`; `p3-limit-binary-exists.md`; `p3-strict-limit-clearance.{md,chem.py}`;
  `p3-limit-periapse-equality.{md,chem.py}`; `p3-limit-binary-rational-condition.{md,chem.py}`;
  `c3-p2-s2-l3-parameter-monotonicity-of-vstar.md`.
- **Quoted, not read.** Note 15 and note 16 (hand proofs under review; the shared base of P1, P2,
  P3 — used only through the vehicle leaves). Chazy 1922, Alekseev, Marchal-Saari (parabolic final
  motion); GMPS; Fejoz-Zhao; Pila-Wilkie; Julliard-Tosel; McGehee; BFM — named by the vehicle
  leaves, not read here, and **nothing in this leaf rests on them**: each is a named sorry where
  load-bearing.
- **Float runs.** None used. Every number in the companion program is exact or a bound.

## 11. Checks run

- `uv run chemlean three_bodies/leaves/b4-x-integration-parabolic-geometry.chem.py`: passes.
  Reports `not finished (34 theorems; resting 7 on sorry, 26 on assumptions)`. The 26 on
  assumptions are the `given` / `lasts` steps (the same status as the r1 and p3 vehicle programs).
- `uv run chemlean --sorries` on the same file lists exactly the seven named sorries:
  `the_tidal_taylor_bounds`, `the_integrations_and_limits_give_the_element_rates`,
  `the_limiting_spin_is_not_zero_by_concavity`, `the_remainder_estimate_H_avg`,
  `the_next_two_orders_at_rho_inf_equals_d`, `the_phase_statement_of_the_rational_condition`,
  `the_prefix_floor_H_prefix`.
- `--sorries` on `general_theorem.chem.py` was **not** run here; no chemlean was edited and no old
  leaf was changed. Full checks (ruff, pytest) are for the final judge.

## 12. Summary

- **Proved (conditional on r1's three hand joins).** The r1 scalar identities; the time-to-rate
  conversion; H_conv and H_R (discharged from r1); the strict all-time floor when `rho_inf > d`
  (given H_prefix); the sign rule at `rho_inf = d` when `G != 0` (given H_avg); and the
  rational-limit-binary algebra (A1 to A4).
- **Open reductions.** H_prefix (the finite prefix floor); the `G = 0` sign at `rho_inf = d`; the
  exclusion of the equality from a rational start (H_phase). The layer decides no rational start.
- **Role.** The layer supplies every P3 premise and the P1 geometric facts; P2 remains the separate
  exact-equality question. `strict_closed = false`: no node is closed, and the equality case is a
  genuine open reduction.
