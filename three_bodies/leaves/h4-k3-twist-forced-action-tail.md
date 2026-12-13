# h4-k3-twist-forced-action-tail: the forced tail as the first variation of one action

Lemma `h4-k3-twist-forced-action-tail` (serves `k3-twist`, kind new-math, tractability 4/5).
Checks: [h4-k3-twist-forced-action-tail.chem.py](h4-k3-twist-forced-action-tail.chem.py).

**Status: proved-conditional; not strictly closed.** Restoring the exponentially small tidal term `F`
to the F-free averaged Hamiltonian `E_0 = -1/(2 I^2) + rho B + U`, the **reduced two-point action**
`sigma` gains a first variation equal to the perturbation integrated once along the F-free circuit;
its `C^8(lambda, j, z)` norm is bounded by `C eps^{-B} exp(-b0/p^3)`, `eps = p d`. Hence the circuit
map differs from `P0` by that bound; the H64 width exponent needs note 185's `a (B + J + 10) < b0`,
the twist scale `p^{-3} d^{-3/2}` the sharper `a (B - 3/2) < b0`; and there is **no exponential of the
physical period**. This reduces `G6` to a first-variation bound conditional on `U-A` and
`NOTE52-S3`, fixing obligation (5) of the k3 audit.

This pass makes five corrections to the previous attempt, and a review round repaired three further
defects: the energy conjugate (`T = d sigma/d eps`, `T/rho = d sigma/dE`), the `1/(2 pi rho)`
normalisation of the first variation, and the `O(1)` (not `O(p)`) `theta` row with its fixed Gronwall
constant.

1. **The exact split (section 3) is corrected.** `W = I Delta lambda + Phi_K + Wred` for the **full**
   action, `sigma = W - I Delta lambda = Phi_K + Wred` for the **reduced**, with
   `Phi_K = 2 pi K (-2 eps)^{-1/2} = O(p^{-1} d^{-1/2})`; the previous attempt wrote the split of `W`
   as if it were of `sigma`. Matches the boundary leaf Prop 3.1 / (3.2); the F-restoration shifts `Wred`.
2. **The naive `A_0 = 2 pi I + (slow)` split is refuted (section 3).** The inner part of the **full**
   action `W` is the winding `I Delta lambda = T/I^2 + I dl = O(p^{-3} d^{-3/2})`, not `2 pi I = O(1)`.
3. **The pivot is *reduced to* `U-A`, not discharged (section 7).** The exact cancellation
   `xi^3 . (clock xi^{-2}) = xi^{>=0}` is shown, but its *content* is the bounded coefficient `U-A` (a read).
4. **The value bound is sharpened (section 5).** The exact Kepler mean
   `int_0^{2 pi} W^3 (1 - e cos E) dE = 2 pi (1-e^2)^{3/2}` gives `int F dt = O(p^{-3}) exp(-b0 u)`,
   `d`-**free**; the cruder `T sup|F| = O(p^{-3} d^{-3/2}) exp(-b0 u)` is still `<= eps^{-3} exp(-b0 u)`.
5. **The obstruction is made precise (section 12).** `NOTE52-S3`, the exponential with a *fixed* rate,
   is **irreducible**: a fixed number of normal-form steps is only algebraic; the exponential needs
   `N = floor(1/(4 mu)) ~ c/p^3` halving steps (note 52 (3)). S2 repackages the same input as S1.

Everything rests on reads; nothing here is a float run. Under the strict rule this is **not** closure:
`U-A`, `CHART`, `RATES`, `KIN`, `NOTE52-S3` are read, and no second agent has checked this file.

## 0. Summary

Write `eps = p d`, `u = 1/p^3`, `L = log d`. The transformed energy is (note 185 (1))

    E = -1/(2 I^2) + rho B + U + F,   U = -<Psi> + O(p^12 xi^3) = p^6 xi^3 u,   F = O(exp(-b0 u) xi^3),

with `xi = W/q0`, `W = 1 + e cos psi`, `q0 = p^2 H^2/K`, `psi = theta - phi`, inner action
`I = I_inf + p^2 t`, `t = d j`. The F-free energy `E_0 = -1/(2 I^2) + rho B + U` is `lambda`-free (the
tidal remainder `F` is not), so with `F` omitted the F-free system is the exact skew product `P0(lam, j, z) = (lam + omega_0, j, z + zeta_0)`.

Let `sigma = W - I Delta lambda` be the **reduced** two-point (return-orbit) action on the section
([h4-k3-twist-first-variation-boundary](h4-k3-twist-first-variation-boundary.md) Lemma 3.1):
`d sigma = T d eps - Delta lambda dI + beta`, so `T = d sigma/d eps` (equivalently `T/rho = d sigma/dE`,
the outer energy `eps = H_out/rho`; the two differ only by the fixed constant `rho`) and `Delta lambda = -d sigma/dI`.
Adding `F` to `E_0` shifts `sigma` at first order by

    delta_F sigma = -(1/(2 pi rho)) int_0^{T_0} F(gamma_0(s)) ds + O(F^2),                       (0.1)

the perturbation integrated **once** along the F-free circuit `gamma_0`. Result (statement in
section 2): for a fixed integer `B`, in `C^8(lambda, j, z)`,

    |delta_F sigma|_8                <= C eps^{-B} exp(-b0 u),   the reduced action;
    |T_F - T_0|_8                    <= C eps^{-B} exp(-b0 u),   the return times;
    |Delta lambda_F - Delta lambda_0|_8 <= C eps^{-B} exp(-b0 u); the longitude increments;
    |P_F - P_0|_8                    <= C eps^{-B} exp(-b0 u),   the lifted circuit maps.

