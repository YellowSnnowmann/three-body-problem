# r3-k3: the twist error is O(p^4) in the centred chart and O(p^4/d) in the physical chart

Lemma `r3-k3-twist-chart-split` (serves k3-twist, kind reduction). This is the answer to I2.
Checks: [r3-k3-twist-chart-split.chem.py](r3-k3-twist-chart-split.chem.py).

**Status: proved conditional on four readings of note 185** (N185-3, N185-4, U-A, CHG). These are
named sorries. The statement is true as posed, with two corrections (C1, C2 in section 1).

This pass goes further than the first one. The first pass rested on two more joins (S-osc, S-smooth).
Both are gone. The shift `D_B - D` is now an exact identity read off note 185 (1) (section 2), and
`Theta` is the mean quadrupole at the section, computed from note 95's `Psi` (section 3). The
scaled-secular shift `nu p^4 W0^3` comes out as a check, not as an input. The section at
opposition (`theta = pi`, `phi` near `pi`) is covered as well. The first pass left it out.

## Sources, and joins made by reading

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 4, (1) to (5). **Read** in this pass.
  Not rederived. (1) and the change bounds of section 2 are the named sorries U-A and CHG. (5) rests
  on N185-3 and N185-4.
* [Note 95](../notes/95-b-forced-pair.md) section 1: the definitions of `Psi`, `B`, `lambda = gamma/nu`.
  **Read.**
* [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2: `rho = gamma/(K nu)`, the frame
  `f, g, m`, `N = x f + y g`, `c = k.m = sigma p + O(p^2)`, `|b| = O(p^2)`, `p^2 Q = 1 + O(p^2)`.
  **Read.**
* [r2-g2-scaled-secular-d-powers](r2-g2-scaled-secular-d-powers.md) sections 4 and 5. **Read.**
  Used only as a cross-check (sections 3 and 5 below). Its 4.4 was "quoted from memory" there.
  Section 3 below derives that formula from note 95, so the check no longer leans on memory.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) lines 60 to 100.
  **Read.** It defines `t_B = -rho B/p^2` and states (C0) for the return time `T` at fixed `t_B`.
* [r2-g6c-h63-long-period-twist](r2-g6c-h63-long-period-twist.md) section 3. **Read.** It works at
  fixed centred `t` (through `e_f^2 = 1 - 2 q_f D(t)/(rho K)`).
* [r2-g2-p0-ledger-h41-h43](r2-g2-p0-ledger-h41-h43.md) lines 97 to 127. **Read.** It states the
  disagreement as the sorry TWIST-ERR.
* No paper is used. No float run is made.

Joins that no program checks:

* **N185-3, N185-4** (named sorries). Note 185 section 3 and (4), as written. They carry (a).
* **U-A** (named sorry). Note 185 (1): `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`,
  smooth after extracting `xi^3`, with derivatives on a smaller domain.
* **CHG** (named sorry). Note 185 section 2: the changes of `N, zeta, xi` between physical and
  transformed charts are `O(p^7 xi^4)`, `O(p^7 xi^4)`, `O(p^7 xi^5)`, with derivatives.
* **H-LEG (by hand, standard).** The Legendre expansion of `1/|Y + s q|` in `r/R`. It converges,
  since `r/R = O(p^2)`. The coefficients are checked in chemlean.
* **H-MEAN (by hand).** Over the inner mean longitude, the mean of `q q` is
  `(a^2/2)(1 - k k)` for a circle. The eccentric correction is even in `b`. A half-turn in the
  plane sends `b` to `-b` and leaves `q q` fixed, so the correction is `O(|b|^2) = O(p^4)`. The
  octupole `r^3 P3` is odd in `q`, so its circular mean is zero and its mean is `O(|b| p^8)`.
* **H-FDB (by hand).** `||x||_(C^8(j)) <= C p^4/d <= C M` gives
  `||(1+x)^(3/2) - 1||_(C^8) <= C(M) p^4/d`. This is Faa di Bruno.
* **H-DPRIME (by hand).** `D'(t) = 1 + O(p^2)` on the band, so `D'` lies in `[1/2, 2]`.

## 0. Notation

`F` is omitted in (a) and (b) except where said. `0 < p < p0`, `|E + 1/2| <= eta p^2`. The band is
`d <= t <= 6d`, and `j = t/d`. The section is near periapsis: `theta = 0` when `phi` is near 0,
`theta = pi` when `phi` is near `pi` (note 185 section 3). In both cases `x = cos theta = +-1`, so
`x^2 = 1`.

* `I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`, `D(t) = t (I + I_inf)/(2 I^2 I_inf^2)`. Here `I` is the
  transformed inner action, and `t` is the **centred** variable.
