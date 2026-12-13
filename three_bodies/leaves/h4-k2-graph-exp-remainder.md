# h4-k2-graph-exp-remainder. E1 with the corrected tide, the chart question settled, and the section interface made precise

Round 4 leaf, kind new-math. It attacks **E1** of
[r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md), the
exponential rate the whole k2-graph route turns on. Program:
[h4-k2-graph-exp-remainder.chem.py](h4-k2-graph-exp-remainder.chem.py) (34 theorems; `--sorries`
lists CHART, AVG, IC, E2, E3).

**Status: proved-conditional; strict closure is false.** E1 = `CH-lambda + AVG + one scalar
check`. This version makes four changes over the previous one, one of them a correction:

1. **The tide form is corrected (section 5).** The inner tide is
   `calF(N,w) = G(N - alpha w) - G(N + beta_m w)`, `G(x) = x/|x|^3`, so its denominator is the
   **bilinear norm** `|N -+ c w|^3`, not the scalar factor `(1 -+ alpha w)^-3` the previous
   version (and the parallel [lambda-tube](h4-k2-graph-lambda-tube.md)) carried. The scalar form
   would need `w` parallel to `N`. The conclusion survives — and is now proved rather than
   assumed — because `1 -+ 2 c (N.w) + c^2 (w.w) >= 1 - 3|c||w| - |c|^2|w|^2 >= 3/16` on the tube
   (the Hermitian norm of `N` is at most `3/2` there, so `|N.w| <= (3/2)|w|`). **The tide
   poles sit at `|w| ~ 1`, far outside the tube `|w| <= 1/4`.**
2. **The `u = 0` set is inside the polydisc in the deep range, and the previous "winding-absent"
   argument is sharpened (section 5).** `1 - e` is of order `p^2 d`, so for `d` below a mass-only
   threshold (which contains the whole target range `d = exp(-a/p^3)`), `u = 1 + e cos(theta - phi)`
   has a zero at `theta - phi = pi -+ i arccosh(1/e)` with `arccosh(1/e) <= sigma0`: the polydisc of
   radius `sigma0` in `theta` **contains** a zero of `u`. So the parallel leaf's worry is real in
   that sense; the reason the polydisc is nevertheless available is *not* that `u` has no zero,
   it is that `u` enters `f`, `X_x`, `delta_l` only in **nonnegative** powers (`f` is quadratic in
   `u`; `clock R^-2 = 1/H`; the Kepler part of the bias rate cancels). `R = H^2/(K u)` is never
   needed.
3. **The chart question is settled (section 3).** E1's "normal-form chart" is the **output** of
   the lambda-clock averaging (AVG); its **input** is the explicit chart of h41. The normal-form
   chart of note 183 (S4a) is only the difference between the explicit and the normal-form charts,
   and enters **E3 alone**. So the frame and row blocks do **not** rest on S4a. This answers the
   independent reader's objection that the frame block was proved "for the explicit chart" while
   E1 is posed "in the normal-form chart": the two are the same chart (the averaging output), and
   S4a is a separate comparison.
4. **The section interface IC is made precise (section 7).** Note 184 section 3 (read) gives the
   section coordinates as `(lambda, t, (u1, u2, phi, v))`: **five** slow coordinates with `t` the
   band coordinate. The leaves' `x` has **eight** slow components
   `(theta, t, a, kappa, eta, c, phi, v)`, of which `a = a(t)`, `kappa = p^2 u1`, `eta = p^2 u2`
   are dependent. So the "polydisc `U_{sigma0,tau0}(X)`" is a formal object over an
   over-parametrised space. **This is the substantive residual**, stated as a named `sorry`; it
   does **not** change the rate, because the scalar check holds for every `m >= 1`.

No step of E1 is unconditional. `AVG` is a standard-but-unchecked lemma, `CHART` is the explicit
chart read from h41, and `IC` is the interface above. So E1 is `proved-conditional`, not `proved`.
A one-line obstruction the parent owes is also flagged: `IFACE-TB` (section 9), the physical-chart
vs centred-chart band.

## Sources, and whether they were read