The `t` drift is separate (section 8): `dt = O(p^{-5} exp(-b0 u))` per circuit, inside the same
bound for `B >= 5`. Two sentences make this honest: (1) `delta_F sigma` is the **first variation of
the single scalar** `sigma`, so the map difference is the **Legendre conjugate** of that scalar and
no step differentiates the linearised flow over the physical time; the F=0 map is exact (section 4);
(2) the perturbation integral is over the **fixed** angular circuit (`0 <= chi <= 2 pi + O(p^4)`),
the physical period `T_0 = O(p^{-3}d^{-3/2})` entering only as a multiplicative length (section 11).

## 1. Sources, and joins made by reading

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 4: **read in full in this pass.** (1) is
  the exponential smallness of `F`; (6) is the claim reproduced. Section 3's factor `xi` in every
  perturbation and section 4's "no exponential of the physical period in (6)" are the facts used; its
  Gronwall induction is reproved in sections 5, 7.
* [Note 52](../notes/52-b-averaging.md) sections 1 to 4: **read in this pass.** Section 1's fixed
  complex neighbourhoods, section 3's halving iteration (`N = floor(1/(4 mu))`,
  `mu = K M[b + (2+3M)d] = O(p^3)`, remainder `||D|| <= C eps^6 exp(-c/eps^3)`) and section 4's
  `xi^3` extraction on a fixed disc are the source of the exponential and of the fixed tube.
* [h4-k3-twist-first-variation-boundary](h4-k3-twist-first-variation-boundary.md) and
  [h4-k3-twist-hj-action-regularity](h4-k3-twist-hj-action-regularity.md): **read in full.** The
  boundary identity, the exact split `sigma = Phi_K + Wred`, the fixed-limit anomaly integral and the
  refutation of the naive `2 pi I` split; used, not re-derived.
* [h4-k3-twist-kepler-factoring](h4-k3-twist-kepler-factoring.md),
  [h4-k3-twist-scaled-two-point-action](h4-k3-twist-scaled-two-point-action.md): **read.** The exact
  Kepler prefactor and mean `mean(1/W_f^2) = (1-e_f^2)^{-3/2}`, the corrected split, the two-chart squeeze.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md),
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md): **read in full.** Their
  slow-flow rows, `xi`-power table (`RATES`) and the energy root are the inputs here.
* [h4-k3-twist-tail-parent-assembly](h4-k3-twist-tail-parent-assembly.md): **read.** The same `G6`
  and H64 condition by a `theta`-clock Gronwall (the S1 route); this leaf is the action (S2) counterpart.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 to 3, [Note 184](../notes/184-b-polar-band.md)
  section 3, [Note 95](../notes/95-b-forced-pair.md) section 1: **read** (the frame, the section
  coordinates `z = (u1, u2, phi, v)`, the explicit `Psi`).
* Gronwall, Duhamel, Faa di Bruno, Cauchy on a polydisc, the implicit/inverse function theorems,
  Jacobi's theorem and Hamilton's principle of stationary action, the Kepler means
  `mean(1/W_f^2) = (1-e_f^2)^{-3/2}` and `int_0^{2 pi} dE/(1-e cos E)^2 = 2 pi (1-e^2)^{-3/2}`:
  **textbook** (quoted, not looked up in a paper). No paper is used.

Joins that no program checks (each a named `sorry` in the chem file):

* **U-A (read).** `U = p^6 xi^3 u` and `F = exp(-b0 u) xi^3 w`, with `u`, `w` `C^9`-bounded on a
  **fixed** complex tube through `xi = 0` whose widths are free of `p` and `d`, and
  `sup|F| <= C exp(-b0 u)` there; `xi = W/q0 = W q0^{-1}`. Note 185 (1); note 52 sections 1, 3, 4.
  **Its `xi^3` divisibility forbids a `1/W`** (section 7); its fixed tube makes the derivatives free
  (section 6).
* **NOTE52-S3 (read).** The normal-form remainder is exponentially small with a **fixed** rate:
  `|F| <= C p^6 exp(-b0 u)`, `b0 = ln2 p^3/(4 mu)`, `mu = K M[b+(2+3M)d]`, proved by the halving
  iteration of note 52 (3). This is the single irreducible analytic premise; section 12 shows it is
  not obtainable from `U-A, CHART, RATES, KIN`, which are used at fixed `p` and give no exponential.
* **CHART (read).** `q0 = p^2 H^2/K` and the frame `(f,g,m)` are smooth in the slow state for
  `|c| <= 1/2`; `q0 = 1 + O(p)`. Note 185 section 3, h62 J3.
* **RATES (read).** The h62 table: a term `M xi^3 g` gives per-`chi` rows `M xi/(s p^3)` (inner, `h`),
  `M/(s p^2)` (`A`), `M xi^2/(s p^2)` (extra `N`); the `C^9` form is the same formulas differentiated.
* **KIN (read).** h22 E1, E3 and `phi' = (X A'.g - Y1 A'.f)/e^2 - Omega`, exact.
* **JACOBI-HJ (textbook, hand).** The two-point characteristic function `W` on the energy shell, its
  first variation `dW = <alpha(x1),dx1> - <alpha(x0),dx0> + T dE`, the reduced scalar
  `sigma = W - I Delta lambda`, the first-order action shift
  `delta sigma = -(1/(2 pi rho)) int F dt` (the sibling's normalisation, `hj-action-regularity`
  (3.3)), and the Delaunay fold repair. The Kepler limit is checked in the program.
