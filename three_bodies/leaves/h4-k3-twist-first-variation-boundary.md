# h4-k3-twist-first-variation-boundary: the boundary identity, HJ-REG derived from U-A, and the chart-blindness obstruction

Lemma `h4-k3-twist-first-variation-boundary` (serves core `k3-twist`, strategy S2, tractability 3/5).
Checks: [h4-k3-twist-first-variation-boundary.chem.py](h4-k3-twist-first-variation-boundary.chem.py).

**Status: proved-conditional, with a proved obstruction.** This pass keeps the exact boundary
identity and *goes past* the third pass in three ways: (i) it states the energy conjugate exactly:
the return time is `T = d sigma/d eps` (the **outer** energy) and the Hamiltonian flow time is
`T_E = d sigma/dE = T/rho`; `rho` is `O(1)` and carries no `p`- or `d`-power; (ii) it **derives** the
route's premise `HJ-REG` from `U-A` (no longer a read) and proves the sharp converse that one lower
`xi`-weight breaks it; (iii) it resolves `HJ-EXIST` as a theorem given one transversality read, and
proves the **obstruction**: the identity is chart-blind, so the pole question is exactly `U-A`. Six
reads remain (`CYC`, `TRANSVERSE`, `U-A`, `ROOT`, `N185-3`, `EXACT-CHI`); no second agent has read
this file, so nothing is strictly closed.

**The lemma, exactly.** Let `W` be the two-point characteristic function on the energy shell, `I`
the inner action conjugate to the inner angle `lambda`, `Delta lambda` the longitude increment over
one outer circuit, `T` the circuit (return) time, `T_E` the flow time of `E`, `E` the flow energy,
and `eps = H_out/rho` the outer energy (`H_out = rho B + U`; note 185). Define the **reduced (outer)
generating function**

    sigma := W - I Delta lambda  (= the outer circulation  int_gamma V.dY).

Then the Poincare-Cartan first variation gives

    T_E = d sigma / dE       (the E-variation, at fixed inner action and remaining data),
    Delta lambda = - d sigma / dI    (the I-variation, at fixed E and remaining data),

and, since `dE = rho d eps` at fixed `I`, the return time is `T := rho T_E = d sigma/d eps`. Both
`T_E` and `Delta lambda` are first partials of the single scalar `sigma`; the minus is the product
rule `d(I Delta lambda) = I d(Delta lambda) + Delta lambda dI`; nothing divides or differentiates a
true-anomaly factor `1/W = 1/(1 + e cos psi)`. That reduction is proved here. What is **not** free is the regularity that makes it useful (`HJ-REG`); section 4
*derives* it from `U-A`, and section 6 shows no route through the identity can do better.

## Joins made by reading (no program checks these)

* **CYC** (note 185 (1), note 183 (1), **read**): with `F` omitted the averaged Hamiltonian and the
  Liouville one-form are invariant under `lambda -> lambda + const`; `I` is conserved, `I_0 = I_1 = I`,
  and `W` depends on `lambda_0, lambda_1` only through `Delta lambda`.
* **TRANSVERSE** (note 185 section 3, **read**): the section `theta = theta_s` is transverse to the
  outer flow near the return graph, `dpsi/dchi in [1/2, 3/2]`. With it, `HJ-EXIST` is a theorem
  (section 5).
* **U-A** (note 185 (1), note 52 sections 1-4, **read**): `U = -<Psi> + O(p^12 xi^3) = p^6 xi^3 u`,
  `u` analytic in `xi = W/q0` on a fixed tube and jointly `C^9` in `(psi, t, z)` along the orbit with
  bounds free of `p` and `d`; `U` has no inner longitude.
* **ROOT** (note 185 (3)-(4), **read**): `e^2 = e0^2 - 2 p^4 W^3 u/(rho K q0^2)` defines a smooth root
  `e = e0 + p^4 W^3 g`, `g` `C^9`-bounded, free of `p` and `d`.
* **N185-3** (note 185 section 3, **read**): the slow state at fixed `psi` is `C^9` in `(t, z)` with
  `p`- and `d`-free bounds through `xi = 0`; the apsidal advance per circuit is `O(p^4)`.
* **EXACT-CHI** (note 185 section 3, **read**): `dchi/dtime = sqrt(K q0) p^3 xi^2` and
  `dpsi/dchi = 1 + O(p^4)`, i.e. `dtime/dpsi = q0^(3/2)/(sqrt(K) p^3 W^2)`. Exact kinematics.

Every one of these is listed at the foot of the program as a named `sorry`, so `--sorries` prints
exactly this list.

## 0. Setting and conventions

The F-free averaged system of notes 183 and 185 has Hamiltonian

    H0 = -1/(2 I^2) + rho B + U,                                                   (0.1)

with `lambda` the inner mean longitude and `I` its conjugate action. It is `lambda`-free (`CYC`): the
outer binding `B`, the tidal `U`, and the frame are `lambda`-free. Let `w` denote the remaining
section data and `E` the value of `H0`. The Liouville one-form is

    alpha = I d lambda + alpha_out + alpha_frame,   alpha_out = V.dY.              (0.2)

