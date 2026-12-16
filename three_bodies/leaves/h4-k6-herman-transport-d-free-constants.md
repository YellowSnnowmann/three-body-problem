# h4-k6-herman-transport-d-free-constants: Herman's circle to the section, constants free of d

Round-4 leaf for core k6-herman (H4/H6), escalation of the round-3/round-4 attempt of the same
name. Kind: **reduction**. Program:
[h4-k6-herman-transport-d-free-constants.totum.py](h4-k6-herman-transport-d-free-constants.totum.py)
(46 theorems, none false, 7 named `sorry`; `--sorries` lists exactly seven plus the collecting
theorem).

The lemma. Put the four transport readings S, R, E1, E2 in a form whose constants are **free of
d**, and carry them to the exact return map so that

> **Gamma = Phi(C_psi) is a C^2 embedded essential P-invariant circle in M**, with `t` in (3d, 4d),
> rotation number `n + gamma0` = `gamma0` (mod 1), and `t`-oscillation `O(p^3)` (proved in the
> sharper form `O(p^3 d^(5/2))`; since `d <= 1` this gives `O(p^3)`) with a constant free of d.

**Verdict: reduced.** Strict closure: **no.** What this pass changes against the round-4 attempt:

1. **R2s is DERIVED, not read.** The round-4 attempt read the frequency estimate "from note 185
   sec 5". This pass derives it from the *centred-twist order* (CTO) of
   [h4-k6-herman-i2-twist-error-decision](h4-k6-herman-i2-twist-error-decision.md), which is a
   theorem of that leaf: `p^3 omega = P(D(t))(1 + O(p^4))` with d-free `C^8` constants. The
   derivation (Sections 2, program `the_scaled_model_profile_is_G_x_to_the_minus_three_halves`,
   `a_p_squared_relative_error_keeps_the_profile_within_p_squared_of_the_model`,
   `the_scaled_twist_floor_is_d_free_given_the_centred_twist_order`) gives
   `W^(x) = G x^(-3/2)(1 + O(p^2))` in `C^1`, so the twist floors at `mu^ = m^/2 = (3/4)G 5^(-5/2)`,
   free of d. The new sorry `centred_twist_order` stands for CTO and names its own four reads.
2. **The d-uniform graph iteration is PROVED as arithmetic.** The round-4 attempt named E2 and
   stated its d-uniformity as a reading. This pass shows that the iteration on the ball
   `{|h| <= p^M}` is invariant and contracts by `1 - kappa p^5/2` **once the base error is
   `<= kappa p^5/2` and the remainder at zero is `<= (kappa p^5/2) p^M`** (program
   `the_ball_of_radius_p_M_is_invariant_and_contracting`,
   `the_iteration_contracts_by_one_minus_half_kappa_p_fifth`,
   `the_base_error_in_the_epsilon_scale_is_below_the_gap`). So E2's d-uniformity reduces to the
   single base estimate, which is what stays read.
3. **The obstruction is SHARPENED to a statement about the sign of the d-power.** The whole
   d-uniformity needs the base estimate to carry **no negative power of d**; there is no slack.
   A d-free `O(p^9)` error is beaten by the gap (`a_d_free_base_error_is_beaten_by_the_gap`); a
   single negative power of d makes the error at `d = exp(-a/p^3)` exceed the gap
   (`one_negative_power_of_d_in_the_base_error_breaks_the_gap`). This is the precise form of the
   round-4 "obstruction carried to the parent".

Nothing here is a new claim: it is the same conclusion the round-4 leaf and the sibling
[h4-k6-herman-uniform-exact-transport](h4-k6-herman-uniform-exact-transport.md) reach, with R2s
moved from a read to a derivation and the E2 arithmetic exposed. Nothing is weakened to reach it.

## Sources, and whether they were read

**Read in this worktree, opened and followed:** [note 184](../notes/184-b-polar-band.md) section 3
(the scaled eigen-coordinates, the map `x_+ = F, y_+ = D y + r` on `|y| <= 1`, the extension, and
the graph iteration); [note 185](../notes/185-b-shrinking-band.md) sections 4 and 5 (equation (5),
H64, `eps = p d` in section 4 and the `eps^-12` graph scaling in section 5);
[h4-k6-herman-i2-twist-error-decision](h4-k6-herman-i2-twist-error-decision.md) (the centred-twist
order and its no-pole decision);
[h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) (J-flux, sections 9-10);
[r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md);
[r3-k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md);
[r3-k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md);
[r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) (head);
[h43-herman-normal-form](h43-herman-normal-form.md) (R1-R3);
[h4-k6-herman-uniform-exact-transport](h4-k6-herman-uniform-exact-transport.md) (the sibling, read
for agreement, cited but not relied on).