* **DUHAMEL, FDB, IFT, CAUCHY (textbook).** The first-variation (Duhamel) formula, Faa di Bruno
  through order eight, the qualitative inverse/implicit function theorems, and Cauchy's polydisc
  estimate. Their quantitative content is sections 5 to 8.

`F-EXP-DERIV` (section 6) is **not** a sorry: it is proved from `U-A` and `CAUCHY`.

## 2. The statement

Setting of note 185 sections 1 to 4. `0 < p < p0`, `|E + 1/2| <= eta p^2`, enlarged positive band
`d/2 <= t <= 7d` containing the working band `d <= t <= 6d`, with `0 < d <= d0`, `6 d0 <= t1`,
`j = t/d in [1,6]`, `eps = p d`, `u = 1/p^3`. Section at `theta = theta_s` (`0` at alignment, `pi`
at opposition); section data `sigma_s = (lambda, j, z)`, `z = (u1, u2, phi, v)`. Inner action
`I = I_inf + p^2 t`, conjugate to `lambda`.

**(a)** The reduced circuit actions `sigma_F(sigma_s)`, `sigma_0(sigma_s)` are `C^8` in `sigma_s` and
the gain `delta_F sigma = sigma_F - sigma_0` satisfies `|delta_F sigma|_8 <= C eps^{-B} exp(-b0 u)`.
**(b)** `T_F - T_0 = d(delta_F sigma)/d eps + O(exp(-2 b0 u))` (equivalently `rho` times `d/dE`): the same bound.
**(c)** `Delta lambda_F - Delta lambda_0 = -d(delta_F sigma)/dI`: the same bound.
**(d)** `P_0(lambda, j, z) = (lambda + omega_0, j, z + zeta_0)` **exactly**;
`|P_F - P_0|_8 <= C eps^{-B} exp(-b0 u)` (norm in `(lambda, j, z)` at fixed `psi`).
**(e)** `P_F` moves `j` by `dt = O(p^{-5} exp(-b0 u))` on one circuit.
**(f)** With `d >= exp(-a u)`: the bound of (d) is `o(eps^J)` once `a(B + J + 10) < b0`; against the
twist scale `p^{-3} d^{-3/2}` the relative error is small once `a(B - 3/2) < b0`; and the second
condition follows from the first.

`C` and `B` are free of `p`, `d` and the orbit. (d) is exactly (CS3) of
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md); the change is that `G6`
and the `1/W` question become a proof conditional on `U-A` and `NOTE52-S3`.

## 3. The two-point action, and the exact split (correcting the previous attempt)

**First variation (JACOBI-HJ, textbook).** Let `alpha = I d lambda + alpha_out + alpha_frame` be the
Liouville one-form and `W(x0, x1; E)` the two-point characteristic function on the energy shell:
`dW = <alpha(x1),dx1> - <alpha(x0),dx0> + T dE` (proved in
[h4-k3-twist-first-variation-boundary](h4-k3-twist-first-variation-boundary.md) Lemma 1.1). Since
`H_0` and `alpha` are `lambda`-invariant, `I` is conserved at both ends and the `lambda`-part is
`I d(Delta lambda)`; with `sigma := W - I Delta lambda`,

    d sigma = T d eps - Delta lambda dI + beta,  so  T = d sigma/d eps,  Delta lambda = -d sigma/dI.  (3.1)

with `T/rho = d sigma/dE` against the full energy (the boundary leaf's exact conjugate, its section
2: writing `E` for `eps` is the error that leaf corrected and costs the fixed constant `rho`).

**The two actions, and their exact splits.** The circuit is one outer revolution
(`theta: theta_s -> theta_s + 2 pi`). Along it the inner mean longitude advances by
`Delta lambda = 2 pi omega` turns, and `I` is constant, so `int_gamma I d lambda = I Delta lambda`.
By `d lambda/dt = dH_0/dI = 1/I^3 + dU/dI`,

    I Delta lambda = T/I^2 + I dl = O(T) = O(p^{-3} d^{-3/2}),                                      (3.2)

whereas `2 pi I = O(1)`. The outer part of `int alpha` is the circulation over one Delaunay cycle,

    int_gamma alpha_out = Phi_K + Wred,    Phi_K = 2 pi K (-2 eps)^{-1/2} = O(p^{-1} d^{-1/2}),     (3.3)

`eps = H_out/rho = -p^2 D(t)/rho` (exact), `D = d j g(j)`. Since `W = I Delta lambda + sigma` and
`sigma = int_gamma alpha_out`, the splits are

    W     = I Delta lambda + Phi_K + Wred,      (the FULL circuit action)                          (3.4)
    sigma = W - I Delta lambda = Phi_K + Wred.  (the REDUCED action)

`Wred = sigma - Phi_K` is the **tidal remainder**; section 5's model realises `Wred = 0`
(`sigma = tp I2 = Phi_K`).