| Source | Status |
|---|---|
| [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md) | **read in full.** E1, E2, E3; the target `\|e\|_C5 <= Cs p^-5 exp(-(b0-a)/p^3)` |
| [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) | **read in full.** CH-lambda (section 2); the lambda-clock factorisation; the cofactor recursion; the `1/u^2` pole and its cancellation; section 7 (the `d^k` width failure) |
| [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md) | **read in full.** `F(N,w) = G(N-alpha w)-G(N+beta w)`, `Theta`; `1/R = K u/H^2`; `1-e^2 = -2BH^2/K^2`; the three kinds of x-row; the hand half-strip `e^2 >= 5/12` |
| [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) sec 0, 1 | **read.** The explicit chart `(lambda, t_B, z)` has mass-only `C^8` norm; the normal-form chart differs by a near-identity map with `C^9` error, "part of S4a" |
| [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) | **read in full.** The star-shaped tube; the closed frame reconstruction (3.2); the tide form (2.1)-(2.2) (scalar, **corrected here**); `EXT`, `IC` |
| [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md) | **read in full.** Its polydisc-in-`t` argument, the exact `1/R = K u/H^2`, the section-7 `R^-2` bundle, and (7.1) the correction of the scalar tide form |
| [h4-k3-twist-parent-rebasing](h4-k3-twist-parent-rebasing.md) sec 0-2, 8 | **read.** The centred chart `t` (note 185) and the physical chart `t_B`; `D_B = D(t) + p^4 Theta`; the physical chart needs `d >= C p^4`, the centred chart works for all `d` |
| [CORE-H-k2-graph](CORE-H-k2-graph.md), [H-CLOSURE](H-CLOSURE.md) | **read.** The core obligation; the four failing k2 programs; blocker 2 (CH-lambda) |
| note [184](../notes/184-b-polar-band.md) sec 1-3 | **read in part** (lines 40-227). The band; the section coordinates `(lambda, t, (u1,u2,phi,v))`; `e(t) = sqrt(1-2t/(rho K))`; the section return `(lambda,t,z) -> (lambda+omega, t, Z)` |
| note [95](../notes/95-b-forced-pair.md), note [183](../notes/183-b-polar-torque.md) | **not read directly** (quoted via the leaves above). Nothing rests on them beyond the named joins |
| note [185](../notes/185-b-shrinking-band.md), note [52](../notes/52-b-averaging.md) | **not read** (read via [h4-k3-twist-parent-rebasing](h4-k3-twist-parent-rebasing.md), which reads them). Nothing new rests on them |
| Neishtadt 1984, Arnold-Kozlov-Neishtadt | **not read.** Nothing here rests on them |

## Joins made only by reading

- **J1.** The exact chi-clock field, `(R^2/H)P = (1/H)F(N,w)`, `(R^2/H)Theta = (1/H)Theta(N,w)`,
  `1/R = Ku/H^2`, `1-e^2 = -2BH^2/K^2`, and the kind-1/2/3 classification of the x-rows
  (arc-field sec 0,2,4). This is the row shape, `CH_rates`.
- **J2.** The explicit chart `(lambda, t_B, z)`, its mass-only `C^8` norm, `|L| = rho sqrt(K)/p`,
  `H >= sqrt(K)/(2p)`, the frame, the slice, the eccentric longitude, `dtheta/dchi = 1 - Omega`
  (h41 sec 2, 3; contract sec 1).
- **J3.** The lambda-clock factorisation and `f`, `Ghat` (joint-regime sec 4).
- **J4.** The analytic steps of AVG (one-frequency sec 3 to 5). Read, not machine checked.
- **J5.** The Kepler element map is holomorphic through `e_in = 0` and singular only at collision
  (h41 sec 2, lambda-tube sec 1; the contraction is reproved here).
- **J6.** The exponent `17/2` of E3 (exp-small-drift J-units, J-loss).
- **J7.** `H^2 p^2 <= 4K` on the tube (from `H <= 2 sqrt(K)/p`); used in section 6.
- **J8.** `-q x s / r^3 = (q/r)'` for `s = q x v` follows from the component identity
  `q x (q x v) = q(q.v) - |q|^2 v` (checked) and `d/dt(q/r) = v/r - q(q.v)/r^3` (standard).
- **J9.** Note 184 sec 3: the section coordinates `(lambda, t, (u1, u2, phi, v))` and the section
  return `(lambda,t,z) -> (lambda+omega, t, Z)`. This is the dimension input of IC.