**Quoted** (not opened this session; nothing rests on them beyond the named join): note 185 secs 1-3
and note 52 secs 1 and 4 (the reads U-A, CHART, SLOW-C8, read at source inside the i2 decision);
r2-g4-herman-statement-read and r2-g4-herman-second-source (Herman's statement, through the
conclusion-transport and constants-rewrite leaves); **Herman, Asterisque 144 VII 11.3 and 11.11 A.2 —
statement read, proof NOT read.** No paper is used. No float run is used as proof.

## 0. The statement

Fix unequal inner masses (note 183 data), `d` in (0, d0], and `p` small. Use h43's chart. Let
`omega~(lambda, t)` be the lifted increment of the inner mean longitude on the invariant graph,
`t` the centred action coordinate of note 183 (`t = (I - I_inf)/p^2`, `I_inf = (-2E)^(-1/2)`),
`W = p^3 omega~`, and

    r(lambda, t) = omega~(lambda, t) - n - gamma0,        gamma0 = (sqrt5 - 1)/2.

The chart is `Psi(lambda,t) = (lambda, r)` with inverse `Psi^-1(lambda,r) = (lambda, T(lambda,r))`.
The band is `2d <= t <= 5d`. The graph map is `G(lambda,t) = (lambda + omega~, t + tau)`; on the
graph `M = {z = z_*(t) + p^12 B(t) h}` put `F = Psi G Psi^-1 = (lambda + gamma0 + r mod 1, r + phi)`.

Two words in the task need care, both fixed by the conclusion-transport leaf.

1. **The section is six-dimensional**, coordinates `(lambda, t, z)`. The object is the lift
   `Gamma = Phi(C_psi)`, `Phi(lambda,r) = (lambda, T(lambda,r), h(lambda, T(lambda,r)))`, which lies
   on `M`. Its projection to `(lambda,t)` is the `C^2` graph `t = T(lambda, psi(lambda))`. "In the
   band" means its `t`-coordinate lies in `(3d,4d)`, hence in `(2d,5d)`.
2. **The rotation number** is `n + gamma0`, equal to `gamma0` mod 1 (Section 6).

## 1. The two scalings, reconciled

1. **Chart scaling** (`x = t/d in [2,5]`, `W^(lam,x) = d^(3/2) W(lam, dx)`, `tau^ = tau/d`,
   `nu = p^3 d^(3/2)`). The model twist is `Omega^(x) = d^(3/2) Omega0(dx) = G x^(-3/2)`,
   `G = K(rho/2)^(3/2)`, and the chart strip `[3,4]` is d-free.
2. **Graph scaling** (note 185 sec 4: `j = t/d`, `eps = p d`; sec 5: the normal displacement by
   `eps^-12`). This makes the normal contraction `1 - kappa p^5` and the base error `O(eps^9)`.

They are the same small quantity: with `d = s^2`, `nu = p^3 s^3`, `p eps = p^2 s^2`, so
`nu^2 = (p eps)^3` (program `the_two_scalings_are_consistent`). Neither introduces `d` of its own,
and `eps = p d <= p` for `d <= 1` (program `the_epsilon_scale_is_at_most_p`).

## 2. Reading R: the chart facts, with R2s DERIVED

Reading R has a derivative part, a bound part, and a frequency part.

**Derivative identities (exact).** Since `r = W/p^3 - n - gamma0 = W^/nu - n - gamma0`, the implicit
identity `W^(lam, T^(lam,r)) = nu (r + n + gamma0)` gives, with `W^ = a^ + b^` (`a^` the `lam`-mean),

    d_r T^ = nu / W^_x,        d_lam T^ = - b^_lam / W^_x.

With `x = T/d` these are the scaled forms of `T_r = p^3/W_t`, `T_lam = -b_lam/W_t` (program
`the_inverse_chart_derivatives_in_scaled_form`). The profile and derivative identities
`Omega0(dx)^2 (dx)^3 = G^2` and `(d^(5/2) Omega0'(dx))^2 x^5 = (9/4) G^2` are exact and d-free
(program `the_scaled_twist_profile_is_d_free`, `the_scaled_twist_derivative_is_d_free`).