**The previous attempt mislabelled (3.4) (corrected).** The prior text defined `sigma := W - I Delta
lambda` but wrote the split of `W`, not of `sigma`; subtracting `I Delta lambda` gives
`sigma = Phi_K + Wred`, so the reduced action does **not** contain the winding. Programs
`the_full_action_is_the_winding_plus_the_outer_kepler_action_plus_the_tidal_remainder`,
`the_reduced_action_is_the_outer_kepler_action_plus_the_tidal_remainder` and
`the_naive_split_is_d_singular` check both splits and that the inner part of `W` is
`O(p^{-3} d^{-3/2})`, not `O(1)`.

**Consequence (carried).** Any leaf that writes the circuit action as "`2 pi I` + (Kepler) +
(small)" is wrong twice: the inner term of `W` is the winding `I Delta lambda = T/I^2`, already
containing the `d`-singular `T`, and the outer `Phi_K` is a third `d`-singular term. The previous
attempt's `A_0 = 2 pi I + (slow)` and `T_0 = dA_0/dE_0` "with leading term `2 pi I^3`" are
**false**; the leading term of `T` is `T_K = d Phi_K/d eps = O(p^{-3} d^{-3/2})`, and `2 pi I^3 =
O(1)` is the *inner* Kepler period. There is no absolute `d`-free object beyond the tidal remainder
`Wred`; the transferable statement is the **relative** one, `sigma = Phi_K(1 + O(p^4))`, i.e.
`T = T_K (1 + O(p^4))` in `C^8` — the centred-chart `(CS1)`.

## 4. The F-restoration is the first variation of the single scalar `sigma`

Put `E = E_0 + F` with `E_0 = -1/(2 I^2) + rho B + U`. On the section, `sigma` is a scalar; adding
`F` changes it. By JACOBI-HJ (the two-point function's first variation under a perturbation of `H` at fixed
endpoints; `sigma = int_gamma alpha_out` is the outer circulation, so its first variation is
`-(1/(2 pi rho)) int F dt`, the fixed normalisation of the sibling leaves `hj-action-regularity`
(3.3) and `first-variation-boundary` Thm 4.1, with the winding `I Delta lambda` removed by the
definition of `sigma` even when `F` depends on `lambda`),

    delta_F sigma = sigma_F - sigma_0 = -(1/(2 pi rho)) int_0^{T_0} F(gamma_0(s)) ds + O(F^2),      (4.1)

where `gamma_0` is the F-free circuit and `T_0` its time. The leading term is the perturbation
integrated **once**; the linearised flow appears only at second order, already `O(exp(-2 b0 u))`
inside the bound. The difference of the actions is *not* a Gronwall iteration of the variational
equations over the physical period.

**The F=0 map is exact.** By `U-A`, `E_0` has no `lambda`, so `dI/dt = 0`, `t` is exactly conserved
and `j' = j`: `P_0(lambda, j, z) = (lambda + omega_0(j,z), j, z + zeta_0(j,z))` — the exact skew
product ((CS2) of the centred-return leaf; program `the_unforced_circuit_is_the_exact_skew_product`).
This makes `sigma_0` a function of `(E, j, z)` alone and `sigma_F - sigma_0` a clean scalar
difference: **nothing in (4.1) differentiates the inner or outer Kepler action separately; only their
difference `sigma` is varied.**

**The F-gain shifts `Wred`, and (3.4) is stable.** `delta_F sigma` of (4.1) is `O(exp(-b0 u))`, while
`Wred = O(p^3)`; so it is a genuine perturbation of the tidal remainder and does not disturb the
split (3.4). The split is exact at F=0 and the F-gain is added to `Wred`.

## 5. The value: an exact Kepler mean, and a finite power of `eps`

Parametrize one full anomaly cycle by the orbit's eccentric anomaly `E` (`psi` advances exactly
`2 pi`, limits `E = 0, 2 pi` parameter-free). With `W = (1-e^2)/(1-e cos E)` and
`dt = (1-e cos E) dE/n`, `n = (-2 eps)^{3/2}/K` the outer mean motion (`T_K = 2 pi/n`),

    F dt = exp(-b0 u) (W/q0)^3 w . (1-e cos E) dE/n
         = exp(-b0 u) w (1-e^2)^3 /(q0^3 n (1-e cos E)^2) dE.                                       (5.1)

The classical Kepler mean is exact,
`int_0^{2 pi} (1-e^2)^3/(1-e cos E)^2 dE = (1-e^2)^3 . 2 pi (1-e^2)^{-3/2} = 2 pi (1-e^2)^{3/2}`
(5.2), and `1-e^2 = 2 q0 D/(rho K) = O(d)`, so `(1-e^2)^{3/2} = O(d^{3/2})`. With `|w| <= C` and
`q0 >= 1/2` (`U-A`, `CHART`),

    | (1/(2 pi rho)) int_0^{T_0} F dt | <= C exp(-b0 u) . 2 pi (1-e^2)^{3/2}/n = O(p^{-3}) exp(-b0 u),  (5.3)

since `2 pi (1-e^2)^{3/2}/n = T_K (1-e^2)^{3/2} = O(p^{-3} d^{-3/2}) . O(d^{3/2}) = O(p^{-3})`. **The
value is `d`-free** — the `d^{3/2}` of the mean cancels the `d^{-3/2}` of the period. The cruder
`T_0 sup|F| = O(p^{-3} d^{-3/2}) exp(-b0 u)` is still `<= eps^{-3} exp(-b0 u)`. Programs
`the_kepler_mean_of_the_forced_integrand_cancels_the_period` and
`the_forced_integral_value_is_a_finite_power_of_eps` check these.