- **J10.** The **quantitative** row bounds `|X_x| <= 11/10` and `|delta_l/n(a)| <= 1/10`
  (equivalently `Re(1 + f g1) >= 9/10`) on the tube, **read** as the mass-only tame bounds of
  arc-field sec 2 to 4 and joint-regime sec 4, with the constants widened to `11/10` and `1/10`.
  They are **not** re-derived in this leaf; the assembly (section 8) uses them to get
  `|Ghat| <= 11/9 < 2`, and that division is now machine-checked (`ghat_is_bounded_by_two`).
- **J11.** That `(O)`, `(K)`, `(F)`, `(W)` and `CHART` **exhaust the inputs of `X_x`** (section 8)
  is a **reading** of the arc-field kind-1/2/3 classification (J1), not a machine check: every row
  is one of the fields proved or read in sections 4 to 6.

## 1. E1, restated

Notation of the sibling leaves. `y = p^-3`, `m = dim x`, `delta = M/sigma0` with `M = C_M p^3`
the size of the slow field and `sigma0` the mass-only half-width of the tube in `x`.

> **E1.** Assume CH-lambda (section 3). Then there are `c > 0`, `C > 0` and `p1 > 0`, all free of
> `d`, with: for every `d` in `(0, d0]` and `0 < p < p1`, after `n = floor(c/p^3)` Newton steps the
> slow-field remainder in the lambda clock is `|R| <= C p^3 exp(-c0/p^3)` on a tube of mass-only
> width, with `c0 = 3 sigma0/(6400 (m+1) C_M)` free of `d`.

The "equivalently" of the task is the same statement: the contraction rate `b0` of the cofactor
recursion is free of `d`.

## 2. The reduction: E1 = CH-lambda + AVG + one scalar check

This is nf-chart sec 3 to 5, re-derived so the hypotheses are explicit. **The field.** By J3, in
the lambda clock the field is `lambda' = 1`, `x' = f(Fhat_0 + P_0)`, `Fhat_0 = <Ghat>`,
`P_0 = Ghat - <Ghat>`. One Newton step of AVG maps `(Fhat_j, P_j)` to `(Fhat_j + <E_j>, P_{j+1})`
with `|P_{j+1}| <= Theta_step |P_j|`; the f-module keeps the factor `f` in every piece (nf-chart
sec 4, J3). **The scalar check.** `Theta_step <= 200(m+1)x` for **every** `m >= 1` at
`x = 1/(6400(m+1))` (section 8; the program checks it for all `m` and exactly for `m <= 3000`).
**The choice of `n`.** `n = floor(c/p^3)`, `c = sigma0/(6400(m+1)C_M)`, gives `Theta <= 1/32`, so
`|P_n| <= 2 g0 Theta^n`, `|Rhat_n| <= 2 g0 Theta^n`. **The exponent.** `32^(-n) <= e^(-3n)`
(`e^3 < 2.72^3 < 32`) and `n >= c/p^3 - 1`, so `e^(-3n) <= e^3 exp(-3c/p^3)`. Hence
`|R| <= 2 C_f g0 e^3 p^3 exp(-b0/p^3)`, `b0 = 3c = 3 sigma0/(6400(m+1)C_M)`. Both `C = 2C_f g0 e^3`
and `b0` are mass-only (`b0_equals_three_c_is_free_of_d`). This is E1. **What is used:** CH-lambda
and the three analytic steps of AVG. Everything else in the reduction is shown.

The scalar check is uniform in `m`, so the section-interface question of section 7 (`m = 5`, `8`,
or the formal `8`) does **not** touch this step. That is the reason the interface is a statement
about the domain, not about the rate.

## 3. CH-lambda, and the chart question

**CH-lambda** (nf-chart sec 2): on a complex tube `U = U_{sigma0, tau0}(X)` around the real band
`X`, with `sigma0, tau0, C_f` mass-only, for **every** `d` in `(0, d0]`, the functions
`f = K^2 u^2/(H^3 n(a))` and `Ghat = X_x/(1 + f g1)` are holomorphic, real on the real set,
`2 pi`-periodic in `lambda`, `f` independent of `lambda`, and `|f| <= C_f p^3`, `|Ghat| <= g0 := 2`.

