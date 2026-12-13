# h4-k3-twist-exact-shift-and-theta: the exact `p^4` chart shift, the attained `p^4/d`, and the sharp pole threshold

Lemma `h4-k3-twist-exact-shift-and-theta`. It serves the core `k3-twist` (kind: computation) and,
through it, H41(B), contract C0/REM_C8, the p0-ledger entry TWIST-ERR, H64's width choice, and the
I2 dispute `O(p^4 + p^2 d)` versus `O(p^4/d)`.
Checks: [h4-k3-twist-exact-shift-and-theta.chem.py](h4-k3-twist-exact-shift-and-theta.chem.py).

**Status: proved-conditional.** Every algebraic step is shown in chemlean, together with the
standard hand joins (H-LEG, H-MEAN, H-DPRIME) and the classical Kepler mean (H-KEP). Five named
reads remain: **U-A, CHG, CHART, N185-3, N185-4**. N185-3 and N185-4 are not independent: their own
leaves reduce them to U-A, CHART, RATES, KIN, FLOW, LOCK, FRAME-LON, IFT, so the unclosed sub-reads
are more than five and one of them (FRAME-LON) is an unchecked hand step (section 8). Without the
reads the exact shift, the leading term, the sign, the comparability, the exact twist factor and the
sharp pole ledger still stand; the remainder orders, the `C^8` norms free of `d`, and the
differentiated statements need them. No `sorry` stands for a derivation that is skipped: each names a
source read but not rederived.

This escalation confirms the earlier ones and adds three things.

* **F1 (the `q0` exponent).** `q0 - 1 = O(p^2)`, not `O(p)`. Confirmed independently from the exact
  identity `K rho^2 (q0 - 1) = -p^2 (1 + 2 rho C H)` plus the band relation `C = sigma p + p^2 v`.
  The band relation is CHART (a named read), so this exponent is conditional on CHART, not on algebra
  alone. Sections 4 and 9.
* **F4 (the sharp pole threshold).** The earlier pass proved "no `1/W` pole" without saying what one
  would cost. Here is the exact ledger. In the eccentric anomaly `E`, a relative correction `W^k`
  gives the integrand `W^{k-2} dpsi = U^{k-3/2} X^{1-k} dE`, `X = 1 - e cos E`, `U = 1 - e^2`. Its
  `X`-power is `1 - k`, so the integrand is bounded in `X` iff `k <= 1`; a `k >= 2` correction has an
  `X`-pole near `E = 0`, but its integral still converges to `U^{3/2}` times a bounded factor, so it
  is the *smallest*, not the worst, case. The relative cost `Q_k = (int W^{k-2} dpsi)/(int W^{-2} dpsi)`
  against the exact `W^{-2}` satisfies `Q_k <= C` when `k >= 0` and `Q_k >= c U^{-|k|} >= c/(C d)`
  when `k <= -1`. So the cost is the relative error `O(p^4)` for `k = 0`, `O(p^4 d)` for `k = 1`,
  `O(p^4 d^{3/2})` for `k >= 2`, and exactly `(1 + e^2/2) p^4/(1 - e^2)` for `k = -1`, i.e.
  `O(p^4/d)`. **A single negative power of `W` flips the centred `O(p^4)` to `O(p^4/d)`.** This is
  the exact threshold of the dichotomy: the centred chart is `O(p^4)` iff no correction carries
  `W^{-1}`. Sections 6 and 9.
* **F3 (the settled differentiated error).** The task's two forms are both correct, in their own
  norms. The value compared with `Omega_0(t)` carries the energy window, `O(p^4 + p^2(d + eta))`;
  every `(j,z)`-derivative and the comparison with `P(D(t))` or `P(D_B)` do not, `O(p^4 + p^2 d)`
  and `O(p^4)`. The `p^2 d` is the `j`-derivative of the one exact scalar `c(t)`. Section 7.

`Theta` (`F4`) and the exact shift, the algebra, the sign, the comparability and the attained
coefficient are unconditional algebra plus the hand joins. The exponent (F1) needs the band relation
`C = sigma p + p^2 v`, which is CHART (a named read), so F1 is conditional on CHART too. The
remainder orders and every `C^8(j,z)` statement rest on the five reads. So the leaf is
**proved-conditional**, not closed.

## Sources and joins

Read in this pass (and in the pass it escalates):

* [Note 95](../notes/95-b-forced-pair.md) section 1: `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`,
  `lambda = gamma/nu`, `nu = alpha beta`, `gamma = m3/(m1+m2)`, `K = 1+gamma`, `rho = lambda/K`. **Read.**