* `D_B = -rho B_phys/p^2`, with `B_phys = |V|^2/2 - K/R` in physical coordinates at the section point.
  The contract's `t_B` is `D_B` itself. Another choice is `t_B'` with `D(t_B') = D_B`. The two
  differ by the factor `t/D(t) = 1 + O(p^2 (d + eta))`.
* `Omega_0(s) = K (rho/(2 s))^(3/2)`. `P(D) = K I^-3 (rho/(2D))^(3/2)`.
* `q0 = p^2 H^2/K`, `xi = W/q0`, `W = 1 + e cos psi`, `psi = theta - phi`. `e0^2 = 1 - 2 q0 D/(rho K)`,
  `W0 = 1 + e0 cos psi`. `a = I^2` is the inner semimajor axis.
* Mass constants as in notes 95 and 183: `lambda = gamma/nu`, `rho K nu = gamma`.

## 1. The statement

**Theorem (given N185-3, N185-4, U-A, CHG).**

**(a) Centred chart.** At fixed `(t, z)`,

    p^3 omega = P(D(t)) (1 + r),     ||r||_(C^8(j, z)) <= C p^4,     C free of p and d.

This is note 185 (5). It is not rederived here. In terms of `Omega_0(t)`,

    P(D(t)) = c * Omega_0(t),    c = I^-3 (t/D)^(3/2) = I_inf^(3/2) (1 + p^2 t/(2 I_inf))^(-3/2)

is exact (`the_centred_twist_differs_from_omega_zero_by_an_exact_scalar`). So
`p^3 omega = Omega_0(t) (1 + O(p^4 + p^2 (d + eta)))` in `C^8`, free of `d`.

* **C1.** The task writes `O(p^4 + p^2 d)`. With `|E + 1/2| <= eta p^2`, though, the factor
  `I_inf^(3/2) = 1 + O(eta p^2)` is not `O(p^2 d)`. The task's form holds if `|E + 1/2| <= d p^2`
  (as in scaled-secular and the contract), or if `I_inf^(3/2)` is put into `Omega_0`.

**(b) Physical chart.** Exactly,

    D_B = D(t) + p^4 Theta(t, z; p),
    p^6 Theta = U + rho (B - B_phys) + F,                                      (Theta-exact)

and at the section

    Theta = gamma a^2 (2 - 3 c^2) W^3 / (4 q0^3) + O(p^3)
          = (gamma/2) W0^3 (1 + O(p^2)).                                       (Theta-lead)

The `O(p^2)` collects `a^2 = 1 + O(p^2)`, `c^2 = O(p^2)` and `q0 = 1 + O(p^2)`.
Also `W = W0 (1 + O(p^4 W0^2))` by note 185 (4). `Theta` is `C^8` in `(t, z)` with norms free of `d`.
In `j`, each derivative gains a factor `d`. Near periapsis `W0 >= 1`, so
`Theta >= gamma a^2/(4 q0^3) > 0` (`the_theta_is_bounded_below_near_periapsis`). So `Theta` is not
identically zero. At `phi = 0` it is about `4 gamma`.

Put `x = p^4 Theta/D`. Then exactly

    p^3 omega = P(D_B) (1 + x)^(3/2) (1 + r),
    1 + (3/2) x <= (1 + x)^(3/2) <= 1 + (3/2) x + (3/8) x^2,                    (squeeze)

(`the_ratio_of_the_twists_is_squeezed_by_three_halves_x`). Also

    x = nu a^2 (2 - 3 c^2) p^4 W^3 / (2 q0^2 (1 - e0^2)) = nu p^4 W0^3/(1 - e0^2) (1 + O(p^2))

(`theta_over_d_is_nu_w_cubed_over_q0_squared_one_minus_e0_squared`). Since `1 - e0^2 = 2 q0 D/(rho K)`
is comparable to `d`, `x` is comparable to `p^4/d`, from above and below. So at fixed `t_B`:

    p^3 omega = P(D_B) (1 + (3/2) x + O(x^2 + p^4)),
    leading relative term (3/2) nu p^4 W0^3/(1 - e^2), attained.

`P(D_B) = Omega_0(D_B) I^-3`, and `I^-3 = 1 + O(p^2 (d + eta))`. The term is attained against
`P(D_B)` once `d <= c0` for a fixed `c0`, since `x >= c p^4/d` and `|r| <= C p^4`. Against `Omega_0(D_B)`
for `omega` it also needs `p^4/d` to dominate `p^2 (d + eta)`. For the return time `T` the factor
`I^-3` drops out, as below.

* **C2.** The form `O(p^4/d)` needs `p^4/d <= M`. The exact factor is `(1 + x)^(3/2)`, which grows
  like `x^(3/2)` for large `x`. For `p^4 Theta > d/4` the two bands are not even comparable
  (section 4).

**(c) Return time.** `T = 2 pi I^3 omega` up to the `O(p^6 xi^3)` longitude-rate error of note 185
section 4 (by hand, read). So `p^3 T = 2 pi Omega_0(D_B) (1 + x)^(3/2) (1 + r_T)`, with `||r_T|| <= C p^4`.
With the contract's `t_B = D_B` there is no prefactor at all. Its (C0) term `p^4/d` is the `x` here.
So (C0)'s `p^4/d` is right, and it is attained. Note 185's `p^4` is right too, in the other chart.

**(d) Dictionary.**

| Chart | Error of `p^3 omega` against its main term | `p^4/d` attained? |
|---|---|---|
| centred `t` (note 185 (5), h63, scaled-secular 5) | `O(p^4)` against `P(D(t))`. Plus `p^2 (d + eta)` against `Omega_0(t)` | no |
| physical `t_B = D_B` (h41, contract C0, p0-ledger) | `(1 + x)^(3/2) - 1 + O(p^4)`, `x ~ p^4/d`, for `p^4 <= M d` | yes, `(3/2) nu p^4 W0^3/(1 - e^2)` |

The reason in one line: `D_B - D = p^4 Theta` is an **absolute** shift with `Theta` of order one
(`gamma/2` times `W0^3`). On a variable of size `d`, that is a relative shift of `p^4/d`. The twist
depends on the variable through `D^(-3/2)`, so its relative error moves by the same amount. The
centred chart absorbs the shift into `t`.

## 2. The exact shift (removes S-osc)

Note 185 section 1 defines `p^2 D = -1/(2 I^2) - E`. Note 185 (1) says
`E = -1/(2 I^2) + rho B + U + F` in the transformed chart. By definition `p^2 D_B = -rho B_phys`.
Subtract:

    p^2 (D_B - D) = U + F + rho (B - B_phys)

(`the_chart_shift_is_exactly_the_mean_quadrupole_plus_the_outer_change`). This is (Theta-exact).
It is eq (2) of note 185, with the error term written out.

The outer term is small. With `V = p zeta` and `R = 1/(p^2 xi)`, `B = p^2 (|zeta|^2/2 - K xi)`. So
`B_phys - B = p^2 (zeta.dz + |dz|^2/2 - K dx)` exactly
(`the_outer_energy_change_is_order_p_squared_times_the_displacements`, one component). By CHG,
`dz = O(p^7 xi^4)` and `dx = O(p^7 xi^5)`, so `rho (B - B_phys) = O(p^9 xi^4)`. After division by
`p^6` that is `O(p^3)`, with derivatives. `F/p^6` is exponentially small. So `Theta = U/p^6 + O(p^3)`.

The first pass needed S-osc: the physical `e_s` obeys `(1 - e_s^2) rho K = 2 q0 D_B`. It is not
needed now. It also holds, as the Kepler identity `e^2 = 1 + 2 B H^2/K^2` in physical
coordinates. The change of `H` is `O(p^6)` by CHG, so `q0` moves by `O(p^7)`.

## 3. Theta at order p^4: the mean quadrupole (removes S-smooth)

**Expansion of Psi.** Note 95 gives `Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R]`.
Expand `1/|Y + s q| = 1/R - s n/R^2 + s^2 r^2 P2/R^3 + s^3 r^3 P3/R^4 + ...`, with `n = N.q`.
With `alpha + beta = 1`, the monopole and dipole cancel. The quadrupole coefficient is `alpha beta = nu`,
and the octupole one is `nu (beta - alpha)` (`the_dipole_cancels_and_the_quadrupole_coefficient_is_nu`).
Since `lambda nu = gamma`,

    Psi = gamma r^2 P2(q.N/r)/R^3 + O(r^3/R^4).

**Mean over the inner longitude.** For the circle,
`<r^2 P2> = (3/2) <(q.N)^2> - a^2/2 = (a^2/4)(1 - 3 (k.N)^2)` (`the_circular_mean_of_the_quadrupole`).
The eccentric correction is `O(p^4)` and the octupole mean is `O(p^10 xi^4)` (H-MEAN).

**At the section.** `k.N = l x`, `x^2 = 1`, `l^2 = 1 - c^2`. So
`U = -<Psi> = gamma a^2 (2 - 3 c^2)/4 R^-3 (1 + O(p^4))`
(`at_the_section_minus_the_mean_quadrupole_is_gamma_a2_two_minus_three_c2_over_four`). With `R^-3 = p^6 xi^3`
and `xi = W/q0`, this gives (Theta-lead).

**Smoothness.** `Theta = W^3 u/q0^3 + O(p^3)`, where `u = gamma a^2 (2 - 3c^2)/4 (1 + O(p^4))` is the
smooth function of U-A with `xi^3` extracted. `W`, `q0` and `u` are smooth in the section data
`(t, z)`, with `t`-derivatives bounded through `t = 0`. That is N185-3 and N185-4, with (3) of
note 185. The `O(p^3)` part has bounded derivatives by CHG. So `Theta` is `C^8` in `(t, z)`, free of
`d`. A `j`-derivative is `d` times a `t`-derivative, so it gains a factor `d`. Then
`x = p^4 Theta/D` with `D = d j kappa(j)` (`kappa` smooth, near 1) has `||x||_(C^8(j,z)) <= C p^4/d`.
H-FDB then gives the `C^8` form of (b).

**Check against scaled-secular.** Put `U` into note 185 (3):
`e0^2 - e^2 = 2 q0 U/(rho K p^2) = (nu/2) a^2 (2 - 3 c^2) p^4 W^3/q0^2`
(`theta_leading_term_and_the_eccentricity_shift_of_scaled_secular`). At `a = 1`, `c = 0`, `q0 = 1` this is
`nu p^4 W^3`. That is the shift `e (e0 - e_start) = nu p^4 W0^3/2` of scaled-secular 4.3 and 4.4.
Its 4.4 was quoted from memory. It is now derived. Its Lemma A, which was chemlean-checked there, gives
the same number from note 183's rates. Two independent routes agree.

**Sign.** `U > 0` at the section. When the third body is on the inner orbit's axis, the averaged
quadrupole is repulsive relative to the monopole. So `D_B > D`, `t_B > t`, and the physical chart
sees the **smaller** twist `Omega_0(D_B) < Omega_0(D)`. The true twist exceeds `Omega_0(D_B)` by the
factor `(1 + x)^(3/2)`. This matches the sign of term A of scaled-secular E1.

## 4. The two bands

`D_B - D = p^4 Theta >= 0` and `D' in [1/2, 2]` (H-DPRIME). So for `t_B'` with `D(t_B') = D_B`,
`0 <= t_B' - t <= 2 p^4 Theta` (`the_chart_shift_in_t_is_comparable_to_the_shift_in_d`). If
`4 p^4 Theta_max <= d`, then:

* `d <= t_B' <= 6d` implies `d/2 <= t <= 6d`, and
* `d <= t <= 6d` implies `d <= t_B' <= 13d/2`

(`the_two_bands_nest_when_the_shift_is_at_most_half_d`). For `t_B = D_B` itself, add the factor
`D/t = 1 + O(p^2 (d + eta))`, which costs only a slight widening. The condition
`4 p^4 Theta_max <= d` has the same form as the contract's `4 C_B p^4 <= d`. I did not check
what its `C_B` is, so I do not identify the two. J-band of the
first pass is shown, under that condition. Below it, the physical band is not a chart on the
centred band.

## 5. Cross-check of the coefficient with scaled-secular E1

Multiply the relative term `(3/2) nu p^4 W0^3 u^-2` (`u^2 = 1 - e^2`) by `J_2 = 2 pi u^-3`. The result,
`3 pi nu p^4 W0^3 u^-5`, is term A of E1 (`the_attained_coefficient_is_the_derivative_of_the_secular_period`).
Scaled-secular E2 calls term A a chart artefact. This lemma says the same thing, in `t` instead of `e`.

## 6. Remarks, not used

* A third "physical" chart would use the physical inner action, `t_I = (I_phys - I_inf)/p^2`.
  Note 185 section 2 gives `I_phys - I = O(p^6 xi^3)`, so `t_I - t = O(p^4)` too. But that shift is
  the oscillating part of the generator, so it depends on the inner phase. In `t_I` the `p^4/d` error
  would oscillate with the inner longitude. Any leaf that reads `t` from physical data must say which
  physical quantity it uses. (By hand, from a reading of note 185 section 2. Nothing rests on it.)
* The contract writes `t_B = t' - e_E + O(p^2)` against the uncentred `t' = (I - 1)/p^2`. That `O(p^2)`
  is a different and larger shift. It is why note 185 insists on centring. It does not touch the
  `p^4` shift here.
* Not claimed: that the `O(p^4)` of (a) is sharp.

## 7. What is open

Only the four readings of note 185: N185-3, N185-4 (both reduced in their own r3 leaves), U-A, CHG.
U-A is the same join as J2 of [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md).
Everything else is exact algebra (chemlean) or a hand join of standard analysis (H-LEG, H-MEAN,
H-FDB, H-DPRIME).

## 8. Checks run

`uv run chemlean three_bodies/leaves/r3-k3-twist-chart-split.chem.py` prints "not finished
(14 theorems; resting 1 on sorry, 13 on assumptions)". `--sorries` lists exactly N185-3, N185-4,
U-A and CHG. No test suite or ruff was run. No float run was made.