**The chart question (settled).** The independent reader objected that E1 is posed "in the
normal-form chart of the lambda clock" while the frame block was proved "for the explicit chart
`(lambda, t_B, z)`", so the two might differ by S4a. They do not. Read the definition of E1
([exp-small-drift](r3-k2-graph-exp-small-drift-in-nf-chart.md) sec 2): the chart named there is
the one in which `lambda' = 1` and the remainder is `Rhat_n`, i.e. the **output of the averaging**;
the source is "r2-g2 section 4, given CH and AVG". So the chart of E1 is the averaging output,
built by AVG from the field on `U`. The field on `U` is the exact reduced field in the **explicit
chart** (the parent's coordinates, J2). The normal-form chart of note 183 — the one whose
near-identity difference from the explicit chart is S4a — is not used in E1; it is used in E3,
which *compares* the real return map to the normal return map. So:

- E1's chart = AVG output over the explicit chart. **S4a is not an input to E1.**
- The frame and row blocks of sections 4-5 are statements about the field in the explicit chart,
  which is exactly what CH-lambda (the input of AVG) needs.

This removes the reader's "under the normal-form reading, (F) needs S4a" objection: under that
reading the object named is the averaging output, and S4a is E3's business.

## 4. The frame block (F), proved

**Statement.** On the polydisc of mass-only radius `sigma0` around each real band point, the map
`(lambda, theta, t, z) -> (s, h, H, (k, m, c, l, f, g))` is holomorphic, real on the band, with
mass-only bounds, and does not degenerate: `|s| >= 1/2`, `l >= sqrt(3/8)`, `|L| = rho sqrt(K)/p`,
`H in [sqrt(K)/(4p), 2 sqrt(K)/p]`.

**Proof.** Write `s = |s| k` and `h = H m`, so `|s| = sqrt(a(1 - e_in^2))`,
`e_in^2 = kappa^2 + eta^2`, and `H = (S - C)/rho`, `S = sqrt(C^2 + |L|^2 - 1)`, `C = sigma p + p^2 v`,
`|L| = rho sqrt(K)/p` (J1, J2; lambda-tube sec 0, 3).

1. **The frame is the closed reconstruction.** With `nL = L/|L|` fixed, `g0` a fixed unit vector
   perpendicular to `nL`, `j = nL x g0`, put `mu = (|s| c + rho H)/|L|`,
   `m = mu nL + (|s| l/|L|) j`, `k = (|L| nL - rho H m)/|s|`, `l = sqrt(1 - c^2)`,
   `f = (k - c m)/l`, `i = (m - c k)/l`, `g = m x f = g0` (lambda-tube (3.2), J2). These are
   explicit algebraic functions of `(|s|, H, c)`.
2. **They are the frame.** The spin triangle `|L|^2 = |s|^2 + rho^2 H^2 + 2 rho |s| H c` gives
   `|m| = 1`, `|k| = 1`, `k.m = c`, and `|s| k + rho H m = L`
   (`the_frame_polynomial_identity`, `the_reconstructed_normal_is_a_unit_vector`,
   `the_reconstructed_inner_direction_is_a_unit_vector`, `the_reconstructed_inclination_is_c`).
3. **The denominators are mass-only.** `|s| >= 1/2`, `l^2 = 1 - c^2 >= 3/8` (on the tube
   `|c| <= 3/4 + sigma0 <= 19/25`), `|L| = rho sqrt(K)/p`, and `H in [sqrt(K)/(4p), 2 sqrt(K)/p]`
   (from `H = (|L|^2 - 1)/(rho(S + C))`) (`the_frame_denominators_are_mass_only`).
4. **`N(theta)` and `V(theta)` have no `1/(1-e)`.** `N = cos theta f + sin theta g` and
   `V = (K/H)(e sin(theta - phi) N + u N_perp)` are polynomials in the trig of `(theta, phi)` and
   in `e`. The chart inverse has a `1/(1-e)` Jacobian (r3-k1 counterexample C), but that is the
   **inverse** direction; here `V, N` depend on `u`, never on `1/(1-e)`.
5. **`e` is holomorphic.** `e^2 = 1 - c t` with `c = 2H^2p^2/(rho K^2)` and `|c t| <= 1/32`
   (section 6.1, the same `sigma0 = min(1/100, rho K/512)` there), so `Re(e^2) >= 31/32 > 0` and
   the principal root `e` is holomorphic on the whole polydisc
   (`the_root_argument_stays_in_the_right_half_plane`).

So the frame and `H` are holomorphic with mass-only bounds. This is (F), proved, with the explicit
chart (J2) as the only input. **QED.**

## 5. The row block (W), and the winding question, with the correct tide

**Statement (W).** Each slow row `X_x` is `(1/H)` times a bounded holomorphic function, and
`delta_l` is `R^-2` times a bounded holomorphic function (hence `Ghat = X_x/(1 + delta_l/n(a))` is
bounded). No term carries `1/u`, and no tide term has a pole in the tube.

**Proof.**

1. **The clock collapse.** `clock := R^2/H = H^3/(K^2 u^2)`. Every tide term of the physical field
   carries an `R^-2`, so `clock R^-2 = 1/H`, a bounded holomorphic factor
   (`the_clock_collapses_against_the_inverse_square`).
2. **`w` is linear in `u`, and `R^-2` is a polynomial in `u`.** `1/R = K u/H^2` exactly, so
   `w = q/R = q K u/H^2` and `R^-2 = K^2 u^2/H^4` are polynomials in `u`
   (`the_separation_ratio_is_linear_in_u`, `the_reciprocal_radius_squared_is_a_polynomial_in_u`).
   No negative or fractional power of `u` appears.
3. **The tide is the correct bilinear form, and its denominators are far from the tube.** With
   `N = Y/R`, `w = q/R` and `G(x) = x/|x|^3`,
   `G(N -+ c w)` has denominator `(N -+ c w).(N -+ c w) = 1 -+ 2 c (N.w) + c^2 (w.w)`
   (`the_tide_denominator_is_the_bilinear_norm_not_a_scalar_factor`). On the tube the **Hermitian**
   norm of `N` is at most `3/2` (arc-field section 3, `|Im theta| <= 1/4`), so `|N.w| <= (3/2)|w|`
   — NOT `|N.w| <= |w|`, which is the real-set specialisation `|N| = 1` only. With `|c| <= 1` and
   `|w| <= 1/4` the bracket is, in modulus,
   `>= 1 - 2|c||N.w| - |c|^2|w|^2 >= 1 - 3|c||w| - |c|^2|w|^2 >= 3/16`
   (`the_tide_denominators_are_bounded_below`). (On the real set it sharpens to `1 - 2|c||w| >= 1/2`;
   the complex transport costs the Hermitian factor `3/2`.) So
   `calF(N,w) = G(N-alpha w) - G(N+beta_m w)` is holomorphic with denominator `>= (3/16)^{3/2}`, and
   being `= 0` at `w = 0`, it is `O(w) = O(u)` (`the_tide_vanishes_with_u`). **The tide poles are
   at `|w| ~ 1`, far outside the tube.** The previous version's scalar form `(1 -+ alpha w)^-3`
   would put the poles at `|w| ~ 1/alpha`, also outside; the **form** was wrong (it would need `w`
   parallel to `N`), the conclusion is right, and it is now proved rather than assumed.
4. **The rows.** `X_theta = 1 - clock g.(df/dt)`, and `df/dt` is a frame combination of `k', m'`
   with `s' = gamma q x R^-2 calF`, `h' = -s'/rho`, `|k'| <= |s'|/|s|`, `|m'| <= |h'|/H`
   (h41 sec 3). With steps 1-2, `clock g.(df/dt) = (1/H)` times a bounded holomorphic factor times
   `calF`. Likewise `X_t = (K/p^2) V.Theta/H`, `X_a = 2 a^2 gamma v.calF/H`, and `X_kappa, X_eta,
   X_c, X_phi, X_v` are each `(1/H)` times a bounded holomorphic factor times `calF` or `Theta`
   (arc-field sec 2, 4; lambda-tube sec 5). The one term with no tide factor is the `dot N` part
   of `dot A`, `clock(-dot N) = -(h x N)/H`, bounded since the frame vectors are unit. So each row
   is `(1/H)` times a holomorphic function, `|X_x| <= 11/10`, `|delta_l/n(a)| <= 1/10` (**J10**,
   the quantitative row bounds read from the field, not re-derived here).
5. **The Kepler parts of the apse rates cancel.** `b = q' x s - q/|q|` is the inner eccentricity
   vector, constant on a Kepler arc: `(q' x s)' = (q/|q|)'`, so the Kepler part of `dot b` is `0`
   (`the_kepler_part_of_the_eccentricity_rate_cancels`). Without it the naive term would carry a
   `1/u`. So `X_kappa, X_eta` are pure tide, `(1/H)` times a bounded factor times `calF`.

**The winding question, sharpened.** `1 - e^2 = 2 t H^2 p^2/(rho K^2)` and `t` is of order `d`, so
`1 - e` is of order `p^2 d` (precisely `1 - e <= 32 d/(rho K)`). The zero of `u` at
`cos(theta - phi) = -1/e`, i.e. `theta - phi = pi -+ i arccosh(1/e)`, has `arccosh(1/e) <= sigma0`
once `1 - e <= sigma0^2/4` (`u_vanishes_inside_the_theta_polydisc`), which holds for all
`d <= sigma0^2 rho K/128` — in particular the whole deep target range `d = exp(-a/p^3)`. So
**`u` does vanish inside the polydisc in that range** — the parallel leaf's worry was real in that
sense. The polydisc is nevertheless available, because `u` enters `f`, `X_x`, `delta_l` only in
nonnegative powers: `f` is quadratic in `u`, `w` and `R^-2` are polynomials in `u`, and
`clock R^-2 = 1/H`. So `f, X_x, delta_l` are **single-valued holomorphic** on the full polydisc,
and the sibling lambda-tube's **EXT** ("`u` winds, `R = H^2/(Ku)` cannot be continued") is vacuous:
`R` is never needed; only `clock R^-2 = 1/H` and the tides in `w`, both holomorphic. **QED.**

## 6. The outer block (O) and the inner block (K)

**6.1 (O).** On the band `d/4 <= t <= 8d`, with `sigma0 = min(1/100, rho K/512)` and
`8 d <= sigma0`: the polydisc reaches `|t| <= 2 sigma0`, and `1 - e^2 = 2 t H^2 p^2/(rho K^2)` with
`|H^2 p^2| <= 4K` (J7) gives `|1 - e^2| <= 16 sigma0/(rho K) <= 1/32`
(`the_outer_tube_is_within_twice_sigma0`, `one_minus_e_squared_is_at_most_one_32nd`). So
`Re(e^2) >= 31/32 > 0`, `e` is holomorphic with `|e| <= 17/16`; `u = 1 + e cos(theta-phi)` has
`|u| <= 21/10` (`u_is_at_most_twenty_one_tenths`); `f = K^2 u^2/(H^3 n(a))` is holomorphic with
`|f| <= 600 sqrt(K) p^3 = C_f p^3` (`f_is_at_most_600_sqrt_K_p_cubed`). The branch point of `e` is
at `t = rho K/2`, mass-only distance. The polydisc reaches `Re t < 0` when `d < sigma0`; there
`e^2 > 1`, but `Re(e^2) > 0` still, so `e` stays holomorphic (the hyperbolic side).

**6.2 (K).** On a mass-only phase polydisc the eccentric longitude `F` solves
`lambda = F - kappa sin F + eta cos F`, a contraction with constant `e_in = |b| <= 1/4 < 1`
(`the_inner_eccentricity_gives_a_kepler_contraction`), so `F`, and with it `q, q'`, is holomorphic
on a mass-only strip; the inner separation stays `>= 1/4`
(`the_inner_collision_stays_at_mass_only_distance`), so the element map `(q, q') -> (a, kappa,
eta)` and `DPhi_in` are holomorphic with mass-only bounds (J5).

## 7. The section interface (IC), made precise

Note 184 section 3 (read) says: "Coordinates on the section are `lambda` (inner mean longitude in
turns), `t`, `z = (u1, u2, phi, v)`", after fixing `E`, `L` and quotienting by rotations about
`L`. That is **five** slow coordinates `(t, u1, u2, phi, v)` with `t` the band coordinate. The
leaves' `x` has **eight** slow components `(theta, t, a, kappa, eta, c, phi, v)`, of which
`a = a(t)` (from `I = I_inf + p^2 t`), `kappa = p^2 u1`, `eta = p^2 u2` (from
`b = p^2(u1 i + u2 g)`) are three dependent directions (`the_section_loses_three_dependent_directions`,
`8 - 3 = 5`). So the tube `U_{sigma0, tau0}(X)` is a **formal polydisc over an over-parametrised
space**, not a polydisc in independent coordinates, and Cauchy in its eight directions is not
literally available.

