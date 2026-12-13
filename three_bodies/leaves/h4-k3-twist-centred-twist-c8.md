# h4-k3-twist-centred-twist-c8: the pivot, the averaging step, and the centred C^8 twist and return time

Lemma `h4-k3-twist-centred-twist-c8`. Serves core `k3-twist` (kind: new-math).
Checks: [h4-k3-twist-centred-twist-c8.chem.py](h4-k3-twist-centred-twist-c8.chem.py)
(53 theorems; 2 rest on a named `sorry`, 30 on stated assumptions; no theorem is false).

**Status: proved-conditional (`strict_closed = false`).** This pass attacks the lemma itself and
*moves most of the former reads into the proof*: `KEP-period` and `G6` are fully proved, and
`AVG-52`'s key identities (homological equation, displacement estimate, halving) are proved, leaving
only its classical circle-action input read. Two named sorries remain, down from four.

1. **The averaging step is shown, not read.** Note 52's section-2 construction rested on a read
   (`AVG-52`). Here the **homological identity** `{chi, H_Kep} = D - A D` is proved by one
   integration by parts (section 5): with `chi = (1/omega) mean((s-pi) D o g_s)` the kernel
   `(s-pi)` makes the boundary term exactly `D` and the bulk term `-A D`. The **displacement
   estimate** `||P_v G - G|| <= (K/delta)||chi|| m(G)` is shown by Cauchy on the tube margin
   `delta`, and the **halving** `mu r/delta <= r/2` by the arithmetic of note 52 section 3. What
   remains read in `AVG-52` is only the classical fact that the inner Kepler flow is a `2 pi`
   circle action with bounded `1/omega` (action-angle variables) and note 52 section 3's step
   identity.
2. **KEP-mean is proved, not quoted.** The frozen Kepler mean `mean(1/W_f^2) = (1-e_f^2)^{-3/2}`
   was the former `KEP-period` read. Here it is proved (section 10) from the classical
   true/eccentric-anomaly substitution: `W_f^{-2} dpsi/dE = (1-e_f cos E)/(1-e_f^2)^{3/2}`, and
   the cosine integrates to zero over the period. The exact-derivative reduction is kept as an
   independent cross-check.
3. **G6 is proved, not quoted.** Restoring `F` changes the circuit map by a Gronwall comparison
   over one bounded circuit (section 11). The only read left is `F`'s exponential smallness
   itself (note 185 (1)), not the comparison.

The named `sorry` fall from four to two: `SIZE-ROWS` (the `p`-powers of the note-185 rate table)
and `AVG-52` (the classical circle action and the step identity). This is **not** strict closure:
`sorry` steps remain, note 183's definitions and note 185's rate table are read, and no second
agent has checked the whole argument.

**What is wrong in the task as posed (shown, not bent).** The literal form
`p^3 T = 2 pi (K/I^3)(rho/(2 D(t)))^{3/2}(1 + R)` is **false for the return time `T`**: `T` and
the turns `omega` differ by the factor `I^3` (`T = 2 pi I^3 omega`, section 7), so `I^3` cancels.
The correct form is (CS1); the prefactor `K/I^3` is right for the turns `omega` (CS1').

## Sources, and read/quoted status

Read in this pass (**not** rederived unless said).

* [Note 52](../notes/52-b-averaging.md), sections 1 to 4. **Read.** Section 1 gives the exterior
  chart and its Poisson tensor; section 2 the circle action, `A`, `chi`, the identity
  `{chi,H0} = D - A D` (there `H0` is the binary Kepler energy `H_i`, the Kepler part, written
  `H_Kep` below) and the displacement estimate (1); section 3 the halving numbers; section 4
  the divisibility by `t^3`. The homological identity and the displacement estimate are now
  **proved** here (section 5); the action itself and the step identity are the `AVG-52` read.
* [Note 95](../notes/95-b-forced-pair.md), section 1. **Read.** `alpha, beta, nu, gamma, lambda,
  rho, K, p`, the outer energy `B`, and `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`.
* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 4 and (5), (6). **Read.** The chart
  `xi = 1/(p^2 R)`, the slow-field size table of section 3 (`SIZE-ROWS`), the twist (5), the
  exponentially small defect (6), and the sizes `U = O(p^6)`, `U = -<Psi> + O(p^12 xi^3)` of (1).
* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 2. **Read (definitions used).** The
  frame `(f,g,m)`, `k = s/|s|`, `m = h/H`, `c = k.m`, `C = (|L|^2-1-rho^2 H^2)/(2 rho H)`,
  `v = (C - sigma p)/p^2`, `H = |h|`, `|s| = 1 + O(p^2)`, `rho K nu = gamma`. Section 4 uses the
  spin triangle to derive `q0`.
* [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md), sections 3 to 6. **Read.**
  The divided energy root, the ball, the slope `>= 1`, the `C^8` induction, the circuit form.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md), sections 3 to 6.
  **Read.** The slow-field size table and the `C^9` smoothness through `xi = 0`.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md),
  [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md),
  [r3-k3-twist-band-recentering](r3-k3-twist-band-recentering.md),
  [r3-k3-twist-frame-term](r3-k3-twist-frame-term.md),
  [r3-k3-twist-shift-order-p4](r3-k3-twist-shift-order-p4.md). **Read.** The return-time
  assembly, the two charts and the `O(p^4)` vs `O(p^4/d)` split, the frame/apsidal lock, and the
  exact `p^4` shift.