By the rotating-frame construction (note 183 section 2) `alpha_frame` carries no `d lambda`
component, so the coefficient of `d lambda` is exactly `I`.

**The outer energy, exactly.** Write `H_out := rho B + U`, so `H0 = -1/(2 I^2) + H_out`. Note 185
defines `D(t) = [-1/(2 I^2) - E]/p^2` and `t = (I - I_inf)/p^2`, `I_inf = (-2E)^(-1/2)`. Since
`E = -1/(2 I^2) + H_out` on the shell,

    H_out = - p^2 D(t)   exactly,   and   eps := H_out/rho = - p^2 D(t)/rho.       (0.3)

`D(t) = t (I + I_inf)/(2 I^2 I_inf^2) = d j g(j)` on the band `d <= t <= 6d`, `j = t/d in [1,6]`,
`g(0+) = 1/I_inf^3 > 0`, `g` smooth (note 185 section 4). So `D = Theta(d)`, `eps = Theta(p^2 d)`,
and `D'(t) = g + j g' = O(1)` `d`-free.

**The two charts.** The task's target lives in one of two section data sets: the **centred**
`t = (I - I_inf)/p^2`, `j = t/d`, and the **physical** `t_B = D_B = -rho B_phys/p^2`, with the exact
shift `D_B - D(t) = p^4 Theta` (note 185 (2), chart-split (Theta-exact)). Section 7 says how the
identity sees this.

## 1. The Poincare-Cartan first variation

**Lemma 1.1 (first variation).** Let `alpha` be the Liouville one-form of a smooth Hamiltonian flow
and `W(x0, x1; E)` the two-point characteristic function (the action of the energy-`E` orbit from
`x0` to `x1`, near a regular two-point configuration). Then

    dW = <alpha(x1), dx1> - <alpha(x0), dx0> + T_E dE,                              (1.1)

with `T_E` the time of flight (the flow time of `H0`; the return time `T = rho T_E` is fixed in
Lemma 3.1).

*Proof.* Write `S(x0, x1, tau)` for Hamilton's principal function (the action `int_0^tau L dt` of the
true path from `x0` at time `0` to `x1` at time `tau`). The endpoint differential of the on-shell
action is `dS = <p1, dx1> - <p0, dx0> - H d tau` (read; section 9). On a fixed-energy flow `H = E`,
so at fixed `x0, x1` this is `dS = <p1, dx1> - <p0, dx0> - E d tau`, with `p_i = alpha` contracted at
`x_i`. Define `W(x0, x1; E) := S(x0, x1, tau(x0, x1, E)) + E tau(x0, x1, E)`, where
`tau(x0, x1, E)` solves `dS/d tau = -E`. At fixed `x0, x1, E`,

    dW = dS + E d tau + tau dE = [<p1,dx1> - <p0,dx0> - E d tau] + E d tau + tau dE
       = <alpha(x1), dx1> - <alpha(x0), dx0> + T_E dE,   T_E = tau.                 (1.2)

The solve for `tau` needs `d^2 S / d tau^2 != 0`; this is the non-caustic condition, supplied by the
transversality of the section, join `TRANSVERSE`. `QED`

Program check: `the_boundary_identity_gives_t_and_minus_delta_lambda`,
`the_outer_covector_does_not_enter_the_energy_or_action_variation`.

## 2. The cyclic inner angle, the Legendre transform, and the energy conjugate

**Lemma 2.1 (the lambda-part is `I d(Delta lambda)`).** Assume `H0` and `alpha` are invariant under
`lambda -> lambda + const` (`CYC`). Then `I` is conserved, `I0 = I1 = I`, and `W` depends on
`lambda0, lambda1` only through `Delta lambda = lambda1 - lambda0`. Hence the `lambda`-part of (1.1)
is `I d(Delta lambda)`.

*Proof.* `dI/dt = -dH0/d lambda = 0`, so `I` is equal at the two endpoints. Rotating the orbit by
`lambda -> lambda + s` gives another orbit and leaves `int alpha` unchanged because `alpha` is
invariant. Hence `W` depends on the pair only through their difference, and the boundary term from
`I d lambda` is `I (d lambda1 - d lambda0) = I d(Delta lambda)`. `QED`

**Lemma 3.1 (boundary identity).** Define `sigma := W - I Delta lambda` as a function of the
coordinates `(E, I, w)` on the section, where `E` is the flow energy and `eps = H_out/rho` the outer
energy (0.3). Then

    d sigma = T_E dE - Delta lambda dI + beta,                                      (3.1)

with the partials at fixed `I` and fixed `E` respectively. Since `dE = rho d eps` at fixed `I` (0.3:
`H_out = rho eps`, `E = -1/(2I^2) + rho eps`), the return time is the `eps`-partial at fixed `I`:
`T := rho T_E = d sigma/d eps`. (The `I`-partial at fixed `eps` is `T_E/I^3 - Delta lambda`, not
`-Delta lambda`; the increment is the fixed-`E` partial.)

