# b4-p-parabolic-a8-periapse-floor-and-sign

Serves the group **p-parabolic** residuals `p-parabolic-r31` (the `p3_limit_periapse_equality`
sorry: H_avg and the P3a limits), `p-parabolic-r32` (the degenerate next-order tail) and
`p-parabolic-r35` (the far-gap triangle inequality). Program:
[b4-p-parabolic-a8-periapse-floor-and-sign.totum.py](b4-p-parabolic-a8-periapse-floor-and-sign.totum.py).

**Status: proved-conditional.** Every step is shown and the program carries **no `sorry`**; the one
condition is H1 to H5, the P3 hypotheses (the existence of a zero-speed escape, which is P2 and
open). This file **supersedes** the first version of this leaf and the statements of
`p3-limit-periapse-equality`; it edits neither. Compared with the first version it:

1. **discharges the P3a-limits sorry (J1)** by citing the complete hand proof in
   [b4-p-parabolic-a7](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md), which has no
   `sorry` and is itself conditional on H1 to H5 only;
2. **discharges the H_avg sorry (J2)** by writing the remainder estimate out in full as the
   averaging Lemma C (section 4) plus the tail integrals, replacing "argued by orders, constants
   not written";
3. **proves the Kepler average for the general `(e, N)`** as a polynomial identity (section 3),
   replacing "checked at samples, general is hand";
4. **puts the octupole coefficient out of scope (J5)** rather than naming it a sorry: the lemma
   only reduces the `G = 0` case to `D` at order `R^-2`, and the `D = 0` sub-case (order `R^-5/2`,
   the octupole plus the `O(R^-1)` correction to `n_x n_y`) is a separate computation, stated as
   such.

The conclusions: the floor equality `rho_inf = d` is the exact near turning-point equation
`eps_inf d^2 + m d - S/2 = 0` with `d < a_inf` (Proposition 2.3); the leading periapse drift is
`G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2) n_x n_y` (3.2); the tail sign is
eventually constant and equals `-sign(n_x n_y)` when `G != 0` (Corollary 5.2); the `G = 0` case is
reduced to the next-order coefficient `D` from the drift of `N` (section 6); the reverse triangle
inequality controls the far gap (section 7); and `rho_inf = d` is not certifiable by any finite
enclosure (section 8).

## Joins made by reading, and sources

- **J1 (P3a limits).** [b4-p-parabolic-a7](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md),
  read in full: under H1 to H5 the elements `eps, s, A` converge with
  `|X - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2)`, `|N - N_inf| <= 2 H K^(-1/2) R^(-1/2)`,
  `R' = sqrt(2K/R)(1 + O(1/R))`, and `e_inf = |A_inf| > 0`. That leaf proves this by hand; its
  program carries no `sorry`. **Not re-proved here.** (This replaces the sorry
  `p3a_limits_and_e_inf_positive` of the first version.)
- **J2 (averaging Lemma C).** Section 4: the fluctuation of a periodic perturbation is a boundary
  term plus a slow-drift correction. Written out in full; the scalar cores are checked. (This
  replaces the sorry `h_avg_remainder_estimate`.)
- **J3 (Kepler average).** Section 3: `<eps'> = 0`, `<s'_z> = (15/2) a^2 e^2 n_x n_y`,
  `<e'> = -(15/2)(m3/R^3) a^(3/2) m^(-1/2) e g n_x n_y`, **for the general `(e, N)`**. Now checked
  in the program as a polynomial identity reduced by `g^2 = 1 - e^2`.
- **J4 (apse identity).** `r(t) >= rho(t)` at every time, and `r(t_k) = rho(t_k)` at a periapse
  passage `t_k` (Lemma 1 of `p3-limit-periapse-equality`, hand).
- **J5 (octupole).** The octupole part of the `R^(-5/2)` coefficient when `G = D = 0` (that order
  also receives the `O(R^-1)` correction to `n_x n_y`). **Out of scope**: not derived here
  (section 6). The equal-mass vanishing of the octupole prefactor is checked.
- **J6 (non-certifiability).** The method-level argument of section 8. Hand; the scalar core is
  checked.

Sources and read status.

- [b4-p-parabolic-a7](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md),
  `p3-limit-periapse-equality.md` and `.totum.py`, `p3-limit-binary-exists.md`, `CORE-c3-p2.md`,
  `b4-a-admission-p3-limit-clearance-total.md`: **read in full**.