**The frequency estimate R2s, DERIVED (new).** The round-4 leaf read R2s from note 185 sec 5. Here
it is derived from the centred-twist order **CTO** (the i2 leaf's theorem):

    (CTO)   p^3 omega = P(D(t)) (1 + r),   ||r||_{C^8(j,z)} <= C_r p^4,   P(D) = K I^-3 (rho/(2D))^(3/2),

with `C_r` free of `p` and `d`. This is the same object as `W = p^3 omega~` once the section
increment `omega` is identified with the graph increment `omega~` (a join: the graph `h` has
`|h| <= p^M <= p^4`, so the difference is inside the `O(p^4)`). The scaled profile is then

    W^(x) = d^(3/2) p^3 omega = d^(3/2) P(D(d x)) (1 + r)
          = G x^(-3/2) (1 + e) (1 + r),     |e| <= C_e p^2,

because `P(D) = Omega0(t)(1 + O(p^2))` with a d-free constant. Indeed `D/t = (1/I_inf^3)(1+u/2)/(1+u)^2`
with `u = p^2 t/I_inf = O(p^2 d)` and `I_inf = (-2E)^(-1/2) = 1 + O(p^2)`, and
`I^{-3} = (1+O(p^2))`; so `P(D)/Omega0(t) = (t/D)^(3/2) I^{-3} = (I_inf/(1+u/2))^(3/2) = 1 + O(p^2)`,
d-free. The exact
homogeneity `d^(3/2) Omega0(dx) = G x^(-3/2)` is the program's
`the_scaled_model_profile_is_G_x_to_the_minus_three_halves`; the product of two relative errors
`O(p^2)` and `O(p^4)` is a relative error `O(p^2)`
(`a_p_squared_relative_error_keeps_the_profile_within_p_squared_of_the_model`).

Then `W^_x = -(3/2) G x^(-5/2)(1 + s) + G x^(-3/2) s'` with `|s|, |s'| <= A p^2`; on `[2,5]` the
error is at most `G Q`, `Q = ((3/2)A + B) p^2`, and the model derivative has magnitude at least
`m^ = (3/2) G 5^(-5/2) = (3/2) G C5`. For `Q <= (3/4) C5` the error is at most `m^/2`, so

    |W^_x| >= m^/2 = (3/4) G C5 = mu^ > 0,        free of d

(program `the_scaled_twist_floor_is_d_free_given_the_centred_twist_order`). With this floor the
inverse-chart bounds are `sup|x_r| = nu/|W^_x| <= nu/mu^` and
`sup|x_lam| = |b^_lam|/|W^_x| <= eps* nu/mu^` (program
`the_scaled_twist_floor_gives_the_inverse_chart_derivative_bound`). **R2s and the twist floor are
now derived from CTO, not read from note 185 sec 5.** What remains read is CTO itself, and its
three reads U-A, CHART, SLOW-C8 (KEP-mean is derived in that leaf).

**The `C^4/C^5` chart bound.** The c4 leaf proves `||T||_{C^4} <= B(M, mu, d)` with `B` free of `p`,
by four hand inductions (Leibniz, Faa di Bruno, reciprocal, inverse recursion). Run on
`(lam, x, W^, tau^)` with the band `[2,5]`, the same proof gives `||T^||_{C^4} <= B^` with
`B^ = B(M^, mu^)` **free of `d` and `p`**, since the only inputs are `||W^||_{C^5} <= M^` and
`W^_x >= mu^` (both now d-free) and the band endpoints `2,5`. This is the c4 leaf in scaled
variables; the inductions are not re-run here.

**Window and band (exact).** The window `|r| <= 2` has half-width `4 nu/mu^` in `x` around `x* = 7/2`;
it lies in `[3,4]` iff `nu <= mu^/8`, a condition on `nu` alone (program
`the_window_is_a_condition_on_nu_alone`). Since `nu <= p^3` for `d <= 1`, it holds for all
`d in (0,1]` once `p^3 <= m^/16 > 3G/1792`, a mass-only bound `p_W`. Then `3d < t < 4d` implies
`2d < t < 5d`, with margin `d/2` (program `the_strip_window_lies_in_the_open_band`).

## 3. Readings E1 and E2: the exact return map and the d-uniform graph

**E1's form is proved; its estimates are consumed only through E2.** Note 184 sec 3 states: with
`x = (lambda, T)`, `T = t/p^12`, `y` the normal displacement in the eigenbasis at the point's own
`t`, divided by `p^12`, the exact return map on `|y| <= 1` over the working band is

    x_+ = F_0(x, y),      y_+ = D(x) y + r(x, y),      D diagonal,

with stable entries and reciprocals of unstable entries `<= 1 - kappa p^5`, the base increment
`F_0 - id` and the remainder `r` of `C^7` norm `O(p^9)`, `O(p^12)`, and `r(x,0)` of `C^7` norm
`O(p^N)` for every fixed `N`; the cut-off extension replaces `t` in the coefficients and increments
by a function equal to `t` on the working band, so at a point whose `t` is in the band the extended
map **is** the exact map. The *form* — the shear first slot, the diagonal normal part, the extension
— is algebra (Sections 5, 6), not a reading: `r` is defined by `r = omega~ - n - gamma0`, so
`lambda + omega~ = lambda + gamma0 + r` (mod 1) with no correction (program
`the_first_slot_of_the_graph_map_has_no_correction`). The *estimates* (the eigenvalue gaps and the
`O(p^9)`, `O(p^12)` norms) are the analytic content, sorry `scaled_exact_return`.

**The scaling to d-free.** Note 184 states the estimates with an `O_d` constant. The d-freeness is
**not** an automatic consequence: it is the re-scaling of note 185 sec 5, which replaces `t` by
`j = t/d` and the normal displacement by `eps^-12`, `eps = p d`, after which the base error through
order seven is `O(eps^9)`. Since `eps <= p`, `eps^9 <= p^9`; so the base error is `O(p^9)` with a
**d-free** constant. I record this as a reading of note 185 sec 5. The note's input is the frequency
estimate "the unscaled frequency has `C^8` norm `O(eps^-3)`". **This input is now derived, not read:**
`omega` is the increment in turns of the inner mean longitude, and `(5)` gives
`p^3 omega = P(D(t))(1+O(p^4))` with `P(D) = Theta(d^-3/2)` on the band, so
`omega = O(p^-3 d^-3/2)`. Writing `d = u^2`, the bound `omega <= C eps^-3 = C/(p^3 u^6)` is
`omega p^3 u^6 = (p^3 omega u^3) u^3 = C u^3 <= C`, i.e. `d^(3/2) <= 1` (program
`the_unscaled_frequency_is_O_eps_to_the_minus_three`). The earlier draft's `d^(9/2)/eps^3` was
`W^/p^3` with `W^` the chart profile, not this `omega`; there is no extra negative power of `d`.
What is **not** derived is the next step, "thus the base derivative minus the identity and higher
derivatives through order seven are `O(eps^9)`": the passage from a `C^8` frequency bound to the
normalized base error of the return map is note 185's hand argument, consuming the `O(p^12 xi^3)`
remainder of note 184 (its own "the terms ... cost `O(p^9)`"). What is used, and what the sibling
leaf E1' also states, is the **conclusion** `O(eps^9)`. **This is the single load-bearing
d-uniformity input**, and it remains the sorry `scaled_exact_return`.

**E2's iteration arithmetic, PROVED.** Note 184 sec 3 (and note 185 sec 5) states: the simultaneous
iteration

    h_new,s = (D_s h_s + r_s(.,h)) o f_h^-1,      h_new,u = D_u^-1 (h_u o f_h - r_u(.,h))

converges on graphs of `C^6` norm at most `p^M` to a `C^5` limit `h`, `|h| <= p^M`, `f_h` invertible,
solving both fixed-point equations. The new graph has `C^6` norm at most

    (1 - kappa p^5 + E) p^M + R,     E = base error, R = remainder at zero.

If `E <= kappa p^5/2` and `R <= (kappa p^5/2) p^M` then the ball `{|h| <= p^M}` is invariant and the
map contracts by `1 - kappa p^5/2` (program `the_ball_of_radius_p_M_is_invariant_and_contracting`,
`the_iteration_contracts_by_one_minus_half_kappa_p_fifth`). With the base estimate `E = C eps^9` and
`2 C p^4 <= kappa`, `E <= kappa p^5/2` (program
`the_base_error_in_the_epsilon_scale_is_below_the_gap`). So **E2 is d-uniform once its base estimate
is `O(eps^9)`**; the only open input is that estimate (sorry `scaled_graph_iteration`), which is the
open graph `S4(EXCL)`.

## 4. Reading S: Herman's theorem

Herman's theorem (Asterisque 144 VII 11.3 with 11.11 A.2): for a `C^1` diffeomorphism of
`A_1 = T x [-1,1]` with the intersection property, rotation number `gamma0`, and `phi` of `C^4` norm
at most the threshold, there is `psi in W^{3,2}(T)` and a `C^1` diffeomorphism `f` of `T` with

    F(theta, psi(theta)) = (f(theta), psi(f(theta))),     ||psi||_W <= 0.1925,   sup|psi| <= 0.0046.

The constants are **absolute**, hence free of `d`. The licensed pair is `(c1, C2) = (5, 0.154)` at
threshold `5 Gamma^2 = 5/16` (`Gamma = 1/4`), giving `||psi||_W <= 0.154*5/4 = 0.1925`; the task's
`(5.8, 0.081)` / `29/80` is **not licensed** (r3-k6-herman-constants-rewrite: `29/80` would need
statement L, false as a general claim about the Schauder map). The transport uses only
`(5, 0.154)` / `5/16`, and the earlier `0.1175` belonged to the unlicensed A.2 pair. Sorry
`herman_theorem_licensed_pair`. **Statement read, proof not read.**

Applying `S` to `F = Psi G Psi^-1` also needs `F` to have the **intersection property**
(exactness / zero flux). This is not an unused hypothesis: it is the cross-leaf read `J-flux` of
[h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) sections 9-10
(proved-conditional there), whose topology is
[r2-g4-stokes-intersection](r2-g4-stokes-intersection.md) steps 1-5 assembled in
[r3-k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md) and
completed in
[h4-k6-herman-intersection-topology-complete](h4-k6-herman-intersection-topology-complete.md);
this leaf lists it as the sorry
`intersection_property_of_the_exact_return_map`. The sibling
[h4-k6-herman-uniform-exact-transport](h4-k6-herman-uniform-exact-transport.md) lists the same
input as a sorry.

## 5. Reading BUD: the drift budget

In the scaled chart, with `W^ = a^ + b^`, the `r`-increment is

    phi = r_+ - r = nu^-1 [ W^(lam_+, x + tau^) - W^(lam, x) ]
        = nu^-1 [ tau^ Q^ + (b^(lam_+, x) - b^(lam, x)) ],     Q^ = integral of W^_x,

because the `a^` part cancels, exactly as in h43 sec 4. The single factor `nu^-1` is paid once
(program `the_twist_form_reduces_to_the_budget`). The derivative bounds use the c4 leaf's
`A_1..A_4 = 2, 5, 21, 169` and the split

    max over 1 <= i + j <= 4 of |d_r^i d_lam^j phi|  <=  A1 t4 + A2 (tl + be) / nu,

with `t4 = ||tau^||_{C^4}`, `tl = ||d_lam tau^||_{C^3}`, `be = ||b^||_{C^5}`, and `A1, A2` explicit
polynomials in `(M^, 1/mu^)` free of `p, d`. At `5/32 + 5/32 -> 5/16`: if `A1 t4 <= 5/32` and
`A2(tl + be) <= (5/32) nu` then the maximum is `<= 5/16` (program
`the_single_budget_makes_phi_small_d_free`). So the whole smallness of `phi` is the budget

  **(BUD)** `tau^` bounded in `C^5` on `I = [5/2,9/2]` uniformly in `d` (RD5), and
  `tl + be <= eps* nu` on the exponential range (SUP_lam).

Sorry `scaled_drift_and_lambda_budget`. This is note 185 (6), read in form; the exponents
`(b0, B, C_R)` are not extracted. The analytic remainder of the chart half is CTO (whence R2s), the
c4 leaf's four hand inductions, E1's base estimate, E2's convergence, and BUD. **CTO (with the c4
hand inductions), E1, E2 and BUD are the exact analytic remainder of the chart half.**