*Proof.* By Lemma 2.1, `dW = I d(Delta lambda) + T_E dE + beta` with `beta` the outer/frame boundary
one-form. By the product rule, `d(I Delta lambda) = I d(Delta lambda) + Delta lambda dI`. Subtracting,
`d sigma = T_E dE + beta - Delta lambda dI`. On the section `dE` and `dI` are independent 1-forms
(`dI = p^2 dt` is the `t`-direction, while `dE` has a `z`-component), so their coefficients in `d
sigma` are the two partials: `sigma_E = T_E`, `sigma_I = -Delta lambda` (fixed `E`). At fixed `I`,
`dE = rho d eps`, so `sigma_eps = rho T_E = T`. `QED`

Program checks: `the_boundary_identity_gives_t_and_minus_delta_lambda`,
`the_energy_conjugate_is_the_outer_energy_up_to_the_constant_rho`,
`the_legendre_transform_of_a_quadratic_action_is_minus_the_slope`,
`the_singular_factor_is_linear_and_degenerate_for_the_transform`.

**The conjugate is the outer energy, up to the constant `rho`.** `rho = O(1)` is a fixed constant of
the problem (an outer-mass ratio); it carries no `p`- or `d`-power. At fixed `I` the flow energy and
the outer energy differ by `dE = rho d eps`, so the return time is `T = d sigma/d eps = rho T_E` and
the flow time is `T_E = d sigma/dE = T/rho`. Every order count below uses `T`; the constant `rho`
changes no order. The third pass wrote `E` and `T_K` interchangeably; the exact statement is
`T = d sigma/d eps`, `T_E = d sigma/dE = T/rho`, `T_K = d PhiK/d eps` (section 3).

**The transform is a coordinate change, not a Hessian inversion.** On the F-free shell `I` is
conserved and `W` is affine in `Delta lambda` (`W = I Delta lambda + sigma`), so `d^2 W/d(Delta
lambda)^2 = 0` and a literal inversion of `I = dW/d(Delta lambda)` is degenerate. This does not
invalidate (3.1), whose proof never inverts: it treats `I` as one of the coordinates `(E, I, w)`.
The pure inner Kepler factor is genuinely degenerate (`sigma_K = W_K - I Delta lambda = 0`); the
outer action supplies the missing independent direction (section 8).

## 3. The exact split: the reduced action is the outer Kepler action plus a tidal remainder

**Proposition 3.1 (exact split).** `sigma = PhiK + Wred`, with

    PhiK = 2 pi K (-2 eps)^(-1/2) = 2 pi L,   L = K(-2 eps)^(-1/2),   Wred := sigma - PhiK,  (3.2)

the **exact outer Kepler action** over one revolution (`PhiK` is the `H`-part of `int V.dY`; the
angular part of the radial action cancels it, standard, `KEPLER-CLOSED` in the sibling leaf).

*Proof.* `sigma = int_gamma alpha_out` (the inner factor `I Delta lambda` is removed exactly by
Lemma 2.1; the model of section 9 realises it). Over one outer revolution the outer Kepler
circulation is `2 pi L` exactly; the remainder `Wred` is the tidal part. `QED`

**Proposition 3.2 (`PhiK` is `d`-singular).** `PhiK = Theta(p^(-1) d^(-1/2))`; a `d`-free `C^9`
bound on `PhiK`, and a fortiori on `sigma`, is impossible.

*Proof.* By (0.3), `PhiK = 2 pi K (rho/(2 p^2 D))^(1/2)`, so `PhiK^2 p^2 D = (2 pi K)^2 rho/2`, an
`O(1)` constant; with `D = d j g` this is `PhiK^2 p^2 d (j g) = (2 pi K)^2 rho/2`. Hence
`PhiK = Theta(p^(-1) d^(-1/2))`, and one `t`-derivative is `Theta(p^(-1) d^(-3/2))`. `QED`

Program checks: `the_reduced_action_splits_into_the_explicit_kepler_part_and_a_tidal_remainder`,
`the_explicit_kepler_part_is_d_singular_so_the_c9_premise_is_about_the_remainder`.

**Proposition 3.3 (Kepler return time).** `T_K := d PhiK/d eps = 2 pi K (-2 eps)^(-3/2) = Om p^(-3)`,
`Om = 2 pi K (rho/(2D))^(3/2) = Theta(d^(-3/2))`, and `T_K > 0`.

*Proof.* Differentiate (3.2): `d PhiK/d eps = 2 pi K (-1/2)(-2 eps)^(-3/2)(-2) = 2 pi K
(-2 eps)^(-3/2)`. With `-2 eps = 2 p^2 D/rho`, `T_K = 2 pi K (rho/(2 p^2 D))^(3/2) = Om p^(-3)`. `QED`

**Consequence.** `T = d sigma/d eps = T_K + Wred_eps`: the whole `p^(-3) d^(-3/2)` size of `T` is
carried by the explicit `T_K`, and `Wred` contributes only a correction. The third pass's transfer,
which attributed the `d`-singularity to `sigma`'s "regularity", confused the two. Program checks:
`the_kepler_return_time_is_p_minus_three_d_minus_three_halves`.

## 4. `HJ-REG` derived from `U-A`, and the sharp converse

