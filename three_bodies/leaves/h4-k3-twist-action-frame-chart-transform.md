# h4-k3-twist-action-frame-chart-transform — the shift, frame and chart terms as one action

Lemma `h4-k3-twist-action-frame-chart-transform` (serves the core k3-twist, kind computation;
tractability 3/5). It is the leaf assigned for the **Hamilton-Jacobi return-action route**.

Checks: [h4-k3-twist-action-frame-chart-transform.chem.py](h4-k3-twist-action-frame-chart-transform.chem.py).

**Status: proved-conditional.** The frame angle, the canonical-to-spin-frame longitude term, the
exact energy-coordinate shift `D_B - D = p^4 Theta`, the physical-chart `(1+x)^(3/2)` formula and its
attained coefficient, the band floor and centred-band disjointness, and the centred correction
`I_c = -(3 pi/2) K/((1+u) u^3)` are all produced here as the boundary and Legendre-transform terms of
ONE scalar object: a two-point (action) generating function on the energy shell whose inner fast degree
contributes the exact Kepler action `2 pi I`. All scalar algebra is shown in chemlean. What is **not**
shown is the analytic content, which is read from the project's hand notes or is standard: the
Hamilton-Jacobi first-variation/Legendre join (ACT), note 183's flow (N183-FLOW), note 185 (1)-(5)
including the pivot "no negative power of xi" claim (N185-1-3, N185-4-5), the note 185 section 2 change
bounds (CHG) and note 95's Psi expansion (N95-PSI), the closed form of `I_1` (SYM), and the C^8
uniformity (CHART-C8). These are the seven named `sorry`s. **This is not closure**: a second agent has
not checked the argument, and the reads have not been re-derived against their sources.

The result of the route is that the three split-dependent pieces flagged in round 2 — the frame angle,
the chart change, and the endpoints — are the same scalar's boundary terms, so the split-dependent
bookkeeping of [r3-k3-twist-frame-term](r3-k3-twist-frame-term.md) section 1(D) is not needed. The route
agrees with the independently derived values of
[r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) section 1,
[r3-k3-twist-band-recentering](r3-k3-twist-band-recentering.md) and
[r3-k3-twist-shift-order-p4](r3-k3-twist-shift-order-p4.md) sections 3 and 5.

## Sources, and joins made by reading

Read in this pass:

* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** The definitions `alpha, beta, nu = alpha beta,
  gamma, K = 1+gamma, lambda = gamma/nu, rho = lambda/K`, and `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`.
  The quadrupole coefficient `nu = alpha beta` is re-derived here; the octupole remainder is not.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 to 3. **Read.** The frame `k, m, f, g`, `N = x f + y g`,
  `c = k.m = sigma p + p^2 v + O(p^3)`, `l^2 = 1 - c^2`, the section `theta = 0`, the flow
  `d(X,Y1)/dtheta = nu p^4 (F,G) + O(p^5)` with `F, G, O_0, T_1, T_2`, `Omega = -2 a0 p^3 c W x^2 + O(p^6)`,
  `2 a0 sigma = 3 nu/4`, and the zero circle means of `F, G`. **Not rederived** (join N183-FLOW).
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 7. **Read.** Equations (1) to (6): the normal form
  `E = -1/(2 I^2) + rho B + U + F`, `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`, the chart
  `N = Y/R`, `zeta = V/p`, `xi = 1/(p^2 R)`, the change bounds `O(p^7 xi^4)`, `O(p^7 xi^4)`, `O(p^7 xi^5)`,
  `D(t) = -rho B_physical/p^2 + O(p^4 xi^3)`, the energy relation (3), the root (4), the centred twist (5)
  and the exponential comparison (6). **Not rederived** (joins N185-1-3, N185-4-5, CHG).
* The r3-k3 leaves [chart-split](r3-k3-twist-chart-split.md), [band-recentering](r3-k3-twist-band-recentering.md),
  [frame-term](r3-k3-twist-frame-term.md), [shift-order-p4](r3-k3-twist-shift-order-p4.md),
  [C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md), and
  [r2-g2-scaled-secular-d-powers](r2-g2-scaled-secular-d-powers.md). **Read.** Used as independent
  cross-checks; nothing rests on them beyond the agreement recorded below.