* [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md). **Read.** An
  independent derivation of the same exterior tensor; it agrees with section 2.
* [r2-g6c-h63-long-period-twist](r2-g6c-h63-long-period-twist.md), sections 2 and 3. **Read.**
  Steps 3a (`W_f >= c d`), 3c (`D^k(1/W_f) = O(1/W_f)`). Re-proved here (section 10).

**Classical, named as joins (not rederived):** the true/eccentric-anomaly substitution of a
Kepler ellipse (`KEP-SUB`); the existence of action-angle variables giving the inner Kepler
circle action and bounded `1/omega` (`CIRCLE`). No paper is used.

## Joins that no program checks

* **EXACT_CHI** (note 185 s.3, read). `dchi/dtime = sqrt(K q0) p^3 xi^2`, `xi = W/q0` — this is
  `H/R^2` with `R = 1/(p^2 xi)`, the definition of the outer clock.
* **CANON** (note 185 (1), read). `(lambda, I)` canonical; the **integrable energy**
  `H_int = -1/(2I^2) + rho B + U` (everything but `F`) has no `lambda`, so `I` is conserved
  (section 7). `H_int` is **not** the circle-action generator: its outer part `rho B + U` drifts
  `(N, zeta)`. The generator is the **Kepler part** `H_Kep = -1/(2I^2)` (section 5).
* **ALIGN** (note 185 s.3, read). The section sits near periapsis: `|psi_0| <= pi/3`.
* **SPIN-183** (note 183 s.2, read: definitions). The slow state carries `s, h`; `k = s/|s|`,
  `m = h/H`, `c = k.m`, `C = (|L|^2-1-rho^2 H^2)/(2 rho H)`, `v = (C-sigma p)/p^2`.
* **KEP-SUB.** The Kepler true/eccentric-anomaly relations `cos psi = (cos E - e)/(1 - e cos E)`,
  `dpsi/dE = sqrt(1-e^2)/(1-e cos E)`, and `int_0^{2pi} cos E dE = 0` (a standard substitution).
* **CIRCLE.** The inner Kepler flow, rescaled by `1/omega`, is a `2 pi` circle action with bounded
  `1/omega` and field on a fixed tube (action-angle variables, hence the `AVG-52` read).
* **N185-3, N185-4** (read from the two r3 leaves, **not** rederived here; each carries its own
  `sorry`). N185-3: the slow field through `xi = 0` is `C^9` and the `q0`, `phi` rows are `O(p^4)`
  — used for `F1` and `F3` in section 7. N185-4: the divided energy root `e - e0 = p^4 W^3 g`,
  `W = W0 (1 + p^4 W0^2 k)`, `g, k` `C^8`-bounded — used in sections 7 and 9. `U-A` (`U = -<Psi> +
  O(p^12 xi^3)`) and `CHG` (the canonical-change displacements `O(p^7 xi^4)`) are folded into these.
* **HOMOL** and **DISP** — **proved** in section 5, so no longer joins.
* **IFT.** A scalar `G(x,l)=0` with `G` in `C^k` and `dG/dx != 0` has a local `C^k` solution.
* **FLOWSMOOTH.** Smooth dependence of an ODE flow on data, with Gronwall bounds on the
  variational equations (used in sections 5, 10 and 11).
* **CALC.** Leibniz, Faa di Bruno, `||fg||_{C^8} <= 2^8 ||f|| ||g||`.
* **The hand proofs of sections 2 to 11.** The program checks their scalar algebra only.

## Notation

`0 < p < p0`, `|E + 1/2| <= eta p^2`, `0 < d <= d0`, band `d <= t <= 6d`, `j = t/d in [1,6]`,
`eps = p d`. `I_inf = (-2E)^{-1/2}`, `I = I_inf + p^2 t`, `D(t) = t(I+I_inf)/(2 I^2 I_inf^2)`,
`q0 = p^2 H^2/K`, `xi = W/q0 = 1/(p^2 R)`, `W = 1 + e cos psi`, `psi = theta - phi` (true
anomaly), `W_f = 1 + e_f cos psi` with `e_f = sqrt(1 - 2 q_f D/(rho K))` frozen at the section.
`z` is the slow state; `Omega_0(s) = K(rho/(2s))^{3/2}`. `||.||_8` is the `C^8` norm in `(j,z)`.
`H_int = -1/(2I^2) + rho B + U` is the integrable energy (CANON; no `lambda`); its Kepler part
`H_Kep = -1/(2I^2)` (frequency `1/I^3`) generates the inner `2 pi` circle action used in the
averaging (section 5). Constants `C` are free of `p` and `d` unless stated. In note 52 chart 1,
`eps = p`, `t_52 = S/R = 1/(p^2 R) = xi`, `e = Y/R` — so the chart-1 weight variable `t_52` **is**
the `xi` of note 185.
`W_m = {F = xi^m f, f analytic}` for `m >= 0`.

## 1. The statement

**(CS1) Return time.** `p^3 T = 2 pi K (rho/(2 D(t)))^{3/2}(1 + R)`, `||R||_{C^8(j,z)} <= C p^4`.