The analytic premise the identity needs is the regularity of the **tidal remainder** `Wred`, not of
`sigma` (Prop 3.2). This section **derives** it from `U-A`; it is not a separate read.

**Theorem 4.1 (`HJ-REG` from `U-A`).** Given `U-A`, `EXACT-CHI`, `ROOT`, `N185-3`, the tidal
remainder satisfies

    Wred = p^3 s,   s = s(t, z) of class C^9 on the fixed tube,  d-free:  |d^k s| <= C_k,  (4.1)

equivalently `|d^k_{(t,z)} Wred| <= C_k p^3` for `k <= 9`.

*Proof.* By the first variation (Lemma 1.1 applied to the perturbing Hamiltonian `U`), the outer
action shift is `Wred = -(1/(2 pi rho)) int_0^T U dt` up to a `p^4`-relative second-order term
(sibling `hj-action-regularity` section 4.1). Parametrize the outer orbit by its eccentric anomaly `E`, with `R = a(1 - e cos E)`,
`dt = (1 - e cos E) dE/n`, `n = (2 p^2 D/rho)^(3/2)/K`, and the exact true-anomaly relations
`W = 1 + e cos psi = (1 - e^2)/(1 - e cos E)`, `dE/d psi = (1 - e^2)^(1/2)/W`. Substituting the
`U-A` form `U = p^6 (W/q0)^3 u` and using `1 - e^2 = 2 q0 D/(rho K)`:

    U dt = p^6 (1-e^2)^3 u dE /(q0^3 n (1 - e cos E)^2)
         = p^6 (1-e^2)^(3/2) W u/(q0^3 n) d psi
         = p^3 W u/(sqrt(K) q0^(3/2)) d psi,                                      (4.2)

the `(1-e^2)` powers cancelling exactly (the change-of-variable identity
`(1-e^2)^3/u^2 . dE/d psi = (1-e^2)^(3/2) W`) and the `D` cancelling in `(1-e^2)^(3/2)/n =
q0^(3/2)/(p^3 sqrt(K))`. Hence

    s = -(1/(2 pi rho sqrt(K))) int_0^{2 pi} W u/q0^(3/2) d psi,                   (4.3)

an integral over the **fixed** cycle `[0, 2 pi]` of the integrand `W u/q0^(3/2)`: one power of `W`
(bounded above by `2`), times the `C^9` coefficient `u/q0^(3/2)` with `d`-free bounds. Its
`(t,z)`-derivative at fixed `psi` is `[(d_t W) u + W d_t u]/q0^(3/2) + ...` with
`d_t W = (d_t e) cos psi` and `d_t e = O(1)` (`ROOT`, `N185-3`); `cos psi` is a fixed function of the
integration variable, so no `(t,z)`-derivative is spent on the limit and none loses a `d`-power.
Inductively `s` is `C^9` `d`-free. The circuit advances `psi` by `2 pi + delta`, `||delta||_{C^8} <=
C p^4` (`N185-3` (e)); the sliver changes `s` by `O(p^4)` absolute and `d_t s` by `O(p^4)`, so
`Wred` changes by `O(p^7)` and its `eps`-derivative by `O(p^7)/O(p^2) = O(p^5)`, which is `O(p^8
d^(3/2))` relative to `T_K` — below `p^4`, so (4.1) is unaffected. No `1/W` is divided: `W` occurs
only as a multiplicative factor and as the argument `xi = W/q0` of the analytic `u`, and `W u -> 0`
as `W -> 0`. `QED`

Program checks: `the_exact_kepler_change_of_variable_cancels_the_one_minus_e_squared_powers`,
`the_tidal_prefactor_is_p_cubed_with_the_d_cancellation`, `the_reduced_action_keeps_the_d_free_c9_bound`.

**Lemma 4.2 (the increment is the binding constraint).** `Delta lambda = T/I^3 + delta lambda` with
`delta lambda = int_0^T (dU/dI) dt` (since `d lambda/dt = dH0/dI = 1/I^3 + dU/dI` and `I` is
constant). The dominant part of `dU/dI` is `p^4 xi^(k-1)` for a tidal coefficient of `xi`-weight `k`
(the `I`-derivative of the slow data costs `p^(-2)`, the `xi`-part gives `xi^(k-1)`). Hence

    (dU/dI) dtime/d psi = p u_k W^(k-3) q0^(5/2-k)/sqrt(K).                          (4.4)

So the increment integrand is bounded (`W^0`) at `k = 3` (`U-A`) and carries a `1/W` at `k = 2`,
while the **time** integrand `U dtime/d psi = p^3 u_k W^(k-2) q0^(3/2-k)/sqrt(K)` is bounded already
at `k = 2`. Since `HJ-REG` needs *both* `T` and `Delta lambda` regular, the threshold is `k >= 3` —
exactly `U-A`. Program checks: `the_reduced_integrand_is_bounded_at_weight_three`,
`the_increment_integrand_is_bounded_at_weight_three`.