**No exponential of the physical period enters (5.3):** the period is the multiplicative length
`1/n`, a finite power `eps^{-3}`; it never appears in an exponent (note 185 section 4).

## 6. `F-EXP-DERIV`: the derivative bound is free, and there is no pole

**Claim and proof.** Given `U-A` (the fixed complex tube and `F = exp(-b0 u) xi^3 w`) and `CAUCHY`,
every `|d^beta F|` of order `|beta| <= 9` is at most `C_beta exp(-b0 u)`, with `C_beta` free of `p`
and `d`; no step needs `NOTE52-S3`. On the fixed complex tube `T` (radius `r_beta > 0` in each
coordinate, free of `p` and `d`), Cauchy gives `|d^beta F| <= beta! r_beta^{-|beta|} sup_T |F| <=
beta! r_beta^{-|beta|} exp(-b0 u) sup_T |xi^3 w|`. On `T`, `|xi| = |W/q0| <= (1+|e|)/|q0| <= 3` and
`|w| <= C` by `U-A`, so `sup_T |xi^3 w| <= C'` and `|d^beta F| <= C_beta exp(-b0 u)` (chem
`the_fixed_tube_cauchy_bound_is_free_of_p_and_d`). The point is that `r_beta` is **fixed**: the tube
width does not shrink as `d -> 0`, and a derivative costs `1/d` only if the tube pinched. **QED.**

This is note 185 (1)'s "The bounds hold after extracting `xi^3`, with any fixed finite number of
derivatives on smaller domains". Splitting `U-A` (the fixed tube), `CAUCHY` (the derivative bound)
and `NOTE52-S3` (the exponential) is what makes section 7 a power count.