**(CS1') Turns.** `p^3 omega = (K/I^3)(rho/(2 D(t)))^{3/2}(1 + r)`, `||r||_{C^8(j,z)} <= C p^4`.

**(CS2) Skew product.** With `F` omitted, `P0(lambda,j,z) = (lambda + omega, j, z + zeta)`,
exactly (`t` conserved).

**(CS3) Restoring F.** The circuit map differs from `P0` in `C^8(lambda,j,z)` by
`C eps^{-B} exp(-b0/p^3)` (section 11).

**(CS4) The split against `Omega_0`.** `p^3 omega = c(t) Omega_0(t)(1+r)` with
`c(t) = I^{-3}(t/D)^{3/2} = I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2}` **exactly**. So the value
error `p^3 omega/Omega_0(t) - 1 = c(t)(1+r) - 1` is `O(p^4 + p^2(d+eta))`, and every
`(j,z)`-derivative of it is `O(p^4 + p^2 d)`. The `p^2 d` is exactly `dc/dj`; `c` is constant in
`z`.

**C1 (correction).** The literal `K/I^3` in `T` is false: `T = 2 pi I^3 omega`, so `I^3` cancels
(chem `the_literal_prefactor_with_the_action_cube_in_the_time_is_false`). (CS1) is correct.

## 2. The pivot, part a: the exterior tensor is derived, not read

Work in note 52 chart 1. Outer coordinates `(Y, Pi)`, `Pi = rho V` canonically conjugate to `Y`;
the pair state is `w = (q, u)`. By the linear Jacobi change the two blocks are canonical and
**do not mix**, `{(q,u),(Y,Pi)} = 0`. Put

    xi = 1/(p^2 R),   N = Y/R (|N| = 1),   zeta = Pi/(rho p) = V/p.

**Derivation.** `R = 1/(p^2 xi)` and `d_Y R = N`, so `d_Y xi = -xi N/R = -p^2 xi^2 N` and
`d_Y N_k = (delta_kj - N_k N_j)/R = p^2 xi (delta_kj - N_k N_j)`. With `{Y_i, zeta_j} =
delta_ij/(rho p)` and `xi, N` independent of `Pi`,

    {xi, zeta_j}  = -(p/rho) xi^2 N_j,      {N_k, zeta_j} = (p/rho) xi (delta_kj - N_k N_j),
    {xi, N_k} = 0,  {xi,xi} = {N_k,N_l} = {zeta_i,zeta_j} = 0.                         (EXT)

These are **exactly** note 52 s.1's `{t, f zeta_j} = -eps t^2 e_j`,
`{e_k, f zeta_j} = eps t (delta_kj - e_k e_j)` under `t = xi`, `e = N`, `eps = p`. Every
coefficient is a polynomial in `xi` (degrees 0, 1, 2) with coefficients analytic in `(N, zeta)`, so
the tensor is analytic at `xi = 0`; Jacobi holds for `xi > 0` and extends by continuity. Chem
`the_outer_position_row_has_xi_degree_two`, `the_outer_sphere_row_has_xi_degree_one`,
`the_exterior_tensor_has_only_nonnegative_xi_degrees`. The companion
[h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) derives the same
tensor and machine-checks its Jacobi identity: an independent cross-check.

**Lemma 1 (the bracket raises weight).** *If `F in W_a`, `G in W_b` (`a,b >= 0`) then `{F,G} in
W_{a+b+1}`.* Proof: `F = xi^a f` has `d_xi F in W_{a-1}` and `d_N F, d_zeta F in W_a`; each term
is `W_2 . W_{a-1} . W_b` or `W_1 . W_a . W_b`, of weight `a+b+1`. QED. (chem
`the_xi_zeta_bracket_term_has_weight_a_plus_b_plus_one`,
`the_sphere_zeta_bracket_term_has_weight_a_plus_b_plus_one`.)

**Corollary 2.** *A `W_3` function bracketed with an analytic one stays in `W_4 subset W_3`.*
(chem `a_weight_three_function_bracketed_with_analytic_stays_divisible_by_xi_cubed`.)

**Lemma 3 (`A`, `chi`, `P_v` preserve `W_3`).** The inner Kepler action `g_s` fixes `(xi, N,
zeta)`. So `A D = xi^3 (A f) in W_3`, `chi = xi^3 c in W_3` (chem
`the_inner_average_and_generator_preserve_weight`), and the field of `chi` has rows
`{xi,chi} in W_5`, `{N,chi},{zeta,chi} in W_4`, inner row `W_3` (chem
`the_generator_chi_has_weight_three_and_its_field_weights_five_four_four_three`). Integrating, the
flow `Phi_v` of `X_chi` fixes `xi = 0` and takes `xi` to `xi(1 + xi^4 s)`; hence
`P_v F = xi^3 [(1 + xi^4 s)^3 f(Phi_v)] in W_3` (chem
`a_pullback_moves_xi_to_xi_times_an_analytic_factor`).

**Lemma 4 (the recursion preserves `W_3`).** Note 52's `F = f B` is **not** in `W_3`. The correct
statement: *for any analytic `G`, `(P-1)G = int_0^1 P_v{G,chi} dv in W_4 subset W_3`* (Corollary 2).
With base `D_initial in W_3` the recursion's `Z, D, chi` all stay in `W_3` (chem
`the_pullback_minus_identity_of_an_analytic_function_lands_in_weight_four`,
`the_halving_recursion_sums_pieces_all_of_nonnegative_weight`).

## 3. The pivot, part b: base divisibility `BASE-DIV` is proved