**Theorem 4.3 (sharp converse; the pole).** Suppose the tidal coefficient had a lower `xi`-weight:
at `k = 1`, `U = p^6 xi u_1`, the time integrand is `p^3 u_1 sqrt(q0)/(sqrt(K) W)`, a single `1/W`; at
`k = 2`, the increment integrand is `p u_2 sqrt(q0)/(sqrt(K) W)`. In either case the exact cycle
integral `int_0^(2 pi) d psi/W = 2 pi (1-e^2)^(-1/2)` diverges as `d -> 0`: since `1-e^2 = 2 q0
D/(rho K) = Theta(d)`, it is `Theta(d^(-1/2))`, unbounded (`W = 1 + e cos psi` is `O(d)` at the
apocentre, on a `sqrt(d)`-wide band). So `s` is unbounded and (4.1) fails. Hence (4.1) holds **iff**
the tidal coefficient has `xi`-weight `>= 3`; `U-A` (weight `3`) supplies it, and the requirement is
exactly the weight, not merely "no negative power of `xi`": a weight-`2` correction is a *positive*
power of `xi` yet still breaks the premise. Program checks:
`a_weight_one_correction_makes_the_time_integrand_a_pole`, `a_weight_two_correction_poles_the_increment`.

**Corollary 4.4 (corrected transfer).** Given (4.1) and the exact split (3.2), the return time and
the increment split as

    T = T_K (1 + R),   R = Wred_eps / T_K,                                          (4.5)
    Delta lambda = Delta lambda_K (1 + R'),   Delta lambda_K := T_K/(rho I^3),   R' = -Wred_I/Delta lambda_K,  (4.6)

and both relative errors are `d`-free `C^8` in `(j, z)`:

    ||R||_{C^8(j,z)} <= C p^4,    ||R'||_{C^8(j,z)} <= C p^4.                       (4.7)

*Proof.* At fixed `I` the `eps`-direction is `d/d eps = -(rho I_inf^3/p^2) d/dt` (with `dI_inf/d eps
= rho I_inf^3`), and at fixed full energy `E` the `I`-direction is `d/dI = (1/p^2) d/dt`. So
`Wred_eps = -(rho I_inf^3/p^2) p^3 s_t = -rho I_inf^3 p s_t` and `Wred_I = p s_t`, both `O(p)`
`d`-free by (4.1). With `T_K = Om p^(-3)`, `Om = Theta(d^(-3/2))`, this gives `R = -rho I_inf^3 p^4
s_t/Om = O(p^4 d^(3/2)) <= O(p^4)` and `R' = -rho I^3 p^4 s_t/Om = O(p^4)`, using `d <= d_0 <= 1`
and `rho = O(1)`. Each `j`-derivative is `d` times a `t`-derivative, and `Om^(-1) = Theta(d^(3/2))`
with `d`-free derivatives, so (4.7) holds in `C^8(j, z)`. `QED`

(4.7) is the content of (CS1)/(CS1') of
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md). Program checks:
`the_tidal_remainder_energy_variation_gives_the_relative_return_time`,
`the_tidal_remainder_action_variation_gives_the_relative_increment`.

**The boundedness of `u` is the single input.** The change of variable (4.2) is exact and has
parameter-free limits (both ends are the orbit's own periapsis/apocentre cycle), so it takes no
endpoint derivative and cannot fail; but its input `u` (bounded analytic on the physical range) is
`U-A`, read from notes 185 and 52. `HJ-REG` is therefore a *theorem* given `U-A`, not an independent
read; and `U-A` is the same averaged-model input the `psi`-clock route's `SLOW` needs.

## 5. `HJ-EXIST`: the two-point function exists and is smooth

**Theorem 5.1 (`HJ-EXIST`, given `TRANSVERSE`).** In the F-free setting, near the return graph the
two-point characteristic function `W(t, z; j)` of Lemma 1.1 exists and is `C^9` in `(t, z)`,
uniformly in `p` and `d`.

*Proof.* Over exactly one revolution in position variables the two-point Kepler problem is a **fold**
at the apsidal line, so a plain implicit-function reading is degenerate. Write the action in
Delaunay variables: the F-free return map is `(lambda, J) -> (lambda + 2 pi + O(p^4), J + O(p^4))`
(Prop 3.1-3.3), a composition of maps close to the identity torus translation. The non-caustic
condition `d^2 S/d tau^2 != 0` of Lemma 1.1 is exactly `dpsi/dchi` bounded away from `0`, which is
`TRANSVERSE` (`dpsi/dchi in [1/2, 3/2]`). The inverse function theorem in Delaunay variables then
gives the unique nearby boundary orbit and the smooth generating function; the derivative bounds are
those of the variational flow, `N185-3` (a) at fixed `psi`. `QED`

So `HJ-EXIST` is no longer a read of a textbook theorem: it is reduced to the single transversality
read `TRANSVERSE` (plus the standard inverse function theorem and `N185-3`).

## 6. The precise obstruction: the identity is chart-blind

**Theorem 6.1 (obstruction).** Let `sigma` be the F-free circuit action. The boundary identity
`T = d sigma/d eps`, `Delta lambda = -d sigma/dI` holds with this same scalar `sigma` whichever chart
names the section datum, because `sigma` is evaluated on the orbit and a chart is only a coordinate
on the section. Therefore:

1. **Consistency with both forms.** If `U-A` holds, `HJ-REG` holds (Thm 4.1), `sigma =
   PhiK(1 + O(p^4))` and the differentiated error is `O(p^4)` in the centred chart. Read at the
   physical point `t_B = D_B`, the same `sigma` gives `O(p^4/d)` (Prop 7.1). The identity is
   satisfied identically in both readings.
2. **No preference.** No argument that factors the exact Kepler action `PhiK` and reads `T`,
   `Delta lambda` off the first variation can prefer one bound over the other: the only inputs are
   `sigma`, `PhiK`, and the chart, and the chart enters only through the composition of section 7.
3. **The decision is `U-A`.** The `O(p^4)` bound in the centred chart is *equivalent* to `HJ-REG`,
   which is *equivalent* to the tidal coefficient having `xi`-weight `>= 3` (Thm 4.1, 4.3), i.e.
   exactly `U-A` (note 185 (1) / note 52). Hence the first-variation route transfers the core
   question to `U-A` unchanged; it is conditionally equivalent to the `psi`-clock route and cannot
   settle obligation (1) on its own.

*Proof.* (1) is Prop 3.1-3.3 with Thm 4.1 and Prop 7.1. (2) is the fact that the identity of
Lemma 3.1 is a general symplectic statement (Lemma 1.1) whose only dynamical content is the split
Prop 3.1 and the regularity Thm 4.1; both are chart-independent. (3) is Thm 4.1 (sufficiency) with
Thm 4.3 (necessity: a lower `xi`-weight breaks the premise). `QED`

**What the identity does supply.** Unconditionally, it is the reduction "one scalar governs both `T`
and `omega`": `T` and `Delta lambda` are the two first partials of one scalar `sigma`, so the twist is
`d(Delta lambda)/dj = -(d/dj) d sigma/dI`, a **second** derivative of one scalar, not a derivative of
a `psi`-integrand. That structural simplification is real; it is what makes `HJ-REG` a statement
about one object. It is not an independent proof of `HJ-REG`.

## 7. Chart and frame terms, and every `d`-dependent derivative

**Proposition 7.1 (chart dichotomy, exact).** `sigma` is a scalar on the centred section `(t, z)`,
and a `j`-derivative is `d` times a `t`-derivative with `d <= 1`, so `Wred`'s `d`-free `C^9` bound is
a `d`-free `C^8(j, z)` bound on the relative errors (section 6). The **physical** chart evaluates the
same orbit at `t_B = D_B`. By the exact shift `D_B - D(t) = p^4 Theta` the relative shift is
`x = p^4 Theta/D`; with `D = d j g` this is `x d = p^4 Theta/(j g)`, so `x` is comparable to
`p^4/d`. The twist responds through `D^(-3/2)`, i.e. the factor `(1 + x)^(3/2)`, squeezed by

    1 + (3/2) x <= (1 + x)^(3/2) <= 1 + (3/2) x + (3/8) x^2,   x >= 0.               (7.1)

So the centred error is `O(p^4)`, the physical error is the attained `O(p^4/d)`, and below
`d < p^4 theta_m/12` the physical band maps to centred `t < 0`, disjoint from H6: the `O(p^4/d)`
form is vacuous over most of the H6 range. Program checks:
`the_identity_is_the_same_scalar_read_in_either_chart`,
`the_chart_ratio_is_squeezed_so_both_forms_are_consequences_of_the_identity`.

**Against `Omega_0(t)`.** The exact prefactor is `P(D(t)) = c(t) Omega_0(t)`,
`Omega_0(s) = K(rho/(2s))^(3/2)`, `c(t) = I_inf^(3/2)(1 + p^2 t/(2 I_inf))^(-3/2)`, whose
`j`-log-derivative is `O(p^2 d)`. That is the whole of the round-2 `O(p^4 + p^2 d)`: the
`j`-derivative of a **reference scalar**, not a correction to the twist. Program check:
`the_p2d_term_is_the_reference_scalar_not_a_correction`.

**Every `d`-dependent derivative.** `d` enters only through `t = d j` (in `e0`, `D`) and through the
frozen floor `W_f >= c d` (used in relative form). A `j`-derivative is `d` times a `t`-derivative,
and `d <= d_0 <= 1`, so `d^k <= 1` at every order; the operators in (1.1)-(3.1) create no `1/d` (the
only divisions are by structure constants `I >= 1/2`, `q0 >= 1/2`, `sqrt(K)`, `D' in [1/2, 2]`). All
`d`-accounting is in `Wred`'s `C^9` bound, which is `d`-free. Program check:
`a_j_derivative_is_d_times_a_t_derivative_and_at_most_as_large`.

**Frame term.** `alpha_frame` has no `d lambda` component (section 0), so it enters `beta` and the
`w`-directions only, never `T = sigma_eps` or `Delta lambda = -sigma_I`. Its per-circuit size
`-(3 pi nu/4) p^4 + O(p^5)` is `O(p^4)` absolute, relative `p^7 d^(3/2) <= p^4` against the circuit
action; it is a `w`-term in `beta`, covered by `Wred` and `HJ-REG`, and it is `O(p^4)` in the frame
rate (the frame terms cancel in `psi` exactly, `N185-3`).

**`F` restored.** With `F` in (0.1) the F-free identity is unchanged in form; `F` enters as a first
variation shift of the same reduced scalar, `delta_F sigma = -int_0^T F dt + O(F^2)`, i.e. a shift of
`Wred` covered by the same `HJ-REG`. The chart question does not arise: note 185 (6) compares the two
maps in the same coordinates.

## 8. Models

`sigma = W - I1 Delta lambda` is the **outer action** over one outer revolution, for any integrable
outer law. Two closed-form models check that both first variations hold exactly and fix the signs and
the normalisation `T = d sigma/d eps`. Both models take `rho = 1`, so there `T_E = T` and
`d sigma/dE = d sigma/d eps`; in the physical case `T = rho T_E` (Lemma 3.1).

**Outer Kepler model (the physical law).** Actions `I1` (inner), `I2` (outer),
`h1 = -1/(2 I1^2)`, `h2 = -1/(2 I2^2)`, `E = h1 + h2`; frequencies `w1 = 1/I1^3`, `w2 = 1/I2^3`. Fix
`lambda2 = 0`; the data are `(I1, I2)`. One outer revolution takes `T = tp I2^3`, the inner angle
advances `Delta lambda = w1 T = tp I2^3/I1^3`, the circuit action is `W = I1 Delta lambda + tp I2`,
and

    sigma = W - I1 Delta lambda = tp I2 = PhiK,   Wred = 0.                          (8.1)

Both first variations hold exactly: at fixed `I1`, `dE = I2^(-3) dI2` and `d sigma = tp dI2 = tp I2^3
dE`, so `d sigma/dE = T`; at fixed `E`, `d sigma = tp dI2 = -(tp I2^3/I1^3) dI1`, so
`d sigma/dI1 = -Delta lambda`. Program checks:
`the_outer_kepler_two_angle_model_makes_sigma_the_outer_kepler_action`,
`the_outer_kepler_two_angle_model_energy_variation_gives_the_return_time`,
`the_outer_kepler_two_angle_model_inner_action_variation_gives_minus_the_increment`.

**Harmonic model (an independent check).** Same, with `h2 = b I2^2/2`: `sigma = tp I2` still,
`T = tp/(b I2)`, `Delta lambda = tp a I1/(b I2)`, and both first variations hold. Program checks:
`the_two_angle_model_makes_the_reduced_action_the_outer_action`,
`the_two_angle_model_both_first_variations`.

The models are the case `Wred = 0` of (3.2); the physical case has `Wred = p^3 s` nonzero (Thm 4.1).
They verify the identity, the signs and the normalisation; they are not the physical twist problem and
prove nothing about `HJ-REG`.

## 9. Sources, and read status

* **Note 185** sections 1 to 6, equations (1) to (6). **Read in this pass** (in the worktree). Used
  for (0.1), (0.3), the section, the band and `j`, `U-A`, `ROOT`, `N185-3`, `EXACT-CHI`, and the
  width threshold. Its section 3 ("division by the `chi` rate thus leaves a factor `xi` in every
  perturbation") is the sentence Thm 4.1 makes precise as the `xi`-weight of the coefficient.
* **Note 183** sections 1 to 3. **Read in this pass.** Used for the frame `(f, g, m)`, the section,
  and the `lambda`-cyclicity (`CYC`).
* **Note 52** sections 1 to 4. **Read** (through the sibling `hj-action-regularity`): the source of
  the analyticity and joint smoothness of `u`, the content of `U-A`.
* **CCNY graduate-mechanics Lecture 19, "Hamilton-Jacobi Theory"** (fetched and **read**): the
  endpoint differential `dA = p^T dq - H dt` and `t + beta_E = dW/dE`. The read source for Lemma 1.1.
* **UCSD physics200a notes, chapter 15** (fetched and **read**): independently `dS = p_sigma
  dq_sigma - H dt` and the reduction `S = W(q, Lambda) - Lambda t`.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md), **read**; (CS1),
  (CS1') and its SLOW/N185-4/ETA_SMOOTH/G6 sorries, used in section 4.
* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md), **read**; the exact shift and the squeeze of
  section 7.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md),
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md), **read**; `N185-3`, `ROOT`.
* [h4-k3-twist-hj-action-regularity](h4-k3-twist-hj-action-regularity.md), **read**; its `delta Phi =
  p^3 s`, its exact eccentric-anomaly change of variable, and its section 5 conclusion ("the action
  route is the same certificate in a different language"). Theorem 4.1 restates its derivation for
  *this* leaf's premise; Lemma 4.2/Thm 4.3 correct the failure threshold (`k = 3`, not the weight
  `2` its section 5.1 named).