## 6. The transport, proved

Granted S (with its J-flux hypothesis), R (with R2s derived), E1, E2, BUD, the transport is shown;
every constant is d-free.

**6.1 The circle in `A_1`.** `C_psi = {(lambda, psi(lambda))}` is `F`-invariant by S, and a `C^2`
simple closed essential curve in `A_1`: `sup|psi''| < 0.0642`, `sup|psi'| < 0.0088` so
`f' = 1 + psi' > 0.99`, and `|psi| <= 0.0046 < 1 < 2` puts it in `A_1` and in the chart strip
`|r| <= 2` (programs `the_second_derivative_of_psi_is_bounded`,
`the_derivative_of_psi_is_small_so_f_prime_is_positive`,
`the_circle_lies_in_the_open_window_of_the_chart`). Its first component is the identity, so it is
essential. All d-free: Herman's constants are absolute.

**6.2 Gamma in the section.** Put `t(lambda) = T(lambda, psi(lambda))`. `T` is `C^5` (R), `psi` is
`C^2`, so `t` is `C^2`; `h` is `C^5` (E2). Thus `lambda -> (lambda, t(lambda), h(lambda, t(lambda)))`
is `C^2`, injective (first component `lambda`) and an immersion, so `Gamma = Phi(C_psi)` is a `C^2`
embedded circle in the section, in `M`, projecting degree one onto `lambda`, hence essential.