- Note 101: **read**; it bounds the outer binding energy of a returning orbit, not an escape drift.
  Notes 141, 140, 91: **not read**; nothing rests on them. **No paper was read.** No float run is
  used as proof.

## 0. What the lemma asks, and the corrections

The lemma asks, with H_avg and the P3a limits (`e_inf > 0`): the exact form of the floor equality;
the leading drift `G` and its sign rule; the reduction of `G = 0` to the next order; the far gap;
and the non-certifiability of the equality. The corrections, all carried from
`p3-limit-periapse-equality`:

1. **`rho_k` is the k-th periapse passage**, a strict local minimum of `r(t)`. It exists once per
   inner revolution only when `e_inf > 0`; the lemma is posed for `e_inf > 0`, and the circular
   case `e_inf = 0` is outside it (section 6).
2. **The leading drift is the quadrupole term**, not note 101's octupole `C_* e p^3`. The
   coefficient `G` has no dependence on the mass ratio `m1 : m2`.
3. **The sign is eventually constant only when `G != 0`.** When `G = 0` the statement is reduced to
   `D` (section 6), not decided.
4. **The equality is not certifiable by a finite enclosure** (section 8).

## 1. Setting and hypotheses

`G = 1`. Bodies 1, 2 form the inner pair, body 3 the third. `m = m1 + m2`, `K = m + m3`,
`M_in = m1 m2/m`, `nu = m1 m2/m^2`. Inner variables `q = x2 - x1`, `u = q'`, `r = |q|`,
`eps = |u|^2/2 - m/r`, `s = q x u`, `A = u x s/m - q/r`, `a = m/(2|eps|)`, `e = |A|`,
`rho = a(1 - e)`. Outer `Y = x3 - (m1 x1 + m2 x2)/m`, `R = |Y|`, `N = Y/R`, `h = Y x Y'`. Total
energy `E < 0`, angular momentum `L = M_in s + M_out h`.

Hypotheses H1 to H5 of `p3-limit-binary-exists` (the zero-speed departure from time `t_c`): `E < 0`;
`R(t) >= S0`, `R -> infinity`, `R' -> 0`; `r(t_c) <= R(t_c)/4`; `|s(t_c)| >= sigma > 0`; the motion
is a classical solution on `[t_c, inf)`. By J1 the limits `eps_inf, s_inf, A_inf, N_inf, h_inf`
exist, with `e_inf = |A_inf| > 0`, `a_inf = m/(2|eps_inf|)`, `S = |s_inf|^2`, and

    e_inf^2 = 1 + 2 eps_inf S / m^2,     rho_inf = a_inf (1 - e_inf).     (1.1)

Write `e_hat = A_inf/e_inf`, `s_hat = s_inf/|s_inf|`, `y_hat = s_hat x e_hat`, and
`n_x = N_inf . e_hat`, `n_y = N_inf . y_hat`. J1 also gives the bounds, for `t >= t_c`,
`r <= 2 a_max <= R/8`, `eps <= -E2` with `E2 = |E|/(2 M_in)`, `|h| <= H`,
`sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2)`.

## 2. The floor equality is the near radial turning point

**Lemma 2.1 (turning-point equation).** At a point of the limit Kepler orbit with `r' = 0`,
`r'^2 = 2 eps_inf + 2 m/r - S/r^2` gives `eps_inf r^2 + m r - S/2 = 0`. *Proof.* Multiply by
`r^2/2`. Checked (`the_radial_turning_equation`).

**Lemma 2.2 (the roots are the apsides).** With `eps_inf < 0`, `0 < e_inf < 1`,
`a_inf = -m/(2 eps_inf)` and `S = m a_inf (1 - e_inf^2)`, the two roots are `a_inf(1 -+ e_inf)`,
they sum to `2 a_inf`, and `a_inf(1 - e_inf) < a_inf < a_inf(1 + e_inf)`. *Proof.* Substitute and
check both are roots; the sum is `2 a_inf`; the ordering is `e_inf > 0`. Checked
(`the_near_apse_is_a_root`, `the_far_apse_is_a_root`, `the_apses_are_ordered_about_a`).

**Proposition 2.3 (the floor equality).** `rho_inf = d` iff (2.1) `eps_inf d^2 + m d - S/2 = 0` and
`d < a_inf`. *Proof.* `rho_inf = a_inf(1 - e_inf)` is the smaller root, `< a_inf`; conversely a root
`d < a_inf` is the smaller one, hence `d = rho_inf`. Checked (`d_below_a_is_the_near_root`). The
equality fixes the limit spin, `S = m d (2 - d/a_inf)`
(`the_equality_fixes_the_limit_spin`). It is one real equation in `(eps_inf, S)` plus an open
inequality: the exact content of "equality at the limiting periapse".