* [h4-k3-twist-scaled-two-point-action](h4-k3-twist-scaled-two-point-action.md),
  [h4-k3-twist-forced-action-tail](h4-k3-twist-forced-action-tail.md),
  [h4-k3-twist-action-interface-verification](h4-k3-twist-action-interface-verification.md),
  **read**; they read this leaf's Lemma 1.1 / Lemma 3.1 and use `T = d sigma/d eps`,
  `Delta lambda = -d sigma/dI` and the corrected transfer directly, so those interfaces are kept unchanged.
* **Notes 95, 100, 129, 186, 187 and the other k3 leaves: not opened in this pass.** Nothing here
  rests on them beyond the named joins.
* **Textbook left unwritten:** the inverse function theorem in Delaunay variables (`HJ-EXIST`); the
  closed form of the outer Kepler action (`KEPLER-CLOSED`); the exact cycle integral `int_0^(2 pi)
  d psi/W = 2 pi (1-e^2)^(-1/2) = Theta(d^(-1/2))` (Thm 4.3), which chemlean cannot carry (no
  integrals).
* **No paper is used. No float run is made.** No number here is a float.

## 10. Joins and named sorries

Every join is a read in the program (`--sorries` lists exactly these six): `CYC`, `TRANSVERSE`,
`U-A`, `ROOT`, `N185-3`, `EXACT-CHI`, as stated at the top. Everything else here (Lemma 1.1, Lemma
2.1 given `CYC`, Lemma 3.1, Props 3.1-3.3, Thm 4.1, Lemma 4.2, Thm 4.3, Thm 5.1 given `TRANSVERSE`,
Thm 6.1, Prop 7.1, and the models) is proved here; none is a `sorry` or a read.