**The derivative bound is `d`-free in `(t, z)`.** A `j`-derivative is `d` times a `t`-derivative and
`d <= d0 <= 1`, so a `d`-free `C^9` bound in `t` gives one in `j` (chem
`a_j_derivative_is_at_most_a_t_derivative`). The anomaly integral (5.1) has parameter-free limits
(the orbit's own periapsis), so Leibniz passes the `(t, z)`-derivative inside; `U-A` bounds the
coefficients' `C^9` norms free of `d`.

## 7. The `1/xi` pivot: the exact cancellation, and why its content is `U-A`

The audit's pivot (k3 obligations (1)) is: *can a correction carry a `xi^{-1}` (`1/W`) pole?* For the
F-restoration the answer is **no**, shown by the exact structure of `U-A` — and the cancellation is
*equivalent* to the boundedness of `w`.

**The clock.** `dchi/dtime = sqrt(K q0) p^3 xi^2`, exact (note 185 section 3; `H/R^2` with
`H = sqrt(K q0)/p`, `1/R = p^2 xi`). **The perturbation field.** By `U-A`, the F-field is
`X_F = J grad F` with `grad F = exp(-b0 u)[3 xi^2 (grad xi) w + xi^3 grad w] = exp(-b0 u) xi^2 times a
bounded factor`. Dividing by the clock `sqrt(K q0) p^3 xi^2`:

    per-chi row of X_F = exp(-b0 u) xi^2/(sqrt(K q0) p^3 xi^2) . (bounded)
                       = exp(-b0 u)/(sqrt(K q0) p^3) . (bounded),                                    (7.1)

a **non-negative** power of `xi` (here `xi^0`; `RATES` carries one more power, `xi^1`): the `xi^2`
from `d(xi^3)` cancels the `xi^2` of the clock exactly (chem
`the_xi_squared_in_the_field_cancels_the_xi_squared_in_the_clock`).

**The same cancellation in the action integrand (the one-form language).** `F dt = exp(-b0 u) xi^3 w
dt` and `dt/d psi = H^3/(K^2 W^2)` (the outer clock), so

    F dt = exp(-b0 u) (W/q0)^3 w . H^3/(K^2 W^2) d psi = exp(-b0 u) W w H^3/(K^2 q0^3) d psi,       (7.2)

**one positive power of `W`** (`W^3 . W^{-2} = W`), vanishing like `W` at the apocentre (chem
`the_forced_action_integrand_carries_one_power_of_W`). `RATES` is the same statement in row form: an
`M xi^3 g` term gives `M xi/(s p^3)`, `M/(s p^2)`, `M xi^2/(s p^2)`, all non-negative powers of
`xi`; with `M = exp(-b0 u)` and `xi <= 2`, `|X_F|_{C^9} <= eps^{-b} exp(-b0 u) M_F`, `b = 3` (the
extra `p`-powers come only from the clock, never a `1/d`), `M_F` free of `p`, `d`.

**Why the divisibility is exactly `xi^3`, and what the cancellation really assumes.** If the
perturbation carried only `xi^2`, the field would be `xi^1` and the row `xi^{-1}` — a pole, and the
centred error would become `O(p^4/d)` (chem `a_xi_to_the_minus_one_would_leave_a_pole`). It carries
`xi^3` (`U-A`'s `xi^3` divisibility, note 52 section 4). But the cancellation (7.1)/(7.2) *uses*
that the factor `w` multiplying `xi^3` is `C^9`-bounded and free of `p`, `d`; that boundedness **is**
`U-A`. So the pole answer is **exactly** the statement of `U-A`, not an independent fact: the action
route's pivot is `U-A`, the same averaged-model input the `psi`-clock route (S1) consumes
([h4-k3-twist-hj-action-regularity](h4-k3-twist-hj-action-regularity.md) section 5;
[h4-k3-twist-first-variation-boundary](h4-k3-twist-first-variation-boundary.md) section 6).

This corrects the previous attempt's headline: the pivot is **reduced to** `U-A`, not discharged.
(The sibling [h4-k3-twist-centred-twist-c8](h4-k3-twist-centred-twist-c8.md) claims to *derive* the
weight preservation from the note-52 Poisson tensor plus the dipole cancellation `BASE-DIV`; I do not
re-verify that here, so within this leaf `U-A` remains a read. If `U-A` fails, this leaf and every
H63 leaf fail with it.)

**The F=0 field.** By `RATES` (through N185-3), the slow rows of `X_0` are `t' = 0`, `u', v' = O(p)`,
`q0', X, Y1, phi', theta' - 1 = O(p^4)`, each a `C^9` function of the slow state with `p`- and
`d`-free norm and no `1/W`. But the **`theta` row itself is `theta' = 1 - Omega + kappa = 1 + O(p^4)`,
`O(1)` and not `O(p)`** (note 185 section 3: "the angular speeds `dtheta/dchi` and `dpsi/dchi` are
`1 + O(p^4)`"). So on the fixed domain `|X_0|_{C^8} <= LX`, a **fixed** integer free of `p` and `d`
(its leading `1` in the `theta` row); this constant, not a smallness in `p`, is what enters the
Gronwall factor of section 8.

## 8. From the scalar to `T`, `Delta lambda`, the map; and the `t` drift

**Legendre.** By (3.1), `T_F - T_0 = d(delta_F sigma)/d eps + O(exp(-2 b0 u))` (with `d/dE` carrying
the fixed `1/rho`) and `Delta lambda_F - Delta lambda_0 = -d(delta_F sigma)/dI`: the differences of
`T`, `Delta lambda` and the map are the first variations of the single scalar `delta_F sigma`. In
centred variables `d/d eps = -(I_inf^3/p^2) d/dt` and `d/dI = (1/p^2) d/dt` (the boundary leaf's
Cor 4.4; `d/dE = (1/rho) d/d eps` is the same up to `rho`); each operator costs a fixed power of
`eps^{-1}` (one `1/p^2`, and `1/d` per `t`-derivative written in `j`), and the fixed exponential
dominates every fixed power of `eps^{-1}` on `d >= exp(-a u)` once `a(B + k) < b0`. Absorbing `k` into
`B` gives (a), (b), (c) (chem
`the_legendre_division_costs_a_fixed_power_but_the_exponential_dominates`). The λ-component is
`-(1/(p^2 d)) d(delta_F sigma)/d j = O(p^{-5} d^{-1} exp(-b0 u)) = O(eps^{-5} exp(-b0 u))`, a fixed
`B`.

**The `C^8` bound in the fixed angle.** Use the fixed angular circuit (`0 <= chi <= chi*`,
`chi* = 2 pi + O(p^4)`, a **fixed** interval). Write `dS/dchi = X_0(S, chi) + X_F(S, chi)` on the slow
state `S = (t, u, v, X, Y1, theta)`. From sections 6 and 7, `|X_0|_{C^8} <= LX` (a fixed integer,
the `theta` row being `1 + O(p^4)`), and `|X_F|_{C^9} <= p^{-3} exp(-b0 u) M_F`, both `p`- and
`d`-free. Let `Phi_0^chi`, `Phi_F^chi` be the two flows from the same `S_0`; Duhamel gives

    Phi_F^chi - Phi_0^chi = int_0^chi D Phi_0^{chi-s}(Phi_F^s) X_F(Phi_F^s, s) ds.                  (8.1)

On the fixed interval `0 <= chi <= chi*`, `chi* = 2 pi + O(p^4) < 2 pi + 1`, the F=0 field is `O(1)`
(not `O(p)`), so its linearised flow obeys the Gronwall bound `|D Phi_0| <= exp(chi* LX) = C_L`, a
**fixed** constant free of `p` and `d` — the factor is a mass constant, **not** `1 + O(p)` (chem
`the_linearised_unforced_flow_over_the_fixed_circuit_stays_bounded`; the parent-assembly leaf states
the same step as `exp(2 pi L)`). The fixed constant `C_L` is absorbed into `C` and changes no power.
Substituting and differentiating through order 8 (FAA DI BRUNO on the composition),
`|Phi_F - Phi_0|_{C^8} <= C p^{-3} exp(-b0 u) <= C eps^{-3} exp(-b0 u)` on `[0, chi*]`.

**The section map.** `P_F - P_0` is `Phi_F - Phi_0` read in `(lambda, j, z)`, composed with the
**centred** section chart (note 184 section 3; a `C^8` diffeomorphism with `p`- and `d`-free
constants, not the refuted physical `t_B` chart), and corrected for the terminal `chi*` shift, which
is `O(p^{-3} exp(-b0 u))` by (8.1) at the `theta` row. Hence

    |P_F - P_0|_{C^8(lambda,j,z)} <= C eps^{-B} exp(-b0 u),   B = 3 + (fixed),                       (8.2)

which is (d); the `xi^2` cancellation of section 7 keeps `B` free of `d`, and no step integrates a
growth factor over the physical time (section 11).

**The `t` drift.** In the F=0 map `t` is exactly conserved (section 4). With `F`,
`dI/dt = -dF/dlambda = exp(-b0 u) xi^3 w_lambda` (`xi^3` times a bounded factor). Divide by the clock
`s p^3 xi^2`: `dI/dchi = O(p^{-3} exp(-b0 u))` (the `xi^3/xi^2 = xi` is bounded). Integrating over
the fixed circuit, `dI = O(p^{-3} exp(-b0 u))`, so `dt = dI/p^2 = O(p^{-5} exp(-b0 u))` (chem
`the_t_drift_divides_by_the_clock_and_gives_p_to_the_minus_five`). No `1/d` survives, so it is inside
`eps^{-B} exp(-b0 u)` for `B >= 5`; this is note 185 section 3's `O(p^{-5} exp(-b0/p^3))`, derived,
matching [h4-k3-twist-tail-parent-assembly](h4-k3-twist-tail-parent-assembly.md) T2.

## 9. The H64 width exponents

Write `d = exp(L)`, so `L >= -a u`. The bound (d) is `eps^{-B} exp(-b0 u) = p^{-B} exp(-B L - b0 u)`.

**Below every fixed power.** With `L >= -a u`, `-B L - b0 u <= -(b0 - a B) u` stays negative once
`a B < b0` (chem `the_power_loss_in_the_width_is_absorbed_by_the_exponential`). To make the tail
`o(eps^J)`, `eps^{-B} exp(-b0 u)/eps^J = p^{-B-J} exp(-(b0 - a(B+J))u) -> 0` once `a(B+J) < b0`. Note
185 section 5, absorbing the fixed derivative losses of the `C^8` comparison, asks the stronger
`a(B + J + 10) < b0`, which gives `a(B + J) < b0` (chem
`note_185_width_choice_makes_the_tail_below_every_fixed_power`).

**Against the twist scale (turns).** The twist is the `j`-derivative of the increment; its size is
`p^{-3} d^{-3/2}` (note 185 (5)). The relative error of the map's twist against it is

    eps^{-B} exp(-b0 u)/(p^{-3} d^{-3/2}) = p^{3-B} exp((3/2 - B) L - b0 u)
      <= p^{3-B} exp(-(b0 - a(B - 3/2)) u)     for B > 3/2,                                         (9.1)

small once `a(B - 3/2) < b0` (chem `the_twist_scale_needs_the_sharper_exponent`); the `p^{3-B}` is a
fixed power and is beaten by the exponential in `1/p^3`. This is the condition
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) section 5 adds beyond
note 185's.

**One choice does both.** `B + J + 10 > B - 3/2` for `J >= 0`, so `a(B + J + 10) < b0` gives
`a(B - 3/2) < b0` (chem `note_185_width_choice_implies_the_twist_scale_condition`): the H64 order of
choice satisfies both, and the sharper condition is necessary at the twist scale (program
`the_two_width_conditions_agree_with_the_parent_assembly`).

**`b0` is fixed.** Note 52 section 3 has `mu = K M[b + (2+3M)d]`, `N = floor(1/(4 mu))`, so the
halving factor is `2^{-N} = exp(-ln2/(4 mu))`, i.e. `b0 = ln2 p^3/(4 mu)`. Since `b = m(F) = O(p^3)`
and `d = O(p^6)`, `mu/p^3` is bounded, so `b0 = ln2/(4 K M beta)` with the fixed
`beta = lim m(F)/p^3 > 0`, free of `p`, `d` and the orbit (chem `the_exponential_rate_is_fixed`): the
choices above are effective.

## 10. The exact split, the frame/chart terms, and the `d`-derivatives

* **The splits (3.4) are exact** and are what fix the previous attempt: `W = I Delta lambda + Phi_K +
  Wred`, `sigma = Phi_K + Wred`, `I Delta lambda = T/I^2`, `Phi_K = 2 pi K(-2 eps)^{-1/2}`; the
  F-gain (4.1) is a shift of `Wred`. Programs
  `the_full_action_is_the_winding_plus_the_outer_kepler_action_plus_the_tidal_remainder`,
  `the_reduced_action_is_the_outer_kepler_action_plus_the_tidal_remainder`,
  `the_naive_split_is_d_singular`.
* **Frame and chart.** The frame `(f, g, m)`, the spin cosine `c = sigma p + p^2 v` and the chart
  change enter only through `u` (deforming `U`, hence `Wred`) and through `W`; they are `O(p^7 xi^4)`
  with derivatives, below the `p^4` relative scale after extraction, and cancel in `psi` exactly
  (N185-3 (c), (d)), adding no `p^3` and no `p^4/d`. `sigma` is a scalar on the **centred** section;
  the physical chart `t_B = D(t) + p^4 Theta`, `x = p^4 Theta/D ~ p^4/d`, is a chart artefact valid
  only for `d >= C p^4` — the dichotomy the centred-return leaf settles.
* **Every `d`-dependent derivative.** `t = d j`, so `d_j = d . d_t` and `|d_j^k f| <= |d_t^k f|`
  (`d <= 1`). The Legendre operators add `1/p^2` and `1/d` (one `d^{-1}` per `t`-derivative in `j`):
  the `(fixed)` in `B` of (8.2) and the `d^{-1}` of the λ-component, a chart-free fixed count, not a
  pole. The genuine `d`-dependence of the twist is `d^{-3/2}` in the prefactor and `p^2 d` in the
  value error against `Omega_0(t)`; neither is a `xi^{-1}`. Section 7 is the whole content.

## 11. No exponential of the physical period

| step | horizon | size |
| --- | --- | --- |
| first variation (4.1)/(5.1) | one anomaly cycle, limits parameter-free | fixed |
| perturbation value (5.3) | physical time `T_0` | length `T_0 = O(p^{-3} d^{-3/2})`, a **finite power** |
| Duhamel (8.1) | `chi in [0, 2 pi + O(p^4)]` | fixed |
| linearised F=0 flow (8.1) | same fixed interval | `|D Phi_0| <= exp(chi* LX) = C_L`, a fixed constant |
| `t` drift (section 8) | `chi in [0, 2 pi]` | fixed |

No step integrates a growth factor over the physical time. The Gronwall factor is `exp(chi* LX) = C_L`,
a fixed mass constant (the `O(1)` `theta` row over the fixed angular interval), not `exp(O(T_0))`; the
period appears only as the length `T_0 = 1/n` of the integral in (5.3), and
multiplying an exponentially small integrand by a finite power `eps^{-3}` keeps it
`eps^{-B} exp(-b0 u)` (chem `there_is_no_exponential_of_the_physical_period`), which is note 185
section 4's "no exponential of the physical period in (6)". It is clean because `delta_F sigma` is a
**scalar** on the section: the period enters it only through the F=0 orbit's time-element, and the
exponentially small integrand's exact Kepler mean (5.2) turns that into a finite power.

## 12. The obstruction: `NOTE52-S3` is irreducible

The lemma's bound `exp(-b0/p^3)` is the exact size of the tidal remainder, and **no fixed-order
argument can produce it**. Note 52 (3) builds `F` by a halving iteration: each step halves the
perturbation norm from `r0 = O(eps^6)`, and the iteration runs `N = floor(1/(4 mu))` times, giving
`2^{-N} = exp(-ln2 . N)`.

1. **A fixed number of steps is only algebraic.** After a fixed `k` steps the defect is `r0 2^{-k}`
   with `2^{-k}` a fixed positive rational: still an algebraic power of `eps`, a fixed multiple of
   `eps^6` (chem `a_fixed_number_of_halving_steps_is_only_algebraic`, `k = 1, 2, 4`); a fixed-order
   normal form gives `O(eps^6)`, never `exp(-c/p^3)`.
2. **The step count is unbounded.** `mu = K M[b + (2+3M) d] <= Cc p^3`, so `N >= 1/(4 Cc p^3)`: the
   count grows like `p^{-3}` and diverges as `p -> 0` (chem
   `the_halving_step_count_grows_like_p_to_the_minus_three`); a fixed `N` cannot realise it.

So the exponential is genuinely an `O(1/p^3)`-step averaging result, and the **one** irreducible
analytic premise of this leaf (and of the S1 sibling) is `NOTE52-S3`: S2 does not supply it
independently. What S2 supplies is the structural reduction (section 4), a first variation of one
scalar with no linearised flow over the physical time.

## 13. What is proved, what is read, what is left

**Proved here.** (i) `F-EXP-DERIV`: the `C^9` bound on `F` with `p`-, `d`-free constants, from `U-A`
and `CAUCHY` (section 6). (ii) The pole answer: no `xi^{-1}` in the F-field, from the `xi^3`
divisibility (`U-A`) and the `xi^2` clock (note 185); section 7. (iii) The propagation: (4.1), (5.3),
(8.1), (8.2), the Legendre dictionary, the `t` drift, the width exponents, the absence of an
exponential of the period, and the exact two-action split (3.4). (iv) The obstruction of section 12.
Each is a derivation; the inputs they consume are the named reads, and none is itself a read.

**What is left.** No reduction remains; each remainder is upstream.

1. **`U-A`** (read): the fixed tube and the `xi^3` divisibility of `U` and `F`, and the boundedness
   of `u`, `w` after extraction. It is the deepest read and the *content* of the pole answer (section
   7); if it fails, every H63 leaf fails. The sibling `h4-k3-twist-centred-twist-c8` claims to derive
   this from the note-52 tensor and `BASE-DIV`, not re-verified here.
2. **`NOTE52-S3`** (read): the exponential smallness `|F| <= C p^6 exp(-b0 u)` with fixed `b0`, the
   halving iteration of note 52 section 3. The lemma is exactly as hard as note 52 (3), no harder
   (sections 4 to 11 derive the rest) and no easier. If it fails, every H63/H64 leaf fails.
3. **`CHART`, `RATES`, `KIN`** (reads): the frame, the h62 rate table, the h22 kinematics.
4. **`JACOBI-HJ`, `DUHAMEL`, `FDB`, `IFT`, `CAUCHY`** (textbook). The Kepler limit of the dictionary
   and the two Kepler means (5.2) are checked in the program.

Under the strict rule this is **not** closure: `U-A`, `NOTE52-S3`, `CHART`, `RATES`, `KIN` are joined
by reading, and no second agent has checked this version. `strict_closed = false`.

## 14. Checks run

`uv run chemlean` and `uv run chemlean --sorries` on
`three_bodies/leaves/h4-k3-twist-forced-action-tail.chem.py` print `not finished (25 theorems;
resting 1 on sorry, 22 on assumptions)` and list exactly `U-A`, `NOTE52-S3`, `CHART`, `RATES`, `KIN`,
`JACOBI-HJ`, `DUHAMEL/FDB/IFT/CAUCHY`; `uv run ruff check` and `--format --check` pass. No
`general_theorem.chem.py --sorries` here (the final judge runs it); no float run is used as proof.
This leaf writes only its own two files.