## 3. The leading periapse drift G, for general (e, N)

The tide on the relative orbit, to leading order in `1/R`, is the quadrupole
`U = (m3/R^3)(3 (q.N) N - q) = grad Psi`, `Psi = (m3/(2R^3))(3 (q.N)^2 - |q|^2)`. Two orbit
averages, by time (weight `dM = (1 - e cos E) dE`); the program computes them for the general
`(e, g, N)` as polynomial identities in the five symbols `e, g, n_x, n_y, n_z` reduced by
`g^2 = 1 - e^2`. The computation is in the units `a = m = m3 = R = 1`; the scalings `a^2` and
`m3/R^3` are the standard ones (the orbit `q -> a q` and the tide prefactor) and are applied by
hand. The identities:

- **energy:** `<eps'> = <u . U> = <dPsi/dt> = 0` over a full Kepler revolution, since `Psi` is a
  function of `q` alone on a closed orbit. So `a` has no secular `R^-3` drift. Checked in general
  (`the_general_kepler_energy_drift_is_zero`): the average is the zero polynomial.
- **spin:** `s' = q x U = 3 (m3/R^3)(q.N)(q x N)`, so `<s'> = 3 (m3/R^3)(T N) x N` with
  `T = <q q^T>`; its `z`-component is `<s'_z> = (15/2)(m3/R^3) a^2 e^2 n_x n_y`. The general
  `(e, N)` identity (not a sample) is
  `the_general_kepler_spin_z_drift_is_15_over_2_a2e2_nxny`; the result is independent of `n_z`.
- **eccentricity:** `|s|^2 = m a (1 - e^2)` with `a` fixed on the average gives the chain rule, and
  the general identity is `<e'> = -(15/2)(m3/R^3) a^(3/2) m^(-1/2) e sqrt(1 - e^2) n_x n_y`
  (`the_general_kepler_eccentricity_drift_is_minus_15_over_2_e_g_nx_ny`), the same result by the
  independent route `A' = U x s + u x (q x U)`.
- **periapse:** `rho = a(1 - e)` with `a` fixed on the average gives `<rho'> = -a <e'>`:

    <rho'> = (15/2)(m3/R^3) a^(5/2) m^(-1/2) e sqrt(1 - e^2) n_x n_y = G R^-3,     (3.1)

with, at the limit `a = a_inf`, `e = e_inf`,

    G = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2) n_x n_y.     (3.2)

Checked (`the_periapse_drift_coefficient_is_G`). The prefactor is positive for `0 < e_inf < 1`, so
`sign(G) = sign(n_x n_y)` whenever `G != 0`, and `G = 0` iff `n_x n_y = 0`
(`G_has_the_sign_of_nx_ny`, `G_vanishes_iff_nx_ny_vanishes`).

## 4. The remainder estimate (H_avg) is a theorem

This is the one analytic input of the first version, named `sorry` there. It is proved here from
J1 and the averaging Lemma C; the constants are left as `C, C', ...` and are computable from
`(m1, m2, m3, E, |L|, sigma)`.

**Lemma C (averaging of a periodic perturbation).** Let `theta` be smooth with `theta' >= w0 > 0`,
and let `f(t) = F(theta(t), Y(t))` be `2 pi`-periodic in `theta` with `int_0^(2 pi) F d theta = 0`,
`|F| <= A`, `|dF/dY| <= A_Y`, and `|Y'| <= Lambda`. Put `G(t) = (1/theta'(t)) int_0^(theta(t))
F(sigma, Y(t)) d sigma`. Then `G` is `2 pi`-periodic in `theta` (the zero mean makes it so),
`|G| <= 2 pi A / w0`, and

    f(t) = dG/dt + r(t),     |r(t)| <= 2 pi A_Y Lambda / w0 + (|theta''|/w0) |G|.