Two honest readings, which the `sorry` IC names:

- If the phase variables are the **explicit chart** (the reading of section 3), then CH-lambda is a
  statement about the explicit chart functions, and it must be pulled back to the genuine section
  coordinates `(t, u1, u2, phi, v)` before AVG is applied. Since the chart functions are analytic
  and the relations `a = a(t)`, `kappa = p^2 u1`, `eta = p^2 u2` are exact, the pulled-back field
  is holomorphic wherever the chart is, on a neighbourhood of the real band **inside** the
  six-dimensional complexified section; the "polydisc of radius sigma0 in every variable" should be
  read as that neighbourhood.
- If instead the phase variables are the normal-form coordinates of note 183, expressing the
  physical frame needs the near-identity change, which is S4a.

The rate is untouched by this: the scalar check of section 8 holds for **every** `m >= 1`, so
`m = 5` (the section), `m = 8` (the leaves' `x`), and any formal value all give `Theta <= 1/32`.
What the interface changes is the **domain** on which CH-lambda holds, not the exponential rate.

## 8. Assembly, given the chart and the interface

Assume (O), (K), (F), (W), the chart-identity CHART (section 9) and the interface reading of
section 7, with the exhaustiveness of the input split a reading (J11). `X_x` is the explicit
reduced field, a finite sum of `(1/H)` times bounded holomorphic
factors (section 5), so it is holomorphic and mass-bounded on the (section) tube. `f` is
holomorphic (6.1). `1 + f g1 = 1 + delta_l/n(a)` has real part `>= 9/10` (section 5, step 4, J10),
so `Ghat = X_x/(1 + f g1)` is holomorphic with `|Ghat| <= (11/10)/(9/10) = 11/9 < 2`
(`ghat_is_bounded_by_two`, exact arithmetic on the read constants of J10). Reality on the
real set and `2 pi`-periodicity in `lambda` are inherited from the explicit field (J1). Hence
CH-lambda. E1 follows from CH-lambda + AVG by section 2.

## 9. What is missing

**Named `sorry` (listed by `--sorries`):**

- **CHART.** The explicit chart read: the chart functions are the explicit rational functions of
  h41 section 2 (mass-only `C^8` norm, contract section 1), and the field in those coordinates is
  their chain-rule derivative along the flow. The frame (section 4), the row shape (section 5, with
  the corrected tide form), and the outer/Kepler blocks (section 6) are **proved here**; what is
  read is that the chart functions are these explicit functions. S4a is not used.
- **AVG.** The analytic steps of the one-Newton-step lemma (one-frequency sec 3 to 5; J4).
- **IC.** The section interface of section 7.
- **E2.** No `j`-drift in the normal form (NF-ham or J-flux). Open; needed by the parent, not by E1.
- **E3.** The `C^5` comparison of the real and normal return maps, with power loss only. This is the
  **only** place S4a is needed (the cmp, not the field). Needs MOD-est and CMP-k.

**A parent-level interface, `IFACE-TB` (not a `sorry` of this leaf, since E1 does not use it).**
CH-lambda as written uses the physical chart `t = t_B = -rho B_phys/p^2` with band `[d/4, 8d]`.
[h4-k3-twist-parent-rebasing](h4-k3-twist-parent-rebasing.md) (read) shows the physical chart's
bound-orbit step needs `d >= C0 p^4`, while H6/H64 use the **centred** chart of note 185, which
covers all `d`; the two bands differ by the mass-only factor `I_inf^{-3}` and the exact
`D_B = D(t) + p^4 Theta`. So the parent must reconcile CH-lambda's band with the H6/H64 band
(the same reconciliation the k3 leaf owes and has not applied, `PARENT-WRITE`). E1 itself is a
statement on whatever band `X` the parent supplies; the point recorded here is that the two
leaves' bands must be identified before E1 is wired to H6.

**Read, not shown:** J1 to J11. **Not claimed:** that E1 is unconditional; that CH-lambda is
unconditional; that `200`, `6400`, `1/32`, `600` are sharp; that the (O)+(K)+(F)+(W) split is
forced. **Shown here:** (F) (section 4), (W) with the corrected tide and the sharpened winding
argument (section 5), (O) and (K) (section 6), the section dimension (section 7), the exponent
arithmetic and the scalar check (sections 2, 8), all scalar-checked by the program.

## 10. Run

    uv run chemlean three_bodies/leaves/h4-k2-graph-exp-remainder.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-exp-remainder.chem.py

The first prints the summary line and "not finished (34 theorems; resting 1 on sorry, 28 on
assumptions)", exit 0. The second lists the five named sorries: CHART, AVG, IC, E2, E3. No float
literal occurs in code; exact `Fraction` arithmetic only. `ruff check` and `ruff format --check`
pass on this file. No test suite and no full-repo check were run, as instructed (they belong to
the final judge). Nothing was committed.