The third body sits at `Y = R N`; the pair, with relative position `q` (`r = |q|` bounded,
`r_min > 0`), has masses at `-beta q` (mass `m1`) and `+alpha q` (mass `m2`) about the centre,
`alpha + beta = 1`, `nu = alpha beta`. Note 95 s.1 gives

    Psi = lambda [ alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R ],      lambda = gamma/nu.  (3.1)

Put `w = q/R`. Then `Psi = (lambda/R)[G(w,N) - 1]`, `G = alpha/|N + beta w| + beta/|N - alpha w|`.

**Step 1 (monopole and dipole vanish).** For `|w|` small, `1/|N + s w| = sum_n s^n P_n` with
`P_0 = 1`, `P_1 = -(N . w)`. The `w^n` coefficient of `G` is `c_n = alpha beta^n + beta (-alpha)^n`:
`c_0 = alpha + beta = 1` (subtracted), `c_1 = alpha beta - beta alpha = 0` (**the dipole
cancels**: the pair's centre of mass is the origin), `c_2 = alpha beta^2 + beta alpha^2 = nu`.
Hence `G(w,N) - 1 = |w|^2 h(w, N)` with `h` analytic near `w = 0` (chem
`the_monopole_weight_of_the_pair_is_one`, `the_dipole_coefficient_of_the_two_offsets_cancels`,
`the_quadrupole_coefficient_is_nu`,
`the_vanishing_linear_coefficient_makes_the_remainder_a_square`).

**Step 2 (`R^{-3}` is a positive power of `xi`).** With `|w| = r/R`, `Psi = lambda r^2/R^3 . h`,
and `R^{-3} = (p^2 xi)^3 = p^6 xi^3` (chem
`an_inverse_distance_cubed_is_p_to_the_sixth_xi_cubed`).

**Step 3 (assembling).** On the band `xi = 1/(p^2 R) <= xi_1` fixed, `q/R = p^2 xi (q/r) -> 0`
uniformly, so `h(q/R, N)` is analytic on a fixed disc `|xi| <= xi_1`, and

    Psi = xi^3 [ lambda r^2 p^6 h(p^2 xi q/r, N) ],      U_bare = -f Psi = xi^3 u,   (3.3)

with `u` analytic on the tube and **bounded with bounded derivatives free of `p` and `d`**. This is
`BASE-DIV` (chem `the_bare_weighted_potential_is_xi_cubed_divisible`); `|U_bare| <= C p^6`
reproduces note 185 (1)'s `U = O(p^6)`.

**Theorem 5 (`xi^3` divisibility, obligation (1)).** *`U_bare`, the normal form's mean part `U`,
every accumulated mean `Z`, every generator `chi`, and the defect `D` all lie in `W_3`. No
correction carries a negative power of `xi`.* This is `U-A`'s divisibility and `CHG`'s `xi`-powers,
proved (Lemmas 1 to 4 and (3.3)). What is **not** proved here is the exact `p`-size of the mean
defect — that is `SIZE-ROWS`, a read.

## 4. CHART is derived

**The spin triangle.** Note 183 s.2 defines `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` with `H = |h|`,
`|L| = rho sqrt(K)/p`, `L = s + rho h`, `C = sigma p + p^2 v`. Put `S = |L|^2 - 1`. The relation is
the quadratic

    rho^2 H^2 + 2 rho C H - S = 0,      rho H = -C + sqrt(C^2 + S),                        (4.1)

the positive root (the root identity is chem `the_spin_triangle_quadratic_has_the_root_h`).

**`q0` analytic and sharp.** `sqrt(C^2 + S) = (rho sqrt(K)/p)(1 + O(p^2))` since `C = O(p)` and
`S = rho^2 K/p^2 - 1`. Hence `H = sqrt(K)/p(1 + O(p^2))` and

    q0 = p^2 H^2/K = 1 + O(p^2),                                                           (4.2)

analytic in `v`, sharpening the read form `q0 = 1 + O(p)` (chem
`the_leading_action_is_one_plus_order_p_squared`). The frame `k = s/|s|`, `m = h/H`, `c = k.m`,
`l = sqrt(1-c^2)`, `f = (k - c m)/l`, `g = m x f` is analytic in the slow state while `|c| <= 1/2`.
**`CHART` is proved** modulo accepting the note-183 definitions.

## 5. The averaging step is shown

This replaces the former read `AVG-52`. Setting: the integrable energy `H_int = -1/(2I^2) + rho B +
U` (CANON) splits as `H_Kep + (rho B + U)` with the **Kepler part** `H_Kep = -1/(2I^2)`. The
averaging uses the `2 pi` circle action `g_s` generated by `X_{H_Kep}/omega`
(`omega = omega(H_Kep) = 1/I^3 > 0`), which shifts the inner longitude and fixes `(I, N, zeta)`.
The flow of `X_{H_int}/omega` is **not** a circle action: `rho B + U` drifts `(N, zeta)`. The
action's existence and bounds are `CIRCLE` (`AVG-52`). With `A D = mean_s (D o g_s)` and
`chi = (1/omega) mean_s ((s-pi) D o g_s)`:

**HOMOL (proved).** `{chi, H_Kep} = D - A D`. Since `d/ds(D o g_s) = omega^{-1} X_{H_Kep}D o g_s`,
`omega X_{H_Kep}chi = (1/2pi) int_0^{2pi} (s-pi) X_{H_Kep}D(g_s x) ds`, and one integration by parts
gives `(1/2pi)[(s-pi)D o g_s]_0^{2pi} - A D`. The boundary value is `(2pi) D(x)` because `s-pi` is
`pi` at `s=2pi` and `-pi` at `s=0`; dividing by `2pi` leaves exactly `D(x) - A D(x)`. QED. (chem
`the_homological_identity_is_one_integration_by_parts`.)

**DISP (proved).** `||P_v G - G|| <= (K/delta)||chi|| m(G)` on a tube of margin `delta`,
`|v| <= 1`, where `||.|| = max(sup|.|, m(.))` and `m(f) = sup|X_f|`. Value part:
`P_v G - G = int_0^v P_t{G,chi} dt`, so `|P_v G - G| <= sup|{G,chi}| = sup|X_chi G| <=
sup|d chi| m(G) <= (C/delta)||chi|| m(G)` by Cauchy. Field part: `X_{P_v G} = (Phi_v)_* X_G`, so
`X_{P_v G} - X_G = int_0^v (Phi_t)_*[X_chi, X_G] dt`, and `[X_chi, X_G] = X_{{G,chi}}` (note 52's
convention `X_G F = {F,G}` gives `[X_f, X_g] = X_{{g,f}}`) has
`|[X_chi, X_G]| <= |d X_chi| m(G) + |d X_G| m(chi) <= (C/delta)||chi|| m(G)`,
again because Cauchy on a first derivative `X_chi` (resp. `X_G`) on the margin `delta` costs one
`1/delta`. So the whole norm is `(C/delta)||chi|| m(G)`, note 52's estimate (1) with **one**
inverse width; it applies at `t = 0`. QED. (chem
`the_displacement_estimate_costs_one_inverse_width`.)

**The step and the halving (proved).** At a step with `||D|| <= r`, put `P = P_1`, `Z -> Z + A D`.
Since `D = A D + (D - A D)` (chem `the_step_removes_the_mean`), the remaining perturbation is
note 52 s.3's combination of `(P-1)(F+Z)`, `(P-1)D` and `int_0^1 (P_v-1)(D - A D) dv`; by DISP
its norm is at most `mu r/delta`, `mu = K M [b + (2+3M)d]`. With `mu <= 1/8` and `delta >= 4 mu`
this is `<= r/2` (**the step at least halves the perturbation**, chem
`the_step_halves_the_perturbation`). After `N = floor(1/(4 mu))` steps the final defect is
`<= d 2^{-N}` times a bounded factor (chem `the_geometric_tail_defeats_the_polynomial`), i.e.
`exp(-(ln 2)/(4 mu))`. With `b = O(p^3)`, `d = O(p^6)` (note 52 s.3 in note-185 units `eps = p`)
this is `O(p^9) exp(-c/p^3)`, giving `U = -<Psi> + O(p^12 xi^3)` and `F = O(exp(-b0/p^3) xi^3)`
(note 185 (1)). All of `Z, D, chi` stay in `W_3` by Lemma 4, so the whole construction **retains the
`xi^3` factor**.

**What is still read (`AVG-52`).** (i) `CIRCLE`: the inner Kepler flow is a `2 pi` circle action
with bounded `1/omega` (action-angle variables, classical); (ii) note 52 s.3's step identity with
its stated remainder. Neither is rederived; both are named.

## 6. SIZE-ROWS: the `p`-powers, and why the pole question does not need them

Note 185 s.3's slow field has rows (per unit `chi`): inner elements and `h`, `p^3 xi`; `A`, `p^4
xi`; `q0` and `phi`, `p^4`. These are the physical-time rates of a perturbation of size `M xi^3`
(`M = p^6`) divided by the `chi`-rate `O(p^3 xi^2)`: `p^6 xi^3/(p^3 xi^2) = p^3 xi` for the inner
row (chem `s1_inner_row_rate_p_powers`, `s2_outer_position_row_rate_p_powers`, `s3_action_row_rate_p_powers`), one extra `p` for the `A`
row (`p^7 xi^3/(p^3 xi^2) = p^4 xi`), and `q0 = p^2 H^2/K` with `dH/dchi = O(p^3)`, `pH = O(1)`
gives `O(p^4)` for the `q0` and `phi` rows. The `p`-powers are a self-consistent consequence of the
tensor (section 2), the message `EXACT_CHI`, and `U = p^6 xi^3 u` (section 3); the residual read is
note 185 s.3's **exact** rate table (`SIZE-ROWS`).

**The pole and the `d`-uniformity do not need the specific `p`-powers.** The `xi`-divisibility
(the absence of a `1/W` pole) is Theorem 5 and uses only the `xi`-weights, not the `p`-powers. The
centred twist/return time is `d`-uniform because the *only* place `1/d` enters is `W_f >= c d` and
`j = t/d`, always in relative form (sections 7, 10), independent of which positive `p`-power each
row carries. So `SIZE-ROWS` fixes the `p`-power of the twist error (`p^4`, through `q0 - q_f =
O(p^4)`) and the size `U = O(p^6)`, and it is neither the pole nor the `d`-uniformity that it
governs; the residual read is only the exact exponent of each row, and every positive exponent
gives the same qualitative conclusions.

## 7. (CS1), (CS1'); the return time and the turns

By Theorem 5 the slow field has no `1/xi` pole: the slow rows are `xi` times `C^9` functions,
smooth through `xi = 0`.

**(CS2).** By CANON, `dI/dtime = -dH_int/dlambda = 0`, so `t` is constant and `j' = j`; the map is the
skew product, and `T`, `omega` are functions of `(j,z)` alone.

**(CS1).** By EXACT_CHI, `dtime/dchi = q0^{3/2}/(sqrt K p^3 W^2)` exactly. Change to `psi`:
`p^3 dT/dpsi = q_f^{3/2}/(sqrt K W_f^2) . F1 F2 F3 F4` with `F1 = (q0/q_f)^{3/2}`,
`F2 = (W_f/W0)^2`, `F3 = (W0/W)^2`, `F4 = dchi/dpsi`, and each `F_i = 1 + X_i`,
`||X_i||_8 <= C p^4`:

* `F1`: `q0 - q_f = O(p^4)` in `C^8` (N185-3 (b)).
* `F2`: `e0^2 - e_f^2 = 2(q_f - q0)D/(rho K) = O(p^4 d)`; dividing by `e0 + e_f >= 1` gives
  `(W0 - W_f)/W_f = (e0 - e_f)cos psi/W_f`, and `||(W0-W_f)/W_f||_8 <= C p^4 d/(c d) = C' p^4`
  **by KEP** (`W_f >= c d`, `D^k(1/W_f) = O(1/W_f)`, both proved in section 10). The `d` cancels.
* `F3`, `F4`: `W = W0(1 + p^4 W0^2 k)` (N185-4) and `dchi/dpsi = 1 + O(p^4)`.

So `F1 F2 F3 F4 = 1 + eps_T` with `||eps_T||_8 <= C p^4` (chem
`the_perturbation_factor_multiplies`). Split `p^3 T = (q_f^{3/2}/sqrt K)[M + E_bulk + E_end]`,
`M = int W_f^{-2} dpsi = 2 pi (1-e_f^2)^{-3/2}` (section 10), `E_bulk = int eps_T W_f^{-2}`,
`E_end` over the short end interval. KEP gives `||E_bulk||_8 <= C p^4 S` (the integral of
`W_f^{-2}` is `M = 2 pi S`), and `E_end = O(p^4)` since `W_f >= 1` there and the interval has
length `O(p^4)`. Dividing by `M = 2 pi S`, whose reciprocal has `||1/S||_8 <= C/S`, gives
`||R||_8 <= C p^4`. Finally `(q_f^{3/2}/sqrt K) 2 pi (1-e_f^2)^{-3/2} = 2 pi K (rho/(2D))^{3/2}`
exactly, with **no `q` and no `I`** (chem
`the_mean_inverse_square_is_the_three_halves_power`). This is (CS1), with the
constant free of `d`.

**(CS1').** By the rate `1/(2 pi I^3) + p^6 xi^3 h`, `p^3 (d omega/dpsi - (1/(2 pi I^3))
dT/dpsi) = p^6 (W q0^{-3/2}/sqrt K) h F4`, a **positive** power of `W`; its integral is `O(p^6)`
in `C^8`. With `I` constant on the circuit, `p^3 omega = p^3 T/(2 pi I^3) + A`, `||A||_8 <= C p^6`.
The main term is `>= c d^{-3/2}`, so `A/main = O(p^6 d^{3/2}) <= O(p^4)`. This is (CS1').

## 8. (CS4): the exact value/derivative split, and every `d`-dependent derivative

**(a) Exact prefactor.** With `I = A + x`, `x = p^2 t`, `A = I_inf`, `D = t(2A + x)/(2 I^2 A^2)`,
squaring gives `I^{-6}(t/D)^3 = A^3(1 + x/(2A))^{-3}`, so `c = A^{3/2}(1 + x/(2A))^{-3/2}`
exactly. The `p^2 d` sits in the `x`-factor; the `eta` sits in `A^{3/2}`.

**(b) Value.** `x = p^2 t <= 6 p^2 d` gives `(1 + x/(2A))^{-3/2} = 1 + O(p^2 d)`; and
`A^{3/2} - 1 = O(eta p^2)`. So `c(t) - 1 = O(p^2(d + eta))`, and `p^3 omega/Omega_0(t) - 1 =
c(t)(1+r) - 1 = O(p^4 + p^2(d + eta))`. Per (CS1), the same holds for `T`.

**(c) Derivative.** `dc/dj = -(3/4) A^{1/2}(1 + x/(2A))^{-5/2} p^2 d = O(p^2 d)` (chem
`the_j_derivative_of_the_centred_prefactor_is_order_p_squared_times_d`). The `p^2 eta` of (b) is a
**constant** shift of `A` and has **zero** `(j,z)`-derivative. So `d_{(j,z)}(c(t)(1+r) - 1) =
(dc/dj)(1+r) + c(dr/dj) = O(p^2 d) + O(p^4) = O(p^4 + p^2 d)`; `c` is constant in `z`. This
**pins** the `p^2 d` to `dc/dj`, the `j`-derivative of `I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2}`
(chem `the_value_error_carries_the_eta_and_the_derivative_does_not`).

**(d) Every `d`-dependent derivative, listed.**

* `j = t/d`, so `d/dj = d . d/dt`: *every* `j`-derivative carries one factor `d`.
* `F2`: `||(W0-W_f)/W_f||_8 <= C p^4`, the `d` in `p^4 d` cancelling `W_f >= c d` (section 7).
* The frozen reciprocal estimates `W_f >= c d`, `D^k(1/W_f) = O(1/W_f)` through order 8, the only
  place `1/d` appears, used only in relative form.
* `dc/dj = O(p^2 d)` (section 8(c)): the honest `d` of the centred variable.
* The frame term of `T`: slope `. Delta phi`. The frame/apsidal lock (`r3-k3-twist-frame-term`
  (B), read) cancels the leading `p^4` frame angle against the apsides, leaving
  `Delta phi = O(p^5)`, so the frame term is `O(p^5 . slope)`. At an apocentric section slope
  `= O(d^{-1/2})`, giving `O(p^5 d^{-1/2})`; at a periapsis section slope
  `= O(d^{3/2})`, giving `O(p^5 d^{3/2})`. Both lie below `p^4/d` for `0 < p, d <= 1` (chem
  `the_apocentric_frame_term_is_below_p4_over_d`,
  `the_periapsis_frame_term_is_below_p4_over_d`). So the frame term adds no new order.
* `REM_C8` in the **centred** `t`: `Rem = 2 pi Omega~ R`, `Omega~ = K(rho/(2D))^{3/2}`. One
  `t`-derivative is `d^{-1}` times a `j`-derivative, and `Omega~ <= C d^{-3/2}`, so
  `||Rem||_{C^8(t)} <= C p^4 d^{-19/2}`: `REM_C8` with `a_R = 4`, `B_R = 19/2`.

**(e) `O(p^4 + p^2 d)` versus `O(p^4/d)` (settled — a chart dichotomy).** (CS1), (CS1') hold in
the **centred** variable `t`. Against `Omega_0(t)` the error is `O(p^4 + p^2 d)`, uniform for every
`d in (0, d0]`. The `O(p^4/d)` occurs only in the **physical** chart `t_B = -rho B_phys/p^2`: the
absolute shift `D_B - D = p^4 Theta` (`Theta` of order `gamma/2`, `r3-k3-twist-chart-split`) is a
relative shift `p^4/d` on a variable of size `d`. That chart is a valid chart on the H6 band only
for `d >= C p^4`; below `d < p^4 theta_m/12` its band sits at centred `t < 0` and is not a chart
on H6 at all (`r3-k3-twist-band-recentering` (ii')). So the H6 twist is `O(p^4)` with a `p^2 d`
derivative, **not** `O(p^4/d)`.

## 9. The divided energy root, and N185-4 (input)

With `U in W_3` write `delta = p^4 W0^3 d1`, `S = 1 + p^4 W0^2 cos psi d1`,
`v = 2u/(rho K q0^2)`, `u = U/(p^6 xi^3)` bounded (Theorem 5). The divided equation
`G(d1) := d1(2 e0 + delta) + S^3 v = 0` has **no division by `W0`**, so it is defined at `W0 = 0`.
The ball, the slope `2 e0 + delta >= 3/2`, the contraction and the `C^8` induction are
`r3-k3-twist-N185-4` sections 3 to 5 (chem
`the_blown_up_denominator_stays_in_a_half_to_three_halves`,
`the_divided_denominator_is_at_least_three_halves`, `the_divided_map_sends_its_ball_into_itself`).
Outputs: `e - e0 = p^4 W^3 g`, `W = W0(1 + p^4 W0^2 k)`, `g, k` `C^8`-bounded free of `p, d`.
Inputs: `CHART` (section 4), `IFT`, `AVG-52` and `SIZE-ROWS`.

## 10. The frozen-Kepler estimates, and KEP-mean proved

**Lemma 6 (h63 step 3a).** *On the band, `W_f = 1 + e_f cos psi >= c d`.* Proof: `W_f >= 1 - e_f
= (1 - e_f^2)/(1 + e_f) >= (1 - e_f^2)/2 = q_f D/(rho K)`; and `D = d j g(j)` with `g(j)` bounded
below, so `W_f >= c d`. QED. (chem `the_endpoint_weight_is_at_least_c_d`.)

**Lemma 7 (h63 step 3c).** *At fixed `psi`, `|D^k(1/W_f)| <= C_k/W_f` for `0 <= k <= 8`.* Proof:
`e_f` is a smooth function of `D = d j g(j)`, so `D^i W_f = (D^i e_f) cos psi = O(d)` for
`1 <= i <= 8`. The product rule on `W_f(1/W_f) = 1` gives `W_f D^k(1/W_f) = -sum_{i=1}^k
binom(k,i) D^i W_f . D^{k-i}(1/W_f)`. Induct on `k`: each summand is `O(d)/W_f`, so
`|D^k(1/W_f)| <= B d/W_f^2 <= (B/c)/W_f` because `W_f >= c d`. QED. (chem
`the_frozen_eccentricity_derivative_is_order_d`,
`the_reciprocal_of_the_frozen_weight_has_relative_derivative_bounded`,
`the_reciprocal_derivative_induction_step`.)

**KEP-mean, proved (was the read `KEP-period`).** The frozen outer ellipse has true anomaly `psi`
and eccentric anomaly `E`. The classical substitution **KEP-SUB** gives
`cos psi = (cos E - e_f)/(1 - e_f cos E)`, `dpsi/dE = sqrt(1-e_f^2)/(1 - e_f cos E)`, and
`int_0^{2pi} cos E dE = 0`. Then

    W_f = (1 - e_f^2)/(1 - e_f cos E),      W_f^{-2} dpsi/dE = (1 - e_f cos E)/(1 - e_f^2)^{3/2},

the second line by `W_f^{-2} . sqrt(1-e_f^2)/(1-e_f cos E) = (1 - e_f cos E)/(1-e_f^2)^{3/2}`
(chem `the_eccentric_anomaly_relation_gives_the_true_anomaly_weight`,
`the_frozen_inverse_square_density_by_the_eccentric_anomaly`). Since `(1 - e_f cos E)` averages to
one over a full period (chem `the_cosine_integrates_to_zero_over_the_period`),

    mean(1/W_f^2) = (1 - e_f^2)^{-3/2}.

This proves the integral directly. The previous pass's exact-derivative reduction
`(1-e^2)/W^2 = 1/W - e . d/dpsi(sin psi/W)` and the route through `mean(1/W)` are kept as an
independent cross-check (chem `the_time_integrand_reduction`,
`the_mean_reciprocal_gives_the_mean_inverse_square`). With `1 - e_f^2 = 2 q_f D/(rho K)` this is
the main term of (CS1) (chem `the_mean_inverse_square_is_the_three_halves_power`).

## 11. G6, by Gronwall

The two circuit maps are the time-`1` maps (in `chi`, then `theta`) of the fields `Y0` (F omitted)
and `Y = Y0 + X_F`. Their difference `Delta(theta) = Phi(theta,x) - Phi0(theta,x)` satisfies
`Delta' = DY0(theta) Delta + X_F(Phi) + O(|Delta|^2)`, `Delta(0) = 0`, on the bounded circuit
`0 <= theta <= 2 pi` (`|DY0| <= L` bounded, since the slow field is `C^9`-bounded, section 5).
Gronwall gives `|Delta| <= (sup|X_F|/L)(e^{L 2pi} - 1) <= C sup|X_F|` (the factor is a fixed number
over a bounded circuit, chem `the_gronwall_linear_bound_over_a_bounded_circuit`,
`the_difference_of_the_maps_rests_on_the_forcing`). With `|X_F| <= C exp(-b0/p^3)` (the averaging
output, section 5), `|Delta| <= C exp(-b0/p^3)`.