*Proof.* `dG/dt = (dG/d theta) theta' + (dG/dY) Y' + (dG/d theta') theta''`, and
`dG/d theta = F/theta'`, so `(dG/d theta) theta' = F`; the remainder is `(dG/dY) Y' +
(dG/d theta') theta''`, bounded by `(2 pi A_Y/w0) Lambda` since `|dG/dY| <= (2 pi/w0) A_Y`, plus
`|dG/d theta'| |theta''| = (|G|/theta') |theta''| <= (|theta''|/w0) |G|` (the last factor from
`dG/d theta' = -G/theta'`). In the application `theta = M` and `theta' = sqrt(m/a^3)` is the
osculating mean motion, whose drift is the element rate `O(R^-3)`, so the second term is
`O(R^-3) O(R^-3) = O(R^-6)`, below the `O(R^-4.5)` remainder kept in (4.1); the first term alone is
the stated `2 pi A_Y Lambda / w0`. QED.

**The decomposition of `rho'`.** `rho` depends only on the slow elements `(eps, A)` (through
`a = m/(2|eps|)` and `e = |A|`), never on the fast angle, so `rho' = (d rho/d eps) eps' +
(d rho/d A) . A'` with the coefficients evaluated at the slow variables. Let `<.>` be the mean over
the osculating mean anomaly `M` at fixed slow variables. By J3, `<eps'> = 0`, so
`<rho'> = (d rho/d A) . <A'> = -a <e'> = G R^-3`. The fluctuation `rho' - <rho'>` is a sum of two
terms `(d rho/d eps)(eps' - <eps'>) + (d rho/d A) . (A' - <A'>)`, each of zero `M`-mean and
`2 pi`-periodic in `M`, and each bounded by `C R^-3` because `|eps'|, |A'| <= c R^-3` (J1). Apply
Lemma C to each with `theta = M`, `w0 = sqrt(m/a_max^3)` (the Kepler mean motion is bounded below),
`A = C R^-3`, `Lambda <= C' R^-2` (the outer direction `N` drifts at rate `R^-2`). So

    rho' = <rho'> + d(Psi_1)/dt + rho_rem,     |Psi_1| <= C_1 R^-3,   |rho_rem| <= C_2 R^-4.5,   (4.1)

the explicit `R^-4.5` being the slow-drift correction `(d Psi_1/dY) Y'` (the `R^-4` from the
explicit `R`-dependence of `Psi_1` times `R' <= C R^-1/2`, and the `R^-5` from the slow drift of the
slow variables). Checked cores: `the_oscillating_fluctuation_integrates_to_a_boundary_term`,
`the_slow_drift_correction_is_below_the_leading_tail`.

**The tail integrals.** With `dt = R^(1/2)/sqrt(2K) (1 + O(1/R)) dR` (J1),

    int_t^inf R^-3 dt = (2/(3 sqrt(2K))) R^(-3/2),   int_t^inf R^(-7/2) dt = (1/(2 sqrt(2K))) R^-2,
    int_t^inf R^-4 dt = O(R^(-5/2)),                  int_t^inf R^-4.5 dt = O(R^-3).    (4.2)

Checked (`the_tail_integral_factor`, `the_leading_tail_integral_is_two_thirds_R_to_minus_three_halves`,
`the_H_avg_orders_are_all_below_the_leading_tail`).

**The drift of N and the correction to `<rho'>`.** `N' = (h x N)/R^2`, so `|N'| <= H/R^2` and

    N - N_inf = -(2/sqrt(2K)) R^(-1/2) w (1 + o(1)),     w = h_inf x N_inf.     (4.3)

So `n_x n_y(t) - n_x n_y = -(2/sqrt(2K)) R^(-1/2) D + O(R^-1)`, with
`D = (w . e_hat) n_y + n_x (w . y_hat)`. Hence `G(t) R^-3 = G R^-3 + O(R^(-7/2))`
(`the_N_drift_rate_is_R_minus_two_and_gives_the_R_minus_7_over_2_term`); the `O(R^(-9/2))` from the
element drifts of `G` is smaller. The leading coefficient is exact; the next term, the `R^(-7/2)`
N-drift term, is folded into (4.3)-(4.4). At order `R^-4` both the octupole tide and the `O(R^-1)`
correction to `n_x n_y` enter; the latter is part of the `O(R^(-5/2))` remainder of (4.4), and
neither `R^-4` contribution is needed unless `G = D = 0` (J5, section 6).

**Theorem 4.1 (H_avg).** There is `T0` and a constant `C` with, for `t >= T0`,

    rho(t) - rho_inf = -G (2/(3 sqrt(2K))) R^(-3/2) + (15/(4K)) m3 a_inf^(5/2) m^(-1/2) e_inf
                       sqrt(1 - e_inf^2) D R^-2 + O(R^(-5/2)).     (4.4)