* [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2. **Read.** Used: `H = |h| = sqrt(K)/p + O(1)`,
  `Q = H^2/K`, `q0 = p^2 Q`, `p^2 Q = 1 + O(p^2)`, `p H` bounded, `c = k.m = sigma p + p^2 v + O(p^3)`,
  `sigma = nu sqrt(K)/(2 gamma)`, `rho = gamma/(K nu)`, `N = x f + y g`, `k.N = l x`, `l^2 = 1 - c^2`,
  `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, `B`, `D_B`.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 5, (1) to (6). **Read.** (1) the energy
  decomposition `E = -1/(2I^2) + rho B + U + F`, `U = -<Psi>`; (2) `D(t) = -rho B_phys/p^2 + O(p^4 xi^3)`;
  (3) `e^2 = 1 - 2 q0 D/(rho K) - 2 q0 U/(rho K p^2)`; (4) `e - e0 = p^4 W^3 g`; (5) the centred twist
  `p^3 omega = P(D)(1 + O(p^4))`; (6) the `F`-difference.
* [Note 184](../notes/184-b-polar-band.md) section 2: the band relation `C = sigma p + O(p^2)`, `D_0 C = O(p^4)`.
  **Read.**
* The r3 leaves [chart-split](r3-k3-twist-chart-split.md) sections 1 to 3, [shift-order-p4](r3-k3-twist-shift-order-p4.md),
  [band-recentering](r3-k3-twist-band-recentering.md), [N185-3](r3-k3-twist-N185-3-smooth-slow-flow.md),
  [N185-4](r3-k3-twist-N185-4-all-orders.md), [C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md),
  [frame-term](r3-k3-twist-frame-term.md). **Read.** [H-ROUND3.md](H-ROUND3.md) section k3. **Read.**

Not used: no outside paper, no float run, no CAS output. No number in this leaf is a float.

Joins that no program checks:

* **U-A** (named sorry). Note 185 (1) and note 95 section 1, read not rederived:
  `E = -1/(2I^2) + rho B + U + F`, `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`, bounds smooth
  on a smaller fixed domain after extracting `xi^3`. Note 185 (1) itself is derived from note 52
  sections 1, 3, 4, so naming U-A as note 185 (1) is a weaker naming than note 52; the deeper
  N185-3/N185-4 leaves read note 52's statements.
* **CHG** (named sorry). Note 185 section 2, read not rederived: the changes of `N, zeta, xi` between the
  physical and transformed charts are `O(p^7 xi^4)`, `O(p^7 xi^4)`, `O(p^7 xi^5)` with derivatives,
  giving `rho(B-B_phys)/p^6 = O(p^3)`.
* **CHART** (named sorry). Note 185 section 3 / h62, read not rederived: `q0` and the frame are analytic
  in the slow state for `|c| <= 1/2`, `q0 = 1 + O(p^2)`, `p H` bounded. Sharpens the `q0` exponent (F1).
* **N185-3** (named sorry). Note 185 section 3, read not rederived: with `F` omitted the slow variables at
  fixed `psi` are smooth in `(t, z)` through `xi = 0`, with `d`-free `C^8` norms. Its own leaf reduces it
  to U-A, CHART, RATES, KIN, FLOW, and also carries LOCK (h22 (L), for the `C^0` remark on `delta`) and
  FRAME-LON. **FRAME-LON is a hand step with no source**: the longitude-reference join in its section
  5 (d), on which interface (d) of N185-3 rests. So the unclosed reads behind N185-3 are larger than the
  five named here. Supplies the `C^8` norm of `Theta` and the exact clock.
* **N185-4** (named sorry). Note 185 (4), read not rederived: `e - e0 = p^4 W^3 g`, `g` smooth,
  `W = W0(1 + O(p^4 W0^2))`. Its own leaf reduces it to U-A, CHART, IFT, FLOW. Supplies the smooth `W`
  in the `C^8` norm of `Theta`, and the `W^3` numerator of the correction.
* **H-LEG, H-MEAN, H-DPRIME, H-KEP** (hand, standard). See section 3; the algebraic cores are checked.
* **H-INT** (hand, classical, new). `int_0^{2pi} dE/(1 - e cos E)^m = 2 pi P_m(e)/(1-e^2)^{m-1/2}` for
  integer `m >= 1`, `P_m` a polynomial; in particular the cases `m = 1, 2, 3` used in section 6.

## 0. Notation

`F` is omitted except in the exact shift. `0 < p < p0`, `|E + 1/2| <= eta p^2`. The band is
`d <= t <= 6d`, `j = t/d in [1,6]`, `0 < d <= d0`. The section is near periapsis: `theta = 0` with
`phi` near 0, or `theta = pi` with `phi` near `pi`; in both `x = cos theta = +-1`.

* `I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`, `a = I^2`, `D(t) = t(I+I_inf)/(2 I^2 I_inf^2)`.
* `D_B = -rho B_phys/p^2`, with `B_phys = |V|^2/2 - K/R` in physical coordinates at the section.
* `P(D) = K I^-3 (rho/(2D))^(3/2)`, `Omega_0(s) = K (rho/(2s))^(3/2)`.
* `q0 = p^2 H^2/K = p^2 Q`, `xi = W/q0`, `W = 1 + e cos psi`, `psi = theta - phi`,
  `e0^2 = 1 - 2 q0 D/(rho K)`, `u^2 = 1 - e0^2`, `W0 = 1 + e0 cos psi`.
* `lambda = gamma/nu`, `nu = alpha beta`, `rho K nu = gamma`, `c = k.N`, `k.N = l x`, `l^2 = 1 - c^2`.
* `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, `p = rho sqrt(K)/|L|`.

## 1. The statement

**Lemma.** In the setting of section 0:

* **(shift)** `p^2 (D_B - D) = U + F + rho(B - B_phys)` exactly.
* **(algebra)** the dipole of `Psi` cancels, the quadrupole coefficient is `nu`, and the circular
  mean is `<r^2 P2(q.N/r)> = (a^2/4)(1 - 3 (k.N)^2)`.
* **(theta)** at the periapsis section `Theta := (D_B - D)/p^4` satisfies `Theta = U/p^6 + O(p^3)`,
  where `U/p^6 = (gamma/2)(W0^3/q0^3)(1 + O(p^2)) = (gamma/2) W0^3 (1 + O(p^2))`, and `Theta > 0`.
* **(size)** `x := p^4 Theta/D` satisfies `c1 p^4/d <= x <= c2 p^4/d` for constants free of `p`, `d`.
* **(factor)** `p^3 omega = P(D_B)(1 + x)^(3/2)(1 + r)` with `||r||_{C^8(j,z)} <= C p^4` (section 7),
  the factor `(1 + x)^(3/2)` is exact, and the leading relative term is
  `(3/2) x = (3/2) nu p^4 W0^3/(1 - e0^2)(1 + O(p^2))`, positive and attained.
* **(pole)** no correction to the twist integrand carries a negative power of `xi = W/q0`; the
  exact threshold is `W^{>=0}`, and a single `W^{-1}` would cost `p^4/d` (section 6, F4).

The exponent in (theta) is `p^2` (F1).

## 2. The exact chart shift

Note 185 section 1 defines `p^2 D = -1/(2I^2) - E`. Note 185 (1) writes `E = -1/(2I^2) + rho B + U + F`.
Hence `p^2 D = -rho B - U - F`. By definition `p^2 D_B = -rho B_phys`. Subtracting:

    p^2 (D_B - D) = U + F + rho(B - B_phys),                           (2.1)

checked (`the_chart_shift_is_exactly_the_mean_quadrupole_plus_the_outer_change`); it is eq (2) of
note 185 with the error written out. With `D_B - D = p^4 Theta`, dividing by `p^6` gives

    Theta = U/p^6 + F/p^6 + rho(B - B_phys)/p^6.                       (2.2)

By CHG `rho(B - B_phys) = O(p^9 xi^4)`, so `rho(B-B_phys)/p^6 = O(p^3)` at the section (`xi = O(1)`);
`F/p^6 = O(exp(-b0/p^3))`. So `Theta = U/p^6 + O(p^3)`, checked
(`the_shift_equals_theta_once_the_outer_change_is_small`).

## 3. The quadrupole/dipole algebra and the circular mean

**Multipoles.** With `1/|Y + s q| = 1/R - s n/R^2 + s^2 r^2 P2/R^3 - s^3 r^3 P3/R^4 + ...`, `n = N.q`
(H-LEG), note 95's `Psi` has terms at `s = beta` (weight `alpha`) and `s = -alpha` (weight `beta`).
With `alpha + beta = 1`: monopole `0`; dipole `0`; quadrupole `lambda nu r^2 P2/R^3`; octupole
`lambda nu (alpha-beta) r^3 P3/R^4`. Since `lambda nu = gamma`,
`Psi = gamma r^2 P2(q.N/r)/R^3 + O(r^3/R^4)`, quadrupole coefficient `nu`
(`the_dipole_cancels_and_the_quadrupole_coefficient_is_nu`).
The sign of every term here is `(-s)^l`, from `1/|Y + s q| = sum_l (-s r/R)^l P_l(N.q/r)`; this is
checked in chemlean. The frozen round-3 leaves [chart-split](r3-k3-twist-chart-split.md) line 170 and
band-recentering carry the opposite `+s^3` convention and hence the octupole `nu(beta-alpha)`; the
quadrupole and every result of this leaf are unaffected, since the octupole enters only the `O(p^8)`
mean. Only this leaf is corrected here.

**Circular mean (H-MEAN).** For `q = a(cos L e1 + sin L e2)`, `<r^2 P2(q.N/r)> = (3/2)<(q.N)^2> - a^2/2
= (a^2/4)(1 - 3(k.N)^2)` (`the_circular_mean_of_the_quadrupole`). The eccentric correction is even in
`b`, hence `O(|b|^2) = O(p^4)`; the octupole mean is `O(p^8)`.

## 4. Theta at the section: leading term, sign, and the exponent (F1)

At the section `k.N = l x`, `x^2 = 1`, `l^2 = 1-c^2`, so `1 - 3(k.N)^2 = 3c^2 - 2`, and
`U = -<Psi> = gamma a^2(2 - 3c^2)/4 * R^{-3}`
(`at_the_section_minus_the_mean_quadrupole_is_gamma_a2_two_minus_three_c2_over_four`). With
`R^{-3} = p^6 xi^3 = p^6 W^3/q0^3`, `U = p^6 Theta_lead`, `4 q0^3 Theta_lead = gamma a^2 (2 - 3c^2) W^3`
(`theta_leading_term_is_gamma_a2_two_minus_three_c2_w_cubed_over_four_q0_cubed`). With `a^2 = 1 + O(p^2)`,
`(2 - 3c^2)/2 = 1 + O(p^2)`, `W = W0(1 + O(p^4 W0^2))`:

    Theta_lead = (gamma/2)(W0^3/q0^3)(1 + O(p^2)).                     (4.1)

**The exponent of `q0 - 1`.** `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` gives `rho^2 H^2 + 2 rho C H = |L|^2 - 1`.
With `|L|^2 = rho^2 K/p^2` and `q0 = p^2 H^2/K`, multiplying by `p^2/K` gives the **exact** identity

    K rho^2 (q0 - 1) = -p^2 (1 + 2 rho C H)                             (4.2)

(`the_c_relation_gives_q0_minus_one_exactly`). The band `C = sigma p + p^2 v` and `p H = r + p w`
(`r = sqrt(K)`, `r`, `w`, `v` bounded; CHART) with `2 rho sigma r = 1`
(`two_rho_sigma_root_k_is_one`) give `2 rho C H = 1 + p g`, `g = 2 rho sigma w + 2 rho p v H`
(`the_band_makes_two_rho_c_h_equal_one_plus_p_g`). Substituting,

    K rho^2 (q0 - 1) = -2 p^2 - p^3 g,   |K rho^2 (q0 - 1) + 2 p^2| <= G0 p^3,   (4.3)

i.e. `q0 - 1 = -2p^2/(K rho^2) + O(p^3) = O(p^2)`
(`q0_minus_one_is_order_p_squared_in_the_band`). This agrees with note 183 section 2 (`p^2 Q = 1 + O(p^2)`).
The earlier reading `H = sqrt(K)/p + O(1)`, giving `q0 = 1 + O(p)`, is a valid but non-sharp **upper**
bound; `h = O(p)` is forced by (4.3) (`the_old_h_bound_only_gives_order_p_and_is_not_sharp`). So

    Theta = (gamma/2) W0^3 (1 + O(p^2)).                               (4.4)

**Sign.** Near periapsis `cos psi >= 0` and `0 <= e <= 1`, so `W >= 1`; and `3c^2 <= 1` on the band,
`a^2 > 0`, `gamma > 0`, `q0 > 0`. Hence `4 q0^3 Theta_lead >= gamma a^2 > 0`, so `Theta_lead > 0`
(`the_theta_is_positive_at_a_periapsis_section`); with the error `O(p^2)` smaller than `gamma/2`, `Theta > 0`
and `D_B > D` at the section. The physical chart sees the **larger** binding `D_B` and the smaller model
twist `Omega_0(D_B) < Omega_0(D)`; the true twist exceeds `P(D_B)` (section 7).

## 5. `x = p^4 Theta/D` is comparable to `p^4/d`

From (4.1) and `gamma = rho K nu`,

    x = p^4 Theta/D = p^4 nu a^2 (2 - 3c^2) W^3 / (2 q0^2 u^2),           (5.1)

using `u^2 = 1 - e0^2 = 2 q0 D/(rho K)` (note 185 (3) with `U` moved to the right). At `a=1`, `c=0`, `q0=1`
this is `x = p^4 nu W0^3/u^2` (`the_relative_shift_is_nu_w_cubed_over_one_minus_e0_squared`). On the band
H-DPRIME gives `D = d j kappa(j)` with `kappa` bounded between fixed positive constants on `j in [1,6]`, so
`c_D d <= D <= C_D d`. By (4.4) and the sign, `c_T <= Theta <= C_T`. Therefore

    (c_T/C_D) p^4/d <= x <= (C_T/c_D) p^4/d.                              (5.2)

This is (size), checked (`the_relative_shift_is_comparable_to_p4_over_d_above_and_below`); the constants
are free of `p` and `d`.

## 6. The pole: the eccentric-anomaly regularisation and the sharp threshold (F2, F4)

**(a) The exact factorisation.** With `e` the outer eccentricity, `psi` the true anomaly and `E` the
eccentric anomaly, `cos psi (1 - e cos E) = cos E - e`, so `W = (1-e^2)/(1 - e cos E)` exactly:

    W X = U,   X = 1 - e cos E,   U = 1 - e^2,                           (6.1)

checked (`the_eccentric_anomaly_factorises_one_over_w`). The numerator `X` is a bounded trigonometric
polynomial; the only degenerate factor is the scalar `U`.

**(b) The clock is `W^-2` exactly.** `dpsi/dE = sqrt(U)/X` (Kepler), so `W^-2 (dpsi/dE) = X/U^{3/2}`, a
bounded polynomial over the scalar `U^{3/2}` (`the_w_integrand_in_the_eccentric_anomaly_has_only_the_half_power_degeneracy`). Integrating,

    <W^-2> = (1 - e^2)^(-3/2),                                            (6.2)

the classical Kepler mean (`the_exact_circle_identity_for_the_period_mean`; the integration is H-KEP).
The outer clock is `dchi/dtime = sqrt(K q0) p^3 xi^2`, `xi = W/q0`, so `dtime/dchi = q0^{3/2}/(sqrt(K) p^3 W^2)`
with `W^-2` **exact** (`the_outer_clock_is_exactly_q0_to_the_three_halves_over_root_k_p_cubed_w_squared`).

**(c) The sharp W-power ledger (F4).** Write a relative correction to the twist integrand as `W^k`, `k` an
integer. From (6.1),

    W^(k-2) dpsi = U^(k-3/2) X^(1-k) dE,   (W^(k-2) dpsi/dE)^2 = U^(2k-3) X^(2-2k),   (6.3)

an exact identity. The `X`-power in the integrand is `1 - k`. Since `1 - e <= X <= 1 + e`, the integrand
is pole-free (and bounded) in `X` iff `k <= 1`; a `k >= 2` correction has an `X`-pole at `X = 1 - e`. The
checked cases `k = 2, 1, 0, -1` are
`the_eccentric_anomaly_writes_the_correction_in_X_and_U`. The relative cost of the correction is
`Q_k = (int_0^{2 pi} W^{k-2} dpsi)/(int_0^{2 pi} W^{-2} dpsi) = U^{k-3/2}(int_0^{2 pi} X^{1-k} dE)/(2 pi U^{-3/2})`.
The numerator is exact and elementary at each small `k`: `k = 0` gives `U^{-3/2}·2 pi`, so `Q_0 = 1`;
`k = 1` gives `U^{-1/2}·2 pi`, so `Q_1 = U`; `k = -1` gives `U^{-5/2}·2 pi (1 + e^2/2)`, so
`Q_{-1} = (1 + e^2/2)/U`; `k = -2` gives `Q_{-2} = (1 + 3 e^2/2)/U^2`. For `k >= 2`, H-INT with `m = k-1`
gives `int X^{1-k} dE = 2 pi P_{k-1}(e) U^{-(k-3/2)}`, so `Q_k = P_{k-1}(e) U^{3/2}`, and `P_{k-1}` is
bounded on `e in [0,1]`. With `U = 1 - e^2 <= C d`:

| correction `W^k` | `Q_k` | cost in the twist error (amplitude `p^4`) |
| --- | --- | --- |
| `k >= 2` | `P_{k-1}(e) U^{3/2}` | `<= C p^4 d^{3/2}` |
| `k = 1` | `U` | `<= C p^4 d` |
| `k = 0` | `1` | `p^4` |
| `k = -1` | `(1 + e^2/2)/U` | `>= p^4/(C d)` |
| `k <= -2` | `>= c/U^{|k|}` | `>= c p^4/d^{|k|}` |

Every `k >= 0` costs at most `C p^4`; every `k <= -1` costs at least `p^4/(C d)`. The threshold is exactly
`k = 0`, and the jump from `k = 0` to `k = -1` is the whole factor `1/U = O(1/d)`. This is checked
(`a_single_minus_one_power_of_w_costs_p4_over_d`): a single negative power of `W` turns `O(p^4)` into
`O(p^4/d)`, and the sharpest nonnegative case `k = 0` is exactly `1`, not smaller.

**Scope of the ledger.** The table is for integer `W`-powers. A hypothetical non-integer negative power
`W^{-s}`, `0 < s < 1` (for example `W^{-1/2}`), would give `Q_{-s} = O(U^{-s}) = O(d^{-s})`, an
intermediate cost `p^4 d^{-s}` rather than `p^4` or `p^4/d`; a fractional positive power `W^{s}`,
`0 < s < 1`, is bounded in `X` (X-power `1 - s > 0`) with cost `O(p^4 d^{s})`. None is exhibited in
N185-3 or N185-4, and every correction there is an integer power of `W`, so the dichotomy is exact for
the corrections this leaf has. This leaf does not prove a fractional power cannot arise later; it finds
none, and a fractional power would move the threshold.

So the pivot obligation of H-ROUND3 k3
("no negative power of `xi` in any correction") is exactly the statement that every correction in
N185-3, N185-4 and ETA_SMOOTH carries `W^{>=0}`. Given the reads, the rate correction is `p^6 xi^3 =
p^6 W^3/q0^3` (k = 3, negligible) and the energy correction is `e - e0 = p^4 W^3 g` (k = 3, negligible);
the `dpsi/dchi` factor is `W`-free. So no `W^-1` occurs, the centred `O(p^4)` is not an artifact, and the
physical chart's `p^4/d` is the exact division by `D ~ (1-e0^2)`.

**(d) Clean `d`-counting for every `(j,z)`-derivative.** By note 185 (3), `1 - e0^2 = 2 q0 D/(rho K)`, so
the degenerate scalar of the exact clock is `(1-e0^2)^(-3/2) = (rho K/(2 q0 D))^(3/2)`, a function of `D`
and `q0`. A `j`-derivative is `d` times a `t`-derivative; `D'(t) = 1 + O(p^2)` (H-DPRIME) and `D = d j kappa(j)`,
so `d (log D)_t = O(1)`: `(1-e0^2)^(-3/2)` and every `j`-derivative is `O(d^(-3/2))`, no extra `1/d`. The
remaining factors (`q0`, `W0`, the `1 + O(p^4)` of `dpsi/dchi`) are smooth in `(t,z)` with `d`-free `C^8`
norms (N185-3, N185-4), and their `j`-derivatives gain at most the factor `d <= 1`. So `||r||_{C^8(j,z)} <= C p^4`
and `||x||_{C^8(j,z)} <= C p^4/d`, `C` free of `d`.

**(e) The physical `p^4/d` is the division by `D`.** `1 - e_B^2 = 2 q0 D_B/(rho K)`, so the mean-factor ratio
is `(D_B/D)^(3/2) = (1+x)^(3/2)`. The physical chart's relative error is exactly the ratio `D_B/D - 1 = x ~
p^4/d`, the division by `D ~ (1-e0^2)`, not a pole in `E`. This is the precise sense in which the dichotomy
is a chart statement.

**Conclusion.** The only `W`-degeneracy is the exact `W^-2` of the outer clock; the corrections carry
`W^{>=0}`; a single `W^{-1}` would cost `p^4/d` and nothing smaller (F4). This **reduces** obligation
(1) of H-ROUND3 k3, for this leaf, to the reads: the cost criterion is proved here, and that the
corrections in N185-3/N185-4 carry `W^{>=0}` is asserted by those reads, not rederived here.

## 7. The exact twist factor, the attained coefficient, and the settled differentiated error

**Exact factor.** `P(D)/P(D_B) = (D_B/D)^(3/2) = (1 + x)^(3/2)`, `D_B = D + p^4 Theta`
(`the_ratio_of_the_twists_is_exactly_one_plus_x_to_the_three_halves`). The centred-chart twist is
`p^3 omega = P(D)(1 + r)`, `||r||_{C^8(j,z)} <= C p^4` (note 185 (5); N185-3, N185-4; section 6(d)). So

    p^3 omega = P(D_B)(1 + x)^(3/2)(1 + r).                               (7.1)

**Expansion.** For `x >= 0`, `1 + (3/2)x <= (1 + x)^(3/2) <= 1 + (3/2)x + (3/8)x^2`
(`the_exact_factor_is_squeezed_by_three_halves_x`). By (5.1) with `q0^{-2} = 1 + O(p^2)`,

    (3/2) x = (3/2) nu p^4 W0^3/(1 - e0^2)(1 + O(p^2)),                   (7.2)

positive for every `e in (0,1)` and every `phi`
(`the_attained_leading_coefficient_is_three_halves_nu_p4_w0_cubed_over_u_squared`). Since `W0 >= 1 - e > 0`,
the coefficient never vanishes: `O(p^4/d)` is **attained**, not merely an upper bound.

**The settlement (F3).** The task's `O(p^4 + p^2 d)` and `O(p^4/d)` are not rivals: they are three
different comparisons, all correct.

| compared with | value (`C^0`) | every `j,z`-derivative (`C^8`) |
| --- | --- | --- |
| centred `P(D(t))` | `O(p^4)`, `d`-free | `O(p^4)`, `d`-free |
| centred `Omega_0(t)` | `O(p^4 + p^2(d + eta))` | `O(p^4 + p^2 d)` |
| physical `P(D_B)` | `O(p^4)`, `d`-free | `O(p^4)`, `d`-free |
| physical against `P(D(t))` or `Omega_0(t)` | `O(p^4/d)` | `O(p^4/d)` |

The `p^2 d` and the `p^2 eta` are both properties of the one exact scalar
`c(t) = P(D(t))/Omega_0(t) = I_inf^{3/2}(1 + p^2 t/(2 I_inf))^(-3/2)`, evaluated at `t = d j`; the `eta`
sits in the `t`-free part `I_inf^{3/2} = 1 + O(eta p^2)` and so survives at `C^0` but not in any
`j`-derivative (`the_value_error_carries_the_energy_window_and_the_derivative_error_does_not`). The
`p^4/d` is the physical-chart shift `x`; the `p^4` is the centred- and physical-`P(D_B)`-chart residual.
This is correction C1 of `r3-k3-twist-chart-split`, made exact: the two error forms are the value and
the derivative readings of the same `c(t)`, and only the centred/`P(D_B)` comparisons (the ones H64 uses)
are `d`-free.

**Centred return time.** `T = 2 pi I^3 omega` up to `O(p^6 xi^3)`. The `I^3` cancels the `I^{-3}` in `P`
exactly (`the_period_prefactor_cancels_the_inner_action_cube`), so `p^3 T = 2 pi Omega_0(D)(1 + r_T)` with
`||r_T||_{C^8} <= C p^4`; in the physical chart `p^3 T = 2 pi Omega_0(D_B)(1+x)^{3/2}(1 + r_T)`. Against
`2 pi Omega_0(t)` multiply by `(t/D)^{3/2} = I^3 c(t) = I_inf^{9/2}(1 + O(p^2 t))`: value `1 + O(p^2(d+eta))`,
`j`-derivative `O(p^2 d)`. So `T` has exactly the same three readings as `omega`.

**Frame and chart terms.** The shift `p^4 Theta` is the inner **mean** quadrupole, not the frame term.
Over one circuit `Delta psi - 2 pi = -Delta phi`, with `Delta phi = O(p^5)` at `C^0` (h22 lock) and `O(p^4)`
in `C^8` (N185-3 (e)). Its contribution to `T` is `slope(nu_sec) Delta phi <= p^5 d^{-1/2}` at an apocentric
section and `p^5 d^{3/2}` at a periapsis section, both below `p^4/d` (`r3-k3-twist-frame-term` sections 1, 2;
`the_frame_contribution_is_below_p4_over_d`). So the frame term adds no `p^3` and no `p^4` term inside the
band and does not affect the leading coefficient.

**Every `d`-dependent derivative.** `Theta(t,z)` is `C^8` in `(t,z)` with `d`-free norms (N185-3, N185-4,
CHG). In the centred chart `Theta(dj,z)` has `d`-free `C^8(j,z)` norm (`d_j = d d_t`, `d <= 1`). In the
physical chart `x = p^4 Theta(dj,z)/(d j kappa(j)) = (p^4/d)[Theta(dj,z)/(j kappa(j))]`, the bracket `C^8`
with `d`-free norm (`kappa` bounded below on `[1,6]`), so `||x||_{C^8(j,z)} <= C p^4/d`, each `j`-derivative
costing at most the `p^4/d` already present. Faa di Bruno gives `||(1+x)^{3/2} - 1||_{C^8(j,z)} <= C(M) p^4/d`
while `||x|| <= M`, i.e. `d >= C p^4`.

**Chart floor.** The expansion (7.1) as a small correction needs `d >= C p^4`. Below `d ~ p^4` the exact
factor is still `(1+x)^{3/2}`, but the `t_B` band is not a chart on the centred band
(`r3-k3-twist-band-recentering` section 4). The identity (7.1) holds for every `d`.

## 8. What is shown, what is read, and closure

* Shown (chemlean, exact, given the stated inputs): the shift identity (2.1); the dipole cancellation and
  quadrupole coefficient `nu`; the circular mean; `U` at the section; the exact identity (4.2);
  `2 rho sigma r = 1`; the band value; the exponent algebra (4.3) (the exponent `q0 - 1 = O(p^2)` also
  uses the CHART band relation); the refutation of the `O(p)` reading; the leading `Theta`; `Theta > 0`; the
  relative size (5.1) and comparability (5.2); the eccentric-anomaly factorisation (6.1); the clock
  integrand (6.2); the exact clock; the sharp W-power ledger (6.3) and the `W^{-1}` threshold; the exact
  factor and the squeeze; the attained coefficient (7.2); the period prefactor cancellation; the frame
  contribution below `p^4/d`; the value/derivative `eta`-separation of `c(t)`.
* Shown by hand (standard): H-LEG, H-MEAN, H-DPRIME, the `j`-vs-`t` bookkeeping of section 7, H-KEP and
  H-INT (the classical `int dE/(1-e cos E)^m`).
* Read, not rederived (named sorries): U-A, CHG, CHART, N185-3, N185-4. These are the five gaps this
  leaf names. Not independent, and not closed here: N185-3 reduces (in its own leaf) to U-A, CHART,
  RATES, KIN, FLOW, LOCK and FRAME-LON, where FRAME-LON is an unchecked hand step with no source;
  N185-4 reduces to U-A, CHART, IFT, FLOW. So the true set of unclosed sub-reads is larger than five,
  and interface (d) of N185-3 rests on FRAME-LON. The pole criterion is proved in section 6, given
  the reads for which corrections occur.

**Strict closure: no.** The exact shift, the leading `Theta`, the sharp pole threshold (F4) and the
settled error (F3) are unconditional algebra plus the hand joins; the exponent (F1) is algebra plus
the hand joins and the band relation of CHART. The remainder orders `O(p^3)`, the `C^8` norms free of
`d`, and every differentiated statement rest on the five reads. Under the
project rule (no join made only by reading) this is **proved-conditional**, not closed.

## 9. Findings and consequences for the parents

* **F1 (the `q0` exponent).** `Theta = (gamma/2) W0^3 (1 + O(p^2))` is correct and sharp. The
  `O(p)` reading in `r3-k3-twist-band-recentering` section 2 and in H-ROUND3 k3 is a valid non-sharp
  upper bound. Nothing else in the leaf changes.
* **F4 (the sharp pole threshold).** Obligation (1) of H-ROUND3 k3 is **reduced** here to the reads: the
  cost criterion is proved, and that no correction carries a negative power of `xi` is read from N185-3
  and N185-4, not rederived. The new content is the **exact** threshold and cost (integer `W`-powers):
  `W^{-1}` costs `(1+e^2/2)p^4/(1-e^2) >= p^4/(Cd)`, `W^{>=0}` costs `<= Cp^4`, `W^{>=1}` is negligible.
  So the centred `O(p^4)` with `d`-free constants is valid iff no `W^{-1}` appears — a precise, checkable
  criterion, not an estimate. Consequence: H64's use of the centred `j` (hence not taking the `d <= p^4`
  branch) is sound, given the reads.
* **F3 (the settled error).** The task's `O(p^4 + p^2 d)` is the exact `j`-derivative (hence `C^8`) error
  of the comparison with `Omega_0(t)`; the value carries an extra `eta p^2` (`O(p^4 + p^2(d+eta))`), and
  the `p^4/d` is the physical-chart relative shift. The centred `P(D(t))` and the physical `P(D_B)` are the
  `d`-free readings H64 uses. This is correction C1 of `r3-k3-twist-chart-split`, made exact.
* **What this gives the parents.** The physical-chart reading `O(p^4/d)` is sharp (attained coefficient
  `(3/2)nu p^4 W0^3/(1-e0^2)`); the centred `O(p^4)` (against `P(D(t))`) and the physical `O(p^4)` (against
  `P(D_B)`) are the `d`-free ones. **Re-basing obligation** (inherited, not discharged here): h41 (B),
  contract C0/REM_C8, the p0-ledger entries TWIST-ERR and (i)/(ii-b), and H64's width choice are written
  against the physical `t_B = D_B`, whose chart reaches the H6 band only for `d >= C p^4`. They must read
  the centred `D(t)` (or `P(D_B)`), not merely be relabelled; the line-by-line list is
  `r3-k3-twist-leaf-edit-list.md`. The dichotomy itself is now proved exact; the re-basing is text.

## 10. Checks run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-exact-shift-and-theta.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-exact-shift-and-theta.chem.py
```

Both print `not finished (28 theorems; resting 1 on sorry, 27 on assumptions)`. No theorem failed.
`--sorries` lists exactly the five reads U-A, CHG, CHART, N185-3, N185-4 (inside
`joins_of_the_remaining_steps`). `uv run ruff check` and `uv run ruff format --check` on the chem
file report the pre-existing style findings that every leaf `.chem.py` carries (E501, E741, SIM300,
I001); no finding was introduced by this repair. The full test suite and `--sorries` on
`general_theorem.chem.py` were not run; those belong to the final judge. No other file was edited.
No float was used; the Legendre sign was confirmed with a short symbolic check, and that check is
evidence only, not part of the proof.