## 11. What is proved, what is conditional, what is open

| Item | Status |
|---|---|
| First variation (1.1) | proved here from the read endpoint differential |
| `lambda`-part is `I d(Delta lambda)` (Lemma 2.1) | proved here given `CYC` |
| `sigma = W - I Delta lambda`, `d sigma = T_E dE - Delta lambda dI + beta` (3.1) | proved here (exact), `T = rho T_E` |
| `T_E = d sigma/dE`, `T = d sigma/d eps` (fixed `I`), `Delta lambda = -d sigma/dI` (fixed `E`) | proved here (exact) |
| Exact split `sigma = PhiK + Wred`; `PhiK = tp K(-2 eps)^(-1/2)` (3.2) | proved here given (0.3), `KEPLER-CLOSED` |
| `PhiK = Theta(p^-1 d^-1/2)`, so `HJ-REG` is about `Wred` (3.2) | proved here (chemlean) |
| `T_K = d PhiK/d eps = Theta(p^-3 d^-3/2)` (3.3) | proved here (chemlean) |
| `HJ-REG`: `Wred = p^3 s`, `s in C^9(t,z)` `d`-free (4.1) | **derived here** from `U-A`, `EXACT-CHI`, `ROOT`, `N185-3` |
| increment is the binding constraint; threshold `xi`-weight `>= 3` (4.4) | proved here (chemlean) |
| sharp converse: weight `1`/`2` gives a `1/W`, `HJ-REG` fails (Thm 4.3) | proved here (chemlean + hand integral) |
| `HJ-EXIST` (two-point function exists, `C^9` smooth) | **proved here** given `TRANSVERSE` (Thm 5.1) |
| Obstruction: the identity is chart-blind, cannot decide `O(p^4)` vs `O(p^4/d)` (Thm 6.1) | proved here |
| Chart dichotomy `O(p^4)` (centred) / `O(p^4/d)` (physical) (7.1) | proved here (chemlean) |
| `CYC`, `TRANSVERSE`, `U-A`, `ROOT`, `N185-3`, `EXACT-CHI` | read |
| The pole question (obligation (1) of k3) | **open**, and now exactly `U-A` (Thm 6.1) |
| A second agent's check of this argument | **not done** |