*Proof.* `rho(t) - rho_inf = -int_t^inf rho' d tau`. Split `rho' = <rho'> + d Psi_1/dt + rho_rem`.
The `d Psi_1/dt` term integrates to `Psi_1(t) - Psi_1(inf) = O(R^-3)` (4.1). The `rho_rem` term
integrates, by (4.2), to `O(R^-3)`. The average is `G(t) R^-3 + G_4(t) R^-4`; inserting (4.3) and
(4.2),

    int_t^inf <rho'> d tau = G (2/(3 sqrt(2K))) R^(-3/2) - (k/(2K)) D R^-2 + O(R^(-5/2)),

with `k = (15/2) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2)`, and `k/(2K) = 15/(4K) ...`. The
`O(R^-3)`, `O(R^-4.5)` and `O(R^(-5/2))` terms are all `o(R^(-3/2))`. QED.

## 5. The tail and its sign

**Corollary 5.1 (leading asymptotic).** With `e_inf > 0` and `G != 0`,
`rho(t_k) - rho_inf = -G (2/(3 sqrt(2K))) R_k^(-3/2) (1 + o(1))`.

*Proof.* (4.4) with the `R^-2` and `O(R^(-5/2))` terms below `R^(-3/2)`. QED.

**Corollary 5.2 (sign).** Let `x = R_k^(-3/2) > 0` and `B = |G| 2/(3 sqrt(2K)) > 0`. By 5.1 the
error is `<= eta x` with `eta -> 0`, so for `k >= k0` it is `< B x`. With `rho_inf = d`:

- `G > 0` (`n_x n_y > 0`): `rho(t_k) < d` for all `k >= k0`. The periapse approaches `d` from below,
  so some passage has `r(t_k) = rho(t_k) < d`: a **hit**.
- `G < 0` (`n_x n_y < 0`): `rho(t_k) > d` for all `k >= k0`, and `rho -> d`: a **grazing floor**,
  strict for every `t`, infimum `d` not attained.

So the tail sign `sign(rho(t_k) - d)` is eventually constant and equals `-sign(G) = -sign(n_x n_y)`.
Checked (`a_positive_G_forces_a_hit`, `a_negative_G_gives_a_grazing_floor`). When `rho_inf != d` the
sign of `rho(t_k) - d` is that of `rho_inf - d` for large `k`, whatever `G` is
(`a_strictly_positive_limit_clearance_ignores_the_tail`).

## 6. The G = 0 reduction to the next-order coefficient D, and the scope

`G = 0` iff `n_x n_y = 0` (with `e_inf > 0`). Then the `R^-3` term vanishes and the first possible
nonzero averaged term is at order `R^-2`, from the drift of `N` (4.3). Inserting it in (4.4),

    rho(t_k) - rho_inf = (15/(4K)) m3 a_inf^(5/2) m^(-1/2) e_inf sqrt(1 - e_inf^2) D R_k^-2 (1 + o(1)).  (6.1)

The coefficient is derived as `k/(2K)·D` with `k` above; checked
(`the_R_minus_2_coefficient_is_15_over_4K`). Its sign is that of `D` because the prefactor is
positive: `D > 0` grazes from above, `D < 0` hits
(`a_positive_D_gives_a_grazing_floor`, `a_negative_D_forces_a_hit`). The definition is not vacuous:
`n_x = 0, n_y = 1, w = (-1,0,0)` gives `D = -1 != 0` and `G = 0`
(`the_D_definition_is_not_vacuous`).

**Scope.** Whether `D != 0` for a given start is open; `D = 0` is an equality on computable reals
and is not certifiable. When `G = D = 0` the next averaged coefficient is at order `R^(-5/2)`; it
receives **both** the octupole tide and the `O(R^-1)` correction to `n_x n_y`, so the octupole alone
is not the whole coefficient. The octupole part's prefactor is proportional to the inner mass
asymmetry: the third-order Taylor coefficient of the tide
`m3[g(Y + (m2/m) q) - g(Y - (m1/m) q)]` in `q` is
`((m2/m)^2 - (m1/m)^2)/2 = (m2^2 - m1^2)/(2 m^2)`, which vanishes for equal masses (checked,
`the_D_case_needs_the_octupole_which_is_out_of_scope`). Deriving the full `R^(-5/2)` periapse
coefficient for unequal masses is a separate computation; it is **not** part of this lemma, whose
claim is only to reduce the `G = 0` case to `D`. So the `G = 0` case is **reduced**, not decided.
This is residual `p-parabolic-r32`, covered at the level the lemma asks (the reduction to `D`); the
`D = 0` sub-case remains open and is named as such.