**6.3 `P`-invariance.** `F = Psi G Psi^-1` on `|r| <= 1` (R), so `G(Gamma_t) = Gamma_t` from S. For
`x` in the working band with `y = h(x)`, `x_+ = f_h(x) = F_0(x,h(x))`, E2 gives `y_+ = h(x_+)`: read
the stable fixed-point equation at `x_+ = f_h(x)` and the unstable one at `x` (program
`the_fixed_point_equations_give_invariance_of_the_graph`). Since `y` is measured in the eigenbasis at
the point's own `t`, the `z`-coordinate of the image is `z_*(t_+) + p^12 B(t_+)h(x_+)`. Hence
`P(x,h(x)) = (f_h(x), h(f_h(x)))` and `P(Gamma) = Gamma`. No iterate leaves the band (6.5), so the
cut-off of the extension is never used. (This is the only place E1/E2 are used, and only E2's
equations, not E1's norms, appear.)

**6.4 Rotation number.** The lift of the return on `Gamma` is
`lambda -> lambda + omega~(lambda,t(lambda)) = lambda + n + gamma0 + psi(lambda)`. Comparing with the
chart lift `lambda -> lambda + gamma0 + psi(lambda)`, the two differ by the integer `n` at every step,
so their rotation numbers differ by `n`. The chart rotation number is `gamma0 + m` with `m = 0`
(H1: `|m| <= 1.0067 ||psi||_W < 1/2`, program `the_lifted_rotation_number_is_n_plus_gamma_zero`). So
the section rotation number is `n + gamma0 = gamma0` (mod 1), irrational.

**6.5 The band and the oscillation.** `|psi| <= 0.0046 <= 2`, and `|r| <= 2` lies in `3d < t < 4d`
(Section 2), so `t` is in `(3d,4d)`, hence in `(2d,5d)`. For the oscillation, on an arc of length
`<= 1/2` the mean value theorem gives `osc x <= (1/2) sup|d_lam T^| + osc(r) sup|d_r T^|`, with
`osc r <= 2 sup|psi| <= 2*0.0046`. By R (derived) `sup|d_r T^| <= nu/mu^` and, from BUD,
`sup|d_lam T^| <= eps* nu/mu^`. Hence

    osc x <= (eps*/2 + 2*0.0046) nu/mu^ <= nu/mu^,     osc t = d osc x <= d nu/mu^ = C d nu,

`C = 1/mu^ = (4/3)G^-1 5^(5/2)` **absolute** (programs `the_oscillation_constant_is_below_one`,
`the_scaled_oscillation_is_at_most_nu_over_mu`, `the_t_oscillation_is_at_most_d_nu`). Since
`d nu = p^3 d^(5/2)`, the physical `t`-oscillation is `O(p^3 d^(5/2))`, d-free, and since `d <= 1`
it is `O(p^3)` with the same absolute constant (programs `the_half_power_of_d_is_at_most_one`,
`the_task_p3_oscillation_follows_from_the_d5_2_one`). This replaces the round-3 constant
`1/mu = 2/m_d`, which is `d^(5/2)` times the absolute `1/mu^`.

**6.6 The angle.** The chart leaves `lambda` untouched, and note 184 sec 3 defines `lambda` as the
eccentric longitude minus the linear eccentricity term of Kepler's equation, which is exactly the
mean longitude: with `(k8,h8) = (e cos w, e sin w)` and eccentric longitude `Fph`, Kepler's
`M = E - e sin E` gives `lambda = M + w = Fph - e sin(Fph - w) = Fph - k8 sin Fph + h8 cos Fph`
(program `the_regular_longitude_is_exactly_the_mean_longitude`), with `Fph`-derivative
`1 - e cos(Fph - w) >= 1 - e > 0`. So Herman's `theta` is the section's inner mean longitude in
turns, unscaled. Reading join: "inner elements" of note 184 are the osculating Kepler elements of
the inner pair.

## 7. The d-range, and the sharpened obstruction

The readings S (with J-flux), R (R2s derived), E1, E2 are d-free as stated; the only place a
`d`-loss can enter is
BUD and E2's base estimate. Both are decided by the **centred twist order** CTO and its no-pole
decision.

* **The base estimate must have no negative power of d (proved).** The gap is `kappa p^5`, d-free. A
  base error `C p^9` (d-free constant) is `C p^4 . p^5 <= (kappa/2) p^5` once `2 C p^4 <= kappa`, so
  it is beaten by the gap (program `a_d_free_base_error_is_beaten_by_the_gap`). But if the base error
  carried **one** negative power of d, `C p^9/h` with `h = exp(-a/p^3)`, then `C p^9/h >= kappa p^5`
  (program `one_negative_power_of_d_in_the_base_error_breaks_the_gap`, given `h kappa <= C p^4`,
  which holds for `p` small since `h = exp(-a/p^3)` is below every fixed power of p). So a single
  negative power of d breaks the contraction at `d = exp(-a/p^3)`. **There is no slack in the sign
  of the d-power**: note 184's `O_d(p^9)` is enough only if the `O_d` constant is d-bounded, which is
  exactly note 185 sec 5's `O(eps^9)`. This is the precise form of the obstruction.

* **No pole (the decision).** The centred twist error is `O(p^4)` with d-free constants: the
  correction `(W0 - W_f)/W_f = (e0 - e_f)cos(psi)/W_f` has numerator `O(p^4 d)` and denominator
  `W_f >= c d`, so the `d` cancels and **no `1/W` pole** appears (h4-k6-herman-i2-twist-error-decision
  sections 3-5, read). Then BUD holds on `exp(-a/p^3) <= d <= d0` once the exponents satisfy
  `b0 > a(B + 3/2)`, and the transport is d-uniform on the whole exponential range. The
  `O(p^4 + p^2 d)` and `O(p^4/d)` are one reference artefact and one chart (the physical `t_B`), not
  centred errors.

* **Pole (the obstruction).** If a correction carried `1/W`, it would be `C p^4/d`; the twist
  hypothesis needs it `<= mu^/4` with `mu^` d-free, so it fails once `d < 4 C p^4/mu^` (program
  `the_pole_breaks_the_twist_floor_below_p_to_the_fourth`). Since `exp(-a/p^3) <= p^4` for small `p`
  and `mu < 4C` (program `the_exponential_range_lies_below_the_threshold`), the exponential range
  would lie below the threshold: the chart would lose its twist floor, R2s would fail, and the
  barrier would not reach `exp(-a/p^3)`. **H6's claim would then genuinely fail on the exponential
  range**, and that failure must be carried to the parent (H6, then M1/B of
  [LEAF_B.md](../../LEAF_B.md)), not hidden.

The decision is the first case: the pole is absent (CT, read from the i2 leaf, proved-conditional on
U-A, CHART, SLOW-C8, with KEP-mean derived there). So the obstruction route **does not fire**; but it
rests on those reads, and this leaf records the alternative rather than asserting the decision
unconditionally.

## 8. The d-ledger: where each constant lives

| Quantity | Scaled bound | Free of `d`? | Source |
|---|---|---|---|
| `W^ = d^(3/2) p^3 omega~` profile | `W^ = G x^(-3/2)(1 + O(p^2))` | yes | **derived** from CTO |
| twist floor | `\|W^_x\| >= mu^ = m^/2 = (3/4)G 5^(-5/2)` | yes | **derived** from CTO |
| inverse chart `T^` | `\|\|T^\|\|_{C^4} <= B^` | yes | c4 leaf, scaled (hand) |
| `d_r T^` | `nu/\|W^_x\| <= nu/mu^` | yes | derived (exact + CTO) |
| `d_lam T^` | `\|b^_lam\|/\|W^_x\| <= eps* nu/mu^` | yes, given SUP_lam | BUD (read) |
| return map | `F_0 - id`, `r` of `C^7` norm `O(p^9)`, `O(p^12)` | yes (note 185 sec 5) | E1 (read) |
| normal part `D(x)` | `\|D_s\|, \|D_u^(-1)\| <= 1 - kappa p^5` | yes | E1 (read) |
| graph `h` | `\|h\| <= p^M`, `C^5` | yes | E2 (read) |
| `psi`, `f` | `\|\|psi\|\|_W <= 0.1925`, `sup\|psi\| <= 0.0046` | yes (absolute) | S (read) |
| window | `\|r\| <= 2` implies `3d < t < 4d` | yes | Section 2 (exact) |
| `t`-oscillation | `<= d nu/mu^ = p^3 d^(5/2)/mu^` | yes | Section 6.5 |

The exact rows are derived; the read rows (CTO, E1, E2, S, BUD, J-flux) are read with d-free
constants. The one place a `d` could re-enter — a negative power of d in E1's base estimate, or a
`1/W` pole in the centred twist — is the obstruction of Section 7, ruled out by CT and by note 185
sec 5.

## 9. What is proved, what is not

**Proved here (exact algebra, and the hand c4/transport/iteration arguments):**

1. The scaled dictionary: profile, derivative, binding, twist floor (Section 2), exact and d-free.
2. The two scalings agree: `nu = (p eps)^(3/2)`; `eps = p d <= p`.
3. The inverse-chart derivative identities and the strip/window (Section 2).
4. **R2s and the twist floor, DERIVED from CTO** (Section 2) — the new content.
5. **The frequency input `||omega||_{C^8} = O(eps^-3)`, DERIVED from (5)** (Section 3): it is
   `d^(3/2) <= 1` applied to `p^3 omega = Theta(d^-3/2)`, not a separate read. The passage from it
   to the base error `O(eps^9)` stays in the sorry `scaled_exact_return`.
6. The twist form `phi = nu^-1[tau^Q^ + Delta b^]` and the split-budget arithmetic (Section 5).
7. **The d-uniform graph iteration arithmetic** (Section 3): invariant ball and contraction once the
   base estimate is `O(eps^9)` — the new content.
8. The transport (Section 6): `Gamma` is a `C^2` embedded essential `P`-invariant circle in `M`, `t`
   in `(3d,4d)`, rotation number `n + gamma0`, oscillation `O(d nu) = O(p^3 d^(5/2))` with an
   absolute constant.
9. The d-range logic and the **sharpened obstruction** (Section 7): no negative power of d allowed.

**Not shown (seven named `sorry`):**

* `centred_twist_order` (CTO) — the i2 leaf's `p^3 omega = P(D)(1 + O(p^4))`, d-free `C^8`; R2s is
  derived from it. Its own reads: U-A, CHART, SLOW-C8 (KEP-mean derived there).
* `herman_theorem_licensed_pair` (S) — Herman's theorem; proof **not read**.
* `scaled_exact_return` (E1) — the analytic norms and eigenvalue/gap statements of note 184 sec 3
  (its *form* is proved).
* `scaled_graph_iteration` (E2) — the d-uniform graph `S4(EXCL)`; **open**, H6's weakest link.
* `scaled_drift_and_lambda_budget` (BUD) — RD5 and SUP_lam; open (note 185 (6), exponents not
  extracted).
* `centred_twist_has_no_pole` (CT) — the i2 no-pole decision; read.
* `intersection_property_of_the_exact_return_map` (J-flux) — exactness / zero flux of the exact
  return map on the working band (h4-k2-graph-full-band-exactness, proved-conditional there); a
  required hypothesis of S applied to `F = Psi G Psi^-1`, read in part.

**Status: reduced.** The transport is proved given the readings; R2s is now derived rather than read,
and the E2 iteration arithmetic is proved, so the open analytic core is exactly CTO (with its three
reads), the c4 leaf's four hand inductions, E1's base estimate `O(eps^9)`, E2's convergence, BUD, S,
and J-flux. Strict closure: **no** — E2 (`S4(EXCL)`) and BUD are open reductions, Herman's proof is
unread, and no second agent has checked the whole argument.

## 10. Joins no program checks, listed

CTO (the i2 centred-twist order, via U-A, CHART, SLOW-C8); the identification of CTO's
`omega` with the graph increment `omega~` (within `O(p^4)`, since `|h| <= p^M`); S (Herman); E1 (the
analytic norms and eigenvalues of note 184 sec 3); E2 (the d-uniform graph `S4(EXCL)`); BUD (RD5 +
SUP_lam); CT (no `1/W` pole, via U-A, CHART, SLOW-C8); J-flux (exactness / zero flux, hence the
intersection property, of the exact return map, via h4-k2-graph-full-band-exactness sections 9-10);
note 185 sec 5's re-scaling
`O_d(p^9) -> O(eps^9)`; the c4 leaf's four hand inductions and its `A_1..A_4 = 2,5,21,169`; the
reading that note 184's "inner elements" are the osculating Kepler elements of the inner pair; and
the textbook facts Kepler's equation and the angle-difference formula, Parseval and Cauchy-Schwarz
with `S2 <= 2`, `S4 <= 4/3`, the mean value theorem, "a degree-one circle map with positive
derivative is a diffeomorphism", and "a graph over `T` is simple, closed and essential in `T x R`".
The step E1 + E2 to `P(x,h(x)) = (f_h(x), h(f_h(x)))` is pure algebra (program
`the_fixed_point_equations_give_invariance_of_the_graph`). The area form, zero flux and the
intersection property are **used**, through the hypothesis of S applied to `F = Psi G Psi^-1`
(J-flux); they are not unused. No float run.

## 11. Checks run

    uv run totum three_bodies/leaves/h4-k6-herman-transport-d-free-constants.totum.py
    uv run totum --sorries three_bodies/leaves/h4-k6-herman-transport-d-free-constants.totum.py
    uv run ruff check three_bodies/leaves/h4-k6-herman-transport-d-free-constants.totum.py
    uv run ruff format --check three_bodies/leaves/h4-k6-herman-transport-d-free-constants.totum.py

Result: "not finished (46 theorems; resting 8 on sorry, 37 on assumptions)"; no false theorem.
`--sorries` lists exactly the seven named sorries above (the eighth "on sorry" is the collecting
theorem `the_lemma_h4_k6_herman_transport_d_free_constants`, which calls all seven plus the exact and
derived steps). `ruff check` prints "All checks passed!"; `ruff format --check` prints "1 file already
formatted". No other file was edited; the full-repo checks (pytest, `--sorries` on
`general_theorem.totum.py`) belong to the final judge and were not run.