**Strict closure: no.** The identity, its sign, the exact split, the derivation of `HJ-REG` from
`U-A`, the resolution of `HJ-EXIST`, the obstruction and the models are proved. But six reads remain,
`HJ-REG` is not independent of `U-A` (so the route is not independent of the `psi`-clock route), and
no second agent has checked the argument. So this leaf closes no H node. It supplies the step the
interface audit names ("the Legendre transform itself is not written") and proves the precise
obstruction that the route cannot decide the core question; it does not supply `S`, `T2` or `T3`.

## 12. Checks run

```
F=three_bodies/leaves/h4-k3-twist-first-variation-boundary.chem.py
uv run chemlean $F; uv run chemlean --sorries $F; uv run ruff check $F; uv run ruff format --check $F
```

The first prints `not finished (27 theorems; resting 1 on sorry, 25 on assumptions)`; exit 0, no
theorem failed. The second lists exactly `CYC`, `TRANSVERSE`, `U-A`, `ROOT`, `N185-3`, `EXACT-CHI`.
The program checks the scalar and differential algebra; the split and the `d`-singularity of `PhiK`;
`T_K = Theta(p^-3 d^-3/2)`; the Kepler change of variable and the `D`-cancellation; the time and
increment integrands at weight `3` and the poles at weight `1`/`2`; the chart squeeze and the `p^2 d`
reference scalar; both models and both first variations. It uses no float; `ruff` is clean. I did not run the test suite or `general_theorem.chem.py --sorries` (final-judge scope).