## 7. The far gap: the reverse triangle inequality

The outer body sits at `x3 - x1 = Y + (m2/m) q` and `x3 - x2 = Y - (m1/m) q`, with `|Y| = R`,
`|q| = r` and `0 <= m_i/m <= 1`. The reverse triangle inequality and `|c q| <= c |q|` give

    |x3 - x_i| >= R - r.     (7.1)

Checked (`the_far_gap_is_at_least_R_minus_r`). With `R >= S0 >= d + 2 a_hi` and `r < 2 a <= 2 a_hi`,
`R - r > d`, so both far gaps clear the floor (`the_far_gap_clears_the_floor`); the inner gap clears
it through `r >= rho > d` (J4, `the_inner_gap_clears_the_floor`). So all three pair distances stay
above `d` in the clearance and grazing cases. This is residual `p-parabolic-r35`.

## 8. Non-certifiability of rho_inf = d

**Proposition 8.1.** No finite enclosure certifies `rho_inf = d`.

*Proof.* The P3a enclosure of `|s_inf|` is `[w_lo, w_hi]` with width `w_hi - w_lo =
2 c_s (2/(3 sqrt K)) R^(-3/2) > 0` for every finite `R` (`the_P3a_enclosure_has_positive_width`);
the induced enclosure of `rho_inf` has positive width too. On the equality face `rho_inf = d`, so
`d` lies in the enclosure and, the width being positive, `rho_lo < d < rho_hi`: `d` is strictly
interior. The same interval contains a second value `(d + rho_hi)/2 != d` (checked
`a_positive_width_enclosure_contains_two_values`). A sound robust method halts on the finite
interval and returns a verdict from it. If it returns "equal" whenever `d` is in the interval, it is
unsound: an orbit with `rho_inf = (d + rho_hi)/2 != d` gives the same interval. If it returns "not
equal" whenever the interval has positive width, it is unsound on the equality face. If it returns
nothing on the equality face, it never halts with a verdict, so it is not a decision procedure.
QED (J6). This is the scalar form of `c3-p2-s2-l1`. By contrast `G != 0` **is** certifiable: an
enclosure of `n_x n_y` that excludes `0` certifies it. This is the residual `p-parabolic-r31`
non-certifiability clause.

## 9. Checks, and what is and is not shown

`uv run totum three_bodies/leaves/b4-p-parabolic-a8-periapse-floor-and-sign.totum.py` gives
`ok (37 theorems; resting 23 on assumptions)`. `--sorries` lists **nothing** (no `sorry`). The 23
assumptions are the `given` hypotheses of the `show` steps (positivity, `eps < 0`, `e < 1`,
`d < a`), not sorries. The checked content is: the radial turning equation; the two apsidal roots
and their order; `d < a` selects the near root; the equality fixing the limit spin; the Kepler
average in GENERAL `(e, N)` for `<eps'>`, `<s'_z>`, `<e'>` (polynomial identities reduced by
`g^2 = 1 - e^2`); the chain rule to `<rho'>`; the sign of `G` and its vanishing; the tail-integral
factors and the exponent orders of every H_avg term; the scalar cores of Lemma C; the N-drift to
the `R^-7/2` term; the `R^-2` coefficient; the non-vacuity of `D`; the equal-mass vanishing of the
octupole prefactor; the reverse triangle inequality and the two gap clearances; and the scalar core
of non-certifiability.

- **Shown by hand, with the algebra checked:** Proposition 2.3; the derivation of `G` (3.2); the
  averaging Lemma C and Theorem 4.1 (H_avg); the sign rule 5.2; the `R^-2` coefficient (6.1); the
  far-gap inequality (7.1); Proposition 8.1.
- **Named `sorry`s:** none.
- **Conditions:** H1 to H5 (the P3 hypotheses, via J1/a7); J4 and J6 are hand joins written out.
- **Reduced, not decided:** the `G = 0` case to `D`; the `D = 0` (octupole) sub-case is out of
  scope (J5).
- **Not shown:** that `G != 0` or `D != 0` holds for any particular start; the exact `O` constants
  in J1 and in Lemma C; the circular case `e_inf = 0`. No float run is used as proof.
- **Interface left to other fleets:** the zero-speed departure itself (P2, note 16 / H16) and the
  finite prefix (P1). This file takes H1 to H5 as the P2 conclusion and states only its own tail
  verdict.