For the `C^8` form, differentiate the variational equation `k` times. Each derivative of `X_F`
costs a power `eps^{-1}` (note 185 s.4's rescaling), and the forcing of the `k`-th equation
involves lower-order `Delta` (already bounded) and `D^k X_F`; induction on `k` in the same Gronwall
gives `|D^k Delta| <= C_k eps^{-B_k} exp(-b0/p^3)`. Hence `||E||_{C^8(lambda,j,z)} <=
C eps^{-B} exp(-b0/p^3)`, i.e. (CS3). For `d >= exp(-a/p^3)`, `eps^{-B} exp(-b0/p^3) <=
p^{-B} exp(-(b0 - aB)/p^3)`, small once `a B < b0` (chem
`the_exponential_perturbation_is_absorbed_by_the_width`). The only read left is the input
`F = O(exp(-b0/p^3) xi^3)` (note 185 (1), produced by the averaging of section 5).

## 12. What is left, as named `sorry` and joins

Two named `sorry` (in the program):

1. **SIZE-ROWS** — the `p`-powers of the slow rows of note 185 s.3. `U`'s size `p^6 xi^3`, its
   `xi^3`-divisibility and the absence of a negative power of `xi` are **proved** here (sections 2,
   3); only the `p`-power bookkeeping of the rate table is a read. Section 6 shows this read is off
   the path of the pole question and of the `d`-uniformity.
2. **AVG-52** — the classical inner-Kepler circle action (`CIRCLE`: action-angle variables,
   bounded `1/omega`) and note 52 s.3's step identity. The homological identity, the displacement
   estimate and the halving are now **proved** (section 5).

Plus the reads EXACT_CHI, CANON, ALIGN, SPIN-183 (note 183 definitions), the note-185 rate table
(section 3 and `SIZE-ROWS`), and the classical/textbook joins KEP-SUB, CIRCLE, IFT, FLOWSMOOTH,
CALC.

**Honest scope.** The pivot (obligation (1): no `1/W` pole) is **proved** from the canonical pair
and the dipole cancellation; the averaging step's key identities are proved; `CHART` is derived;
KEP-mean and G6 are proved. The remaining reads are the classical circle action, note 185's
rate table, and the two r3 leaves N185-3 and N185-4 (the `C^9` slow field and the divided energy
root). What still blocks the core: those reads, the parents not re-based on the centred
chart (`h41` (B), contract C0/REM_C8, the p0 ledger entries (i)/(ii-b) and TWIST-ERR), and the
absence of a second-agent check. Strict closure is not claimed.

## 13. What was checked

* By hand: sections 2 to 11, on the joins listed at the top.
* By chemlean: `uv run chemlean three_bodies/leaves/h4-k3-twist-centred-twist-c8.chem.py` gives
  "not finished (53 theorems; resting 2 on sorry, 30 on assumptions)". No theorem failed.
  `--sorries` lists exactly SIZE-ROWS, AVG-52.
* `uv run ruff check` -> "All checks passed!"; `uv run ruff format --check` -> "1 file already
  formatted".
* Not run: the full test suite and `--sorries` on `general_theorem.chem.py` (the final judge). No
  float run. No paper used. Only these two files were written.

## Run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-centred-twist-c8.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-centred-twist-c8.chem.py
```