* [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7 and [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md)
  (the k3 audit). **Read.**

Standard or quoted, not looked up in a source:

* Hamilton-Jacobi theory: the two-point characteristic function `S(q0,q1;E)` has `dS/dE` the elapsed time
  and `dS/dqi` the momenta; the Legendre transform in `E` converts the `E`-derivative into the angle
  increment. **Standard, hand join ACT.**
* The Legendre expansion `1/|Y + s q| = 1/R - s (N.q)/R^2 + s^2 r^2 P2/R^3 + ...`, converging since `r/R = O(p^2)`.
* The Kepler circle action `int_0^{2 pi} I dlambda = 2 pi I` and the circle mean `mean(W_f^-2) = (1-e_f^2)^(-3/2)`.
* The circular second moment `mean(q_i q_j) = (a^2/2)(delta_ij - k_i k_j)` (textbook, quoted from memory;
  used only to fix the shape and sign of `Theta`, cross-checked in chemlean by the `nu = alpha beta` coefficient).
* The Fourier closed form of `I_1` (join SYM). A float run is **not** used as proof anywhere.

Joins that no program checks (each is a named `sorry` in the program): **ACT**, **N183-FLOW**,
**N185-1-3**, **N185-4-5**, **CHG-and-N95-PSI**, **SYM**, **CHART-square-root-and-C8**. The program
`--sorries` lists exactly these.

## 0. Notation

Units of notes 95, 183, 185. `F` is omitted unless said. `0 < p < p0`, `|E + 1/2| <= eta p^2`, band
`d <= t <= 6d`, `j = t/d`. `I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`, `D(t) = [-1/(2 I^2) - E]/p^2`.
`q0 = p^2 H^2/K`, `R = Q/W` with `Q = q0/p^2`, `W = 1 + e cos psi`, `psi = theta - phi`, `u^2 = 1 - e^2`.
Sections at `theta = 0` (alignment, `phi` near 0) and `theta = pi` (opposition, `phi` near `pi`); both
sit near periapsis, so `x = cos theta = +-1`, `x^2 = 1`. `alpha, beta` are the inner mass fractions,
`nu = alpha beta`, `gamma = rho K nu`, `a0 = 3 gamma/(4 sqrt K)`, `sigma = nu sqrt K/(2 gamma)`.
`IOm` = frame angle over a circuit, `Ia` = inertial apsidal angle, `Delta phi = Ia - IOm`. The physical
chart variable is `t_B = D_B = -rho B_phys/p^2`.

## 1. The statement

**Theorem (given ACT, N183-FLOW, N185-1-3, N185-4-5, CHG-and-N95-PSI, SYM, CHART-C8).** In the band,
with constants free of `p` and `d`:

1. **Frame angle.** `IOm = -(3 pi nu/4) p^4 + O(p^5)`, fixed sign. (`alpha_frame = a0 = 3 gamma/(4 sqrt K)`;
   `2 pi a0 sigma = 3 pi nu/4`.)
2. **Canonical-to-spin-frame longitude term.** Over one circuit `Delta psi - 2 pi = IOm - Ia = -Delta phi`,
   and the lock leaves `Delta phi = 2 pi a0 p^5 v + O(p^6) = O(p^5)`. The spin frame removes the frame
   rotation from the inner longitude rate; it does not move the section.
3. **Energy-coordinate comparison.** `D_B - D = p^4 Theta` with `Theta = U/p^6 + O(p^3)` and, at the
   section, `Theta = gamma a^2 (2 - 3 c^2) W^3/(4 q0^3) = (gamma/2) W0^3 (1 + O(p^2)) >= theta_m > 0`.
   Here `c = k.N`, `W0 = W` at the section. So `D_B > D`: the physical chart sees the smaller twist.
4. **Physical chart.** `x = p^4 Theta/D ~ p^4/d`, exactly `p^3 omega = P(D_B)(1+x)^(3/2)(1+r)`,
   `P(D) = K I^-3 (rho/(2D))^(3/2)`, and the attained relative coefficient is
   `(3/2) nu p^4 W0^3/(1 - e0^2)`.
5. **Band floor.** If `4 M p^4 <= d` (with `|Theta| <= M`) the bands `{d <= t <= 6d}` and its physical
   image nest. If `d < p^4 theta_m/12`, the physical band maps to centred `t < 0`, disjoint from the H6
   range `t > 0`.
6. **Centred correction.** In the `e0`-centred chart the item-4 term is absent and the exact first-order
   remainder is `I_c = -(3 pi/2) K/((1+u) u^3)`, a pole of order 3 only, leading coefficient
   `-(3 pi/2)(1 + cos phi)^2`. This is `O(p^4)` relative, with no `1/d`.
7. **Both section signs.** Items 1 to 6 hold at `theta = 0` (with `W0 = 1 + e cos phi`) and at
   `theta = pi` (with `W0 = 1 - e cos phi`), by the half-turn oddness of the flow.

## 2. The action route (why one scalar suffices)

On the energy shell of the averaged Hamiltonian `Hbar = -1/(2 I^2) + rho B - U` (`F` omitted; note 185 (1)),
the inner mean longitude `lambda` is cyclic, so `I = I(E; z)` is fixed by the energy and the slow point `z`.
The two-point characteristic function is

    W_two(E; z0, z1) = 2 pi I(E; z) + S(E; z0, z1),

the inner fast degree contributing the **exact Kepler action** `2 pi I` (`chem`:
`the_kepler_action_first_variation_is_the_inner_period`). Its `E`-derivative is the return time,

    T = dW_two/dE = 2 pi I^3 + dS/dE,

with `dI/dE = I^3` (`I' = I^3` from differentiating `-1/(2 I^2) = E - (rho B - U)`); `2 pi I^3` is
Kepler's third law. The Legendre transform of `W_two` in `E` produces the longitude increment; the frame
angle and the chart change are its **boundary terms** at the two ends of the circuit. This is join ACT
(standard Hamilton-Jacobi, hand). Because the singular Kepler action is factored exactly, no long-period
orbit integral is differentiated directly: the `C^8` work becomes bounds on the scalar `W_two`, exactly the
"genuinely different way to handle endpoints, frame angles and chart changes" the task asks for.

The scalar check `the_two_point_action_splits_into_kepler_action_plus_a_smooth_scalar` records the split:
given `W_two = 2 pi I + S`, `dW_two/dE = T`, `dI/dE = I^3`, one has `dS/dE = T - 2 pi I^3`.

## 3. Frame angle and the lock (items 1, 2)

Over a circuit `theta` gains exactly `2 pi`, so the circuit's `chi`-length is `2 pi + IOm`, and with
`psi = theta - phi` the increment is `Delta psi - 2 pi = IOm - Ia = -Delta phi`. This is pure bookkeeping,
checked in `the_frame_and_the_apsides_cancel_leaving_minus_delta_phi`:
`dpsi - 2 pi = -dphi` and `dphi = 2 pi a0 p^5 v`. The leading terms: `Omega = -2 a0 p^3 c W x^2 + O(p^6)`
(N183-FLOW), the circle mean of `W x^2` is exactly `1/2`, and `c = sigma p + p^2 v + O(p^3)`, so
`IOm = -2 pi a0 sigma p^4 - 2 pi a0 p^5 v + O(p^6)`. With `2 a0 sigma = 3 nu/4`,
`2 pi a0 sigma = 3 pi nu/4` (`the_leading_frame_angle_is_minus_three_pi_nu_over_four_p_fourth`), and
`the_frame_angle_alone_is_genuinely_of_size_p_fourth` shows the leading term is fixed in sign, size `p^4`.
The apsidal angle is `Ia = -2 pi a0 sigma p^4 + O(p^6)` (h22 section 7). The common `-(3 pi nu/4) p^4`
cancels in `Delta phi` (the lock of note 183 and h22), leaving `O(p^5)`. In the action route this is the
statement that `IOm` and `Ia` are the two boundary terms of `W_two`, and their sum — not either alone — is
the section's contribution, matching frame-term section 1(D).

## 4. The energy-coordinate comparison (item 3)

Expand `Psi` (N95-PSI). With `alpha + beta = 1`, the monopole and dipole terms cancel and the quadrupole
coefficient is `alpha beta^2 + beta alpha^2 = alpha beta = nu`
(`the_dipole_cancels_and_the_quadrupole_coefficient_is_nu`), so `Psi = gamma r^2 P2(q.N/r)/R^3 + O(r^3/R^4)`.
The circular inner mean of the quadrupole is `a^2 (1 - 3 (k.N)^2)/4`
(`the_circular_mean_of_the_quadrupole_is_a_squared_times_one_minus_three_c_squared_over_four`), hence
`U = -<Psi> = gamma a^2 (3 (k.N)^2 - 1)/(4 R^3)`. At the section `k.N = l x`, `x^2 = 1`, `l^2 = 1 - c^2`,
so `3 (k.N)^2 - 1 = 2 - 3 c^2` (`at_the_section_the_spin_factor_is_two_minus_three_c_squared`).

From note 185 (1) and the definition of `D`, `p^2 (D_B - D) = U + F + rho (B - B_phys)` exactly; writing
`D_B - D = p^4 Theta` gives `p^6 Theta = U + rho (B - B_phys) + F`
(`the_chart_shift_is_exactly_the_mean_quadrupole_plus_the_outer_change`). With `R = Q/W`, `Q = q0/p^2`,
`R^-3 = p^6 W^3/q0^3`, so

    Theta = gamma a^2 (2 - 3 c^2) W^3/(4 q0^3) + O(p^3)
          = (gamma/2) W0^3 (1 + O(p^2)),

(`the_quadrupole_coefficient_of_theta_is_gamma_a_squared_two_minus_three_c_squared_over_four_q0_cubed`),
the exact coefficient of note 185 (2)'s `O(p^4 xi^3)`, `xi = W/q0`. The `O(p^3)` collects `rho (B-B_phys)/p^6`
(CHG) and `F/p^6`. Sign: `U > 0` at the section, so `D_B > D`, `t_B > t`, and the physical chart sees the
**smaller** twist `Omega_0(D_B) < Omega_0(D)`. In the action route this is the statement that `D_B` and `D`
are two energy coordinates for the same action `W_two`; their difference is the mean quadrupole `U`, which
is a function of `(t, z)` alone (no `lambda`), so it is a translation in `t` and does not spoil
integrability. The independent source is note 183's `F, G` (join N183-FLOW): its Lemma A coefficient has
the same `nu p^4 W^3 (3x^2-1)/2` size and shape (this re-check is in
[shift-order-p4](r3-k3-twist-shift-order-p4.md) section 2); the additive constant is energy conservation.

## 5. The physical chart and the squeeze (item 4)

Put `x = p^4 Theta/D`, so `D_B = D(1 + x)`, and `P(D) = K I^-3 (rho/(2D))^(3/2)`. Then exactly
`p^3 omega = P(D_B)(1 + x)^(3/2)(1 + r)`. With `y = sqrt(1 + x) >= 1`,

    1 + (3/2) x <= (1 + x)^(3/2) <= 1 + (3/2) x + (3/8) x^2,

because `2 y^3 - 3 y^2 + 1 = (y-1)^2 (2 y + 1) >= 0` and
`3 y^4 - 8 y^3 + 6 y^2 - 1 = (y-1)^3 (3 y + 1) >= 0`
(`the_physical_chart_reads_the_twist_at_D_B_and_the_squeeze_is_by_three_halves_x`). Since
`Theta >= theta_m > 0` and `D` is comparable to `d` on the band, `x` is comparable to `p^4/d` from above
and below (`theta_over_d_is_comparable_to_p_fourth_over_d`); the attained relative coefficient is
`(3/2) nu p^4 W0^3/(1 - e0^2)`, the `p^4/d` of the contract's (C0). This is the `(1+x)^{3/2}` formula of
[chart-split](r3-k3-twist-chart-split.md) section 1(b), reproduced here from the action's boundary term
`x = p^4 Theta/D`. C2 of that leaf stands: the form `O(p^4/d)` needs `p^4/d <= M`, since the exact factor
grows like `x^(3/2)`.

## 6. Band floor and disjointness (item 5)

`D_B - D = p^4 Theta`, `|Theta| <= M`. If `4 M p^4 <= d`, then `d <= t <= 6d` gives
`d/2 <= t_B <= 7d` (`the_two_bands_nest_when_the_shift_is_at_most_a_quarter_of_d`): the bands nest and
invariant sets transfer. If `d < p^4 theta_m/12` (and `M p^7 <= p^4 theta_m/2`), then `t_B <= 6d` forces
`t <= 6d - p^4 theta_m/2 < 0` (`below_the_floor_the_physical_band_has_negative_centred_t`): the physical
band is a band of **negative** centred `t`, disjoint from the H6 range `t > 0`. This is
[band-recentering](r3-k3-twist-band-recentering.md) section 1(ii'), reproduced from `D_B - D = p^4 Theta`.
The consequence recorded there stands: below the floor the physical `t_B` chart is not a chart on the H6
band, and the H64 argument, which uses the centred `j`, is unaffected.

## 7. The centred correction and both section signs (items 6, 7)

The first variation of `J_2 = int_0^{2 pi} W^-2 dtheta = 2 pi u^-3` in `e`, times the energy-coordinate
gap `e0 - es = nu p^4 W0^3/(2 e)`, gives the osculating (chart) term `A = 3 pi nu p^4 W0^3 u^-5`
(`the_osculating_chart_term_is_three_pi_nu_w0_cubed_over_u_to_the_fifth`). In the action route this is
the first variation of `W_two` taken at the osculating base point; it is the chart/energy-coordinate shift
and it cancels in the centred chart. From the closed form `I_1 = 3 pi N/(8 e^2 u^5)` (SYM),

    N - 8 e^2 (1 + e C)^3 = -4 u^2 (1 - u) K,
    K = C^2 (u^3 - 3u^2 + u + 1) + 2 C e (u + 1) - u^3 + u^2 + u + 1,

with `C = cos phi`, so the `u^-5` pole of `I_1` is `A` and nothing else
(`the_numerator_of_i_one_minus_the_osculating_term_is_u_squared_times_a_polynomial`). Hence for
`I_c = I_1 - A`, using `e^2 = (1-u)(1+u)`, `0 < u < 1`:

    2 (1 + u) u^3 I_c = -3 pi K,    i.e.   I_c = -(3 pi/2) K/((1 + u) u^3),

a pole of order 3 only, with no `1/d` (`the_centred_chart_twist_correction_has_a_u_to_the_minus_three_pole_only`).
At `e = 1`, `u = 0`, `K -> (1 + C)^2`, so `I_c u^3 -> -(3 pi/2)(1 + cos phi)^2 <= 0`, zero only at
`phi = pi` (`the_leading_coefficient_of_the_centred_correction_is_a_square`). **This is the reconciliation**:
the exact action expansion of `W_two` in `E` produces the same `A` (linear) term and the same `u^-3`-only
centred remainder, so the `u^-5` pole is exactly the chart shift and centring removes it. The half-turn
oddness of note 183's flow (`the_flow_of_note_183_is_odd_under_the_half_turn_of_the_section`) gives the
`theta = pi` section: `(X,Y,x,y) -> -(X,Y,x,y)` sends `F, G -> -F, -G`, so `theta = pi` with `phi`
behaves as `theta = 0` with `phi + pi`, and `W0 = 1 + e cos phi` becomes `W0 = 1 - e cos phi`. Both section
signs are thus covered by the same identity.

## 8. What is shown, and what is not

**Shown (chemlean).** Every scalar identity of sections 3 to 7: the Kepler-action first variation, the
action split, the frame angle and the lock `Delta psi - 2 pi = -Delta phi`, the `nu = alpha beta`
coefficient, the section spin factor, the `Theta` coefficient and its identification with `U/p^6`, the
`(1+x)^(3/2)` squeeze with both bounds factored, the comparability of `x` with `p^4/d`, the two band
statements, the oddness of the flow, the `u^-5` cancellation and the `u^-3`-only centred correction, and
the leading-coefficient square. 20 theorems; 17 rest on stated assumptions, 1 on `sorry`.

**Not shown (named `sorry`s, `--sorries`).** ACT (Hamilton-Jacobi first variation/Legendre transform, and
that the frame and chart terms are its boundary terms); N183-FLOW; N185-1-3; N185-4-5 (including the pivot
"no negative power of `xi`"); CHG-and-N95-PSI; SYM; CHART-square-root-and-C8.

**The pivot, stated plainly.** The k3 audit (H-ROUND3, "k3") and
[C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) section 7 name the one genuine danger:
if a correction in N185-3, N185-4 or the change bounds carried a `1/W` (`xi^-1`) pole, the centred error
would become `O(p^4/d)` and the dichotomy would change. Note 185 section 3 asserts the opposite ("division
by the chi rate leaves a factor xi in every perturbation"); this leaf does not re-derive it. In the action
route the same danger appears as: does the boundary term `S(E; z0, z1)` of `W_two` carry a negative power
of `xi`? The route does not remove the question; it concentrates it into one scalar.

## 9. Verdict

The lemma is **proved-conditional** on the seven named reads/joins, and is **not strictly closed**: no
second agent has checked it, and the reads are not re-derived against their sources. It adds no new false
claim and weakens nothing. Its content is that the round-2 split-dependent pieces — frame angle, chart
change, endpoints — are boundary and Legendre terms of the single scalar `W_two`, whose inner fast degree
contributes the exact Kepler action; and that the independently derived values of the three r3-k3 leaves
(chart-split, band-recentering, shift-order-p4) are reproduced from it, including the exact `p^4/d`
coefficient and the absence of a `u^-5` pole after centring. Whether the route can be pushed to a genuine
closure of k3-twist depends on discharging ACT and the N185 reads (in particular the no-pole claim), which
remain open.

## 10. Checks run

`uv run chemlean three_bodies/leaves/h4-k3-twist-action-frame-chart-transform.chem.py` prints
`not finished (20 theorems; resting 1 on sorry, 17 on assumptions)`. `--sorries` lists exactly ACT,
N183-FLOW, N185-1-3, N185-4-5, CHG-and-N95-PSI, SYM, CHART-square-root-and-C8. No test suite, no ruff and
no float run were made; those belong to the final judge. Only the two files of this leaf were written.
