# h4-k3-twist-action-p4-preservation: the scalar action error survives the Legendre transform

Lemma `h4-k3-twist-action-p4-preservation` (serves core k3-twist, kind computation, strategy S2).
It is the second half of the Hamilton-Jacobi (action) route of
[h4-k3-twist-action-asymptotic-return](h4-k3-twist-action-asymptotic-return.md). That leaf builds the
two-point action and reads `T` and `omega` off it. This leaf settles the point the task asks for: a
scalar `O(p^4)` correction to the action stays a relative `O(p^4)` correction to `T` and `omega`
after the Legendre transform, through eight `(j,z)`-derivatives, and the extra error against
`Omega_0(t)` is the exact prefactor scalar `c(t)`.

Checks: [h4-k3-twist-action-p4-preservation.chem.py](h4-k3-twist-action-p4-preservation.chem.py).

**Status: proved-conditional.** Everything below is shown, except seven named inputs: the value
regularity `H-REG` of the action remainder (hand-proved in the sibling action leaf given `U-A`, read
here, not re-derived), the enclosed-area second-order coefficient `SO2-ANALYTIC` (conditional on
`H-REG`, section 4), and five reads of note 185 (`U-A`, `CHG`, `N185-3`, `N185-4`, `ETA-SMOOTH`) that
identify `T` and `omega` with the Legendre transform and supply the smooth data. Chemlean checks the
exact prefactor identity, the exact d-cancellation, the chain-rule algebra and the order counts. It
cannot check the analysis (it has no derivatives or integrals).

**Strict closure: no.** There are read joins and named `sorry` steps, and the whole assembled chain
has not been accepted by an independent reviewer under the strict rule. Conditional progress is not
closure.

## 0. What this pass changes (it goes beyond the previous one)

The core algebra of the previous pass is verified and kept. Three things are new; the first and third
are shown, the second is shown only conditionally on `H-REG`, and one earlier error is corrected.

1. **The exact moving-endpoint identity makes the first-order action shift exact (NEW).** Section 4
   proves `S'(theta) = -∮ U dt_theta` for the action `S(theta) = ∮ p_R dR` of the interpolated outer
   Hamiltonian `V_K + theta U`, differentiating under the integral at fixed `R`. The boundary terms
   carry `p_R(theta, R_±) = 0` and **vanish exactly**, so the first-order tidal action `-∮ U dt_0` is
   an exact total derivative, the `JACOBI-HJ` first-order premise of the sibling leaf, now shown.

2. **The second-order action shift is benign, but only conditionally, and one prior claim is
   retracted (CORRECTED).** The previous pass flagged a "genuine analytic premise": the action is a
   square root, so the naive fixed-contour Taylor coefficient of order two looks singular at the
   turning points. A later pass claimed an *exact* regular form
   `delta^2 S = -2 ∫_0^1 theta ∮ U^2 dR/(p_R^theta p_R^0 (p_R^theta + p_R^0)) dtheta` and size
   `O(p^7)`. **That exact form is wrong** (section 4): it compares integrands at fixed `R` but the
   two periods integrate over `theta`-dependent intervals, so it drops a moving-endpoint term of the
   same order; on a toy it has the wrong sign. What survives is that `delta^2 S` is the second
   difference of the analytic enclosed area, of size `O((delta S/S_K)^2 S_K) = O(p^{3+kappa}
   d^{1/2})` for some `kappa > 0`, contributing `O(p^{4+kappa} d^{1/2}) <= O(p^4)` to the relative
   period error. The exact `kappa` is a hand estimate and is not pinned (the area-gap reading gives
   `kappa = 4`, i.e. `p^7`; a near-root reading gives `kappa = 2`; a scratch toy reproduces the
   positive `U^2 = O(p^{12})` sign and size — evidence only). Replacing `p^7` by `p^5` would *widen*,
   not sharpen, the bound, so it is not done; the conclusion holds for any `kappa > 0`. This uses a
   bounded enclosed-area coefficient, i.e. the same `H-REG` smoothness, so it is carried as the sorry
   `SO2-ANALYTIC`, not an independent proof. The worry is thus benign but is not removed
   independently of `H-REG`.

3. **The turns correction `Delta` is `O(p^6)` given the reads (NEW).** The previous pass left the
   order ambiguous (`O(p^6)` versus the naive `O(p^4/d)`, `O(p^4 d^{-3/2})`). Section 6 shows `Delta
   = O(p^6)` given the read `ETA-SMOOTH` and the exact outer clock (r3-k3-twist-C8 section 3.4,
   read): the correction coefficient is `dU/dI = 2 pi p^6 xi^3 h = O(p^6)`, not `O(p^4)`. This is
   not an independent derivation of `dU/dI`; it is a restatement of those two reads. `Delta/main =
   O(p^6 d^{3/2}) <= C p^4`, so the ambiguity is gone (given the reads); the alternatives were
   over-estimates.

The centred-chart result is unchanged: `p^3 T = 2 pi K (rho/(2D))^{3/2}(1+R)` and
`p^3 omega = (K/I^3)(rho/(2D))^{3/2}(1+r)` with `||R||_8, ||r||_8 <= C p^4` (indeed
`||R||_8 <= C p^4 d^{1/2}`), constants free of `d`, and the value/derivative dichotomy against
`Omega_0(t)`.

## 1. What is claimed, exactly

Setting of note 185 sections 1 to 4. Fix `E` with `|E + 1/2| <= eta p^2`, `0 < p < p0`,
`0 < d <= d0`, band `d <= t <= 6d`, `j = t/d in [1,6]`, and the slow state `z`. Write
`I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`,

    D(t) = t (I + I_inf)/(2 I^2 I_inf^2) = d j g(j),      D'(t) = g + j g' = 1/I^3 in [1/2, 2],

the last by `D'(t) = 1/I^3 = 1 + O(p^2)` (H-DPRIME). Write `Omega_0(t) = K (rho/(2t))^(3/2)`, and
let `||.||_k` be the `C^k` norm in `(j,z)`. `F` is omitted throughout. `T` is the elapsed physical
time and `omega` the turns of the inner longitude over one exact section circuit.

**Lemma.** Assume

* **(H-REG)** `S = S_K (1 + p^4 sigma)` with `S_K = 2 pi (-H + K(-2eps)^(-1/2))` the exact Kepler
  action at outer energy `eps = H_out/rho = -p^2 D/rho`, and the tidal remainder
  `delta S = S - S_K = p^3 s` with `s = s(j,z)` in `C^9(j,z)`, `||s||_9 <= C`, free of `p` and `d`,
  and no `1/W` pole. Section 3 shows this gives `sigma = d^(1/2) sigma_0` with `sigma_0 = s/kappa` in
  `C^9`. (Section 4 shows `delta S = -∮ U dt_0 + delta^2 S` with `delta^2 S = O(p^{3+kappa} d^{1/2})`
  for `kappa > 0` benign, so the second-order action shift cannot invalidate `H-REG`; but that
  second-order bound uses the same enclosed-area smoothness, so `H-REG` and `SO2-ANALYTIC` stand or
  fall together. The one analytic step is the `C^9` `d`-free smoothness of the enclosed area in the
  section data.)
* **(H-LEG)** `T = dS/d eps` at fixed `H` (Jacobi's theorem for the abbreviated action
  `S = int p_R dR = 2 pi I_r`, in the note-185 energy variable `eps`); and
  `p^3 (omega - T/(2 pi I^3)) =: Delta` obeys `||Delta||_8 <= C p^6`.

Then, with constants free of `p` and `d` for every `0 < d <= d0`:

    (1)  p^3 T   = 2 pi K (rho/(2D))^(3/2) (1 + R),        ||R||_8 <= C p^4 d^(1/2) <= C p^4;
    (2)  p^3 omega = (K/I^3)(rho/(2D))^(3/2) (1 + r),       ||r||_8 <= C p^4.

With the exact prefactors `C_omega(t) = c(t) = I_inf^(3/2) (1 + p^2 t/(2 I_inf))^(-3/2)` and
`C_T(t) = I^3 c(t)`, the same statements against `Omega_0(t)` are

    p^3 omega = C_omega(t) Omega_0(t) (1 + r),     p^3 T = 2 pi C_T(t) Omega_0(t) (1 + R),
    (3)  C_omega - 1,  C_T - 1 = O(p^2 (d + eta))  in C^0,
         every positive j-derivative of (C_omega - 1) and (C_T - 1) is O(p^2 d).

Hence against `Omega_0(t)` the **value** error is `O(p^4 + p^2(d + eta))` and the **differentiated**
error is `O(p^4 + p^2 d)`; `eta` occurs only in the value.

**C-NORM.** The task writes `S = S_K + p^4 S_1` with `S_1` in `C^9`. That is not literal:
`delta S = p^3 s`, so `S_1 = p^(-1) s` is not bounded. The correct reading, used here and in the
sibling action leaf and presently proved, is `S = S_K (1 + p^4 sigma)` with `sigma = d^(1/2) sigma_0`
a bounded `C^9` object. Nothing is loosened.

## 2. Sources, and what was actually read

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 4, equations (1) to (5), and section 3's
  angular equations, **read in full in this and the previous pass.** Taken as written, not rederived.
  Supplies `D(t)`, `U = p^6 xi^3 u`, `e0^2 = 1 - 2 q0 D/(rho K)`, `W = W0(1 + p^4 W0^2 h)`, the turn
  rate `1/(2 pi I^3) + O(p^6 xi^3)`, and "the frame and apsides move by `O(p^4)` per unit chi, for
  `c = O(p)`, for `psi` the frame terms cancel".
* [Note 52](../notes/52-b-averaging.md) section 1. **Read in this pass** (previously only quoted
  through note 185). It gives `U` analytic of size `O(eps^6)` and divisible by `t^3`; note 185 (1)
  extracts the `xi^3`, bundling the leading mean `-<Psi>` into `u`. This is the source of `U-A`.
* [h4-k3-twist-action-asymptotic-return](h4-k3-twist-action-asymptotic-return.md). **Read in full.**
  The closed Kepler action, the `C^9` remainder `delta S = p^3 s`, and the `first-variation` `(14')`.
* [h4-k3-twist-hj-action-regularity](h4-k3-twist-hj-action-regularity.md). **Read in full.** The
  eccentric-anomaly change of variable giving `delta Phi = p^3 s`, `s` `C^9`, `d`-free, integrand
  `W u(W/q0)` with no `1/W`; and its `JACOBI-HJ` first-order shift whose second-order correction
  `(4.2)` is the premise **resolved here** (section 4).
* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) and
  [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md). **Read in full.** The
  chart dichotomy, the exact shift `D_B = D + p^4 Theta`, the prefactor `c(t)`, the psi-clock proof
  of `(1),(2)`, and the `O(p^6)` psi-clock bound on `Delta`. Used for comparison and for section 6.
* [h4-k3-twist-centred-return-integral](h4-k3-twist-centred-return-integral.md). **Read.** The
  independent weighted-normal-form route to the same `(1),(2),(3)` and the same `c(t)`.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) and
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md). **Read.** Sources of `N185-3`,
  `N185-4`; conditional on their own reads.
* Textbook, **not looked up**: Jacobi `T = dS/d eps`; differentiation under the integral with a
  uniform bound; enclosed-area smoothness (turning-point substitution `u = p_R`, section 4); chain
  rule, implicit function theorem, Faa di Bruno; `||fg||_{C^8} <= 2^8 ||f||_{C^8} ||g||_{C^8}`.
* **No paper is used.** The section-4 toy is a scratch numeric check (evidence only); no number below
  is a float.

The named `sorry` steps are the seven inputs of section 1. The textbook facts and the hand steps of
sections 3 to 6 are also not checked by the program (chemlean has no derivatives or integrals); they
are written out at their points of use.

## 3. The exact Kepler factor, and the sharp `d^{1/2}`

By `U-A` the F-free energy, after the chart change, is

    E = -1/(2 I^2) + rho B + U,          U = p^6 xi^3 u,

with `u` smooth, `C^9`-bounded, free of `p`, `d`, independent of the inner longitude. Since `U` and
`B` do not depend on the inner longitude, `I` and `t` are exact constants, and the outer motion is the
autonomous planar Kepler problem with potential `V_eff = rho H^2/(2R^2) - rho K/R + U` at the
conserved outer energy `H_out = rho B + U = -p^2 D`.

**The singular factor is exact.** Let `S_K` be the Kepler action at the same energy
`eps = H_out/rho`. The radial (abbreviated) Kepler action is closed:

    I_r^K = -H + K (-2 eps)^(-1/2),      S_K = 2 pi I_r^K,
    dS_K/d eps = 2 pi K (-2 eps)^(-3/2).                                     (4)

(The `-H` is `eps`-independent, so it does not enter `dS_K/d eps`; the sibling's `Phi_K` differs from
`S_K` by `2 pi H` and has the same `eps`-derivative.) Substituting `-2 eps = 2 p^2 D/rho` gives
`p^3 T_K = 2 pi K (rho/(2D))^(3/2)`, exact (program `the_outer_kepler_period_is_the_exact_main_term`).

**The exact Kepler scale.** With `H = sqrt(K)/p + O(1)` (note 185 section 2) the term
`K(-2eps)^(-1/2) = p^(-1) d^(-1/2) K (rho/(2 j g))^(1/2)` while the `-H` term is `O(p^(-1))`, so

    S_K = p^(-1) d^(-1/2) kappa(j),   kappa(j) = 2 pi K (rho/(2 j g))^(1/2) + O(d^(1/2)),

`kappa` `C^infinity`, bounded above and below on `j in [1,6]`
(`the_kepler_scale_is_p_inverse_d_inverse_half_times_kappa`).

**The sharp power of `sigma` (derived).** The sibling proves, given `U-A`, the exact tidal remainder
`delta S = S - S_K = p^3 s(j,z)`, `||s||_9 <= C`, `s` free of `p` and `d`, no `1/W` (section 4
re-derives this by the moving-endpoint identity). Its route is the exact Kepler change of variable:
in the eccentric anomaly `E`, `U dt = p^6 (1-e^2)^3 u dE/(q0^3 n (1 - e cos E)^2)` and using
`dE/d psi = (1-e^2)^(1/2)/W`, `1 - e cos E = (1 - e^2)/W`, the `(1-e^2)` powers cancel exactly,
leaving the integrand `W u(W/q0)` with no `1/W`; then `(1-e^2)^(3/2)/n = q0^(3/2)/(p^3 K^(1/2))`
kills `D`. By definition `sigma = delta S/(p^4 S_K)`, so

    sigma = p^3 s/(p^4 . p^(-1) d^(-1/2) kappa) = d^(1/2) . s/kappa =: d^(1/2) sigma_0,
    sigma_0 = s/kappa in C^9,  ||sigma_0||_9 <= C' .                                  (6)

This is the sharp `H-REG`: the reciprocal `d`-powers meet exactly and the surviving power is
`d^(1/2)`, with `sigma_0` `d`-free
(`the_sharp_action_power_is_d_half_given_the_sibling_p3_tidal_remainder`).

**The Legendre energy derivative (proved, not assumed).** The band energy is `eps = -p^2 D(t)/rho`
with `D = D(dt)`, so at fixed `(p, d, H, z)` the map `j <-> eps` is a diffeomorphism of `[1,6]` and

    d/d eps = (dj/d eps) d/dj   at fixed (H, z),     dj/d eps = -rho I^3/(p^2 d).      (7)

Here `dj/d eps = -rho/(p^2 d D'(t)) = -rho I^3/(p^2 d)` since `D'(t) = 1/I^3` (H-DPRIME); this is
**exact**, a `C^infinity` function of `j` with `||dj/d eps||_8 <= C/(p^2 d)`
(`the_energy_derivative_of_the_centred_coordinate_is_minus_rho_I_cubed_over_p_squared_d`). Since
`sigma = d^(1/2) sigma_0` has the full `d`-dependence `d^(1/2)` (constant in `j`), the on-shell
`j`-derivative is `d_j sigma = d^(1/2) G` with `||G||_8 <= ||sigma_0||_9 <= C`, so

    d sigma/d eps = (dj/d eps) d_j sigma = -rho I^3 G/(p^2 d^(1/2)),
    ||d sigma/d eps||_8 <= C/(p^2 d^(1/2)).                                          (8)

This is `LEG-D`, sharpened and derived from the value regularity
(`the_legendre_energy_derivative_of_sigma_is_bounded_by_the_value_regularity`).

## 4. The exact action, the moving-endpoint identity, and the second order

**The interpolated problem.** For `theta in [0,1]` let `H_theta = p_R^2/2 + V_K(R) + theta U(R)` at
the conserved energy `H_out`, with `V_K = rho H^2/(2R^2) - rho K/R` and `p_R = p_R^theta =
sqrt(2(H_out - V_K - theta U))`. Let `R_-(theta) < R_+(theta)` be its two turning points
(`V_K'(R_±) ≠ 0`; the perturbation is small, so they stay nondegenerate), and let
`T(theta)` be its period. The abbreviated action is the enclosed level-curve area

    S(theta) = ∮_{H_theta = H_out} p_R dR = 2 ∫_{R_-(theta)}^{R_+(theta)} sqrt(2(H_out - V_K - theta U)) dR.

`S(0) = S_K` (equation (4)), `S(1) = S`.

**Moving-endpoint identity (proved).** For every `theta`,

    S'(theta) = -∮ U dt_theta = -∫_0^{T(theta)} U(R_theta(t)) dt.                    (9)

*Proof.* Differentiate `2 ∫_{R_-}^{R_+} sqrt(2(H_out - V_K - theta U)) dR` in `theta`. At fixed `R`
the integrand has `theta`-derivative `(1/2)(2(H_out-V_K-theta U))^(-1/2)(-2U) = -U/p_R^theta`; summed
against `2 dR` this is `-∮ U dt_theta` (`dt_theta = dR/p_R^theta`). The two boundary terms are
`± 2 sqrt(2(H_out - V_K - theta U))·R_±'(theta)`, and each carries the factor `p_R^theta(R_±,theta) =
0`, so **both vanish exactly**. ∎

The identity is exact at every `theta`, not asymptotic. Its `theta -> 0` limit is the exact
first-order tidal action shift

    S'(0) = -∮ U dt_0 = -∫_0^{T_K} U dt,                                             (10)

which is the `JACOBI-HJ` first-order premise of the sibling leaf. With `U = p^6 W^3 u/q0^3` and
`dt_0` the Kepler time measure, the sibling's change of variable (section 3) evaluates (10) as
`p^3 s_1`, `s_1 in C^9(j,z)`, `d`-free, no `1/W`.

**Second-order remainder: what is true and what is open.** Integrate (9) in `theta`:

    delta S = S(1) - S(0) = -∫_0^1 ∮ U dt_theta dtheta = -∮ U dt_0 + delta^2 S,
    delta^2 S := S(1) - S(0) - S'(0).                                                (11)

The naive fixed-contour second coefficient `∮ U^2/p_R^3 dR` diverges at the turning points. A prior
pass regularized it by the pointwise identity `dt_theta - dt_0 = 2 theta U dR/((p_R^theta p_R^0)
(p_R^theta + p_R^0))` (from `(p_R^0)^2 - (p_R^theta)^2 = 2 theta U`) and wrote

    delta^2 S = -2 ∫_0^1 theta ∮ U^2 dR /(p_R^theta p_R^0 (p_R^theta + p_R^0)) dtheta.   (12)

**This formula is not exact.** The periods integrate over `theta`-dependent intervals
`[R_-(theta), R_+(theta)]`; comparing integrands at fixed `R` drops a moving-endpoint boundary term of
the same order, and dropping it reverses the sign: on the toy `V = 1/R^2 - 1/R`, `U = const`,
`H_out = -0.2` the true `delta^2 S` is positive and scales like `U^2`, while (12) is negative and
scales like `U^{3/2}/|V'|` (scratch numeric, not kept). The program's scalar identity
`the_action_difference_splits...` checks only the pointwise algebra, not that (12) equals `delta^2 S`.

**SO2 (honest, conditional).** `delta^2 S` is the exact second difference of the enclosed area
`S(theta)`, which is analytic in `theta`: the level oval `{p_R^2/2 + V_K + theta U = H_out}` deforms
smoothly with radius of convergence set by the energy width `Delta E` (large compared with `U` on the
band). Write `S(theta)/S_K = f(theta s)`, `s = U/Delta E`, `f` analytic, `f(0) = 1`. Then
`delta^2 S = S_K[f(s)-1-s f'(0)] = O(S_K (delta S/S_K)^2)`, using a bounded ratio `f''/f'^2` of the
first two Taylor coefficients. Since `delta S/S_K = p^4 d^{1/2} sigma_0`,

    delta^2 S = O(S_K p^8 d) = O(p^{3+kappa} d^{1/2})  (kappa = 4 in the area-gap reading),      (12')
    R_{delta^2 S} <= ||d(delta^2 S)/d eps||/T_K <= (1/(p^2 d))·p^{3+kappa}·p^3 d^{3/2} = C p^{4+kappa} d^{1/2} <= C p^4.  (13)

So the shift cannot threaten the `O(p^4)` bound for **any** `kappa > 0`; with `kappa = 4` the
contribution `O(p^8 d^{1/2})` is two powers of `p` below the main. The exact `kappa` is a
non-load-bearing hand estimate, not pinned: area gap gives `kappa = 4` (`p^7`), a near-root reading
`kappa = 2` (`p^5`), a scratch toy (evidence only) a positive `U^2 = O(p^{12})`. Replacing `p^7` by
`p^5` would *widen* the bound, so it is not done. **The load-bearing premise is the coefficient, not
the exponent: the step uses a bounded enclosed-area coefficient, the same `C^9` `d`-free smoothness
`H-REG` carries.** It is therefore conditional on `H-REG`, carried as the sorry `SO2-ANALYTIC`; the
earlier claim to have removed the worry independently was wrong. A negative `d`-power in `f''/f'^2`
is the failure mode that would raise the centred error above `p^4`.

**The analytic input that remains** is the `C^9` `d`-free smoothness of the enclosed area `S(theta)` in
the section data, which is `H-REG`'s content; it is a standard fact, is not machine-checkable here, and
is carried as the sorry `H-REG`. Its failure mode (a `xi^{-1}` pole in a correction of `N185-3`,
`N185-4` or `ETA-SMOOTH`) would raise the centred error to `O(p^4/d)`, ruled out by `U-A` (section 9).

## 5. First variation: the return time, and the sharp d-cancellation

Differentiate `S = S_K (1 + p^4 sigma)` in `eps` at fixed `H`:

    T = dS/d eps = (dS_K/d eps)(1 + p^4 sigma) + S_K p^4 d sigma/d eps,
    (T - T_K)/T_K = p^4 [ sigma + A d sigma/d eps ],      A := S_K/(dS_K/d eps).       (14)

**Size of A.** From (4), the Kepler term of `S_K` over `dS_K/d eps` is
`(-2eps) = 2 p^2 D/rho = O(p^2 d)`; the `-H` part contributes `-H(2p^2D/rho)^(3/2)/(2 pi K) =
O(p^2 d^(3/2)) = O(p^2 d)`, absorbed. Hence

    A = p^2 d A_0(j),     A_0 = 2 j g(j)/rho + O(d^(1/2)),   ||A_0||_8 <= C
    (`the_kepler_ratio_A_is_p_squared_d_times_a_bounded_function_of_j`).

**The exact cancellation.** By (8), `d sigma/d eps = -rho I^3 G/(p^2 d^(1/2))`. Hence

    A d sigma/d eps = (p^2 d A_0)(-rho I^3 G/(p^2 d^(1/2))) = -rho I^3 A_0 G d^(1/2),   (15)

of size `O(d^(1/2))`. The two explicit `d`-powers are reciprocal and cancel as scalars; what remains
is the sharp `d^(1/2)` of `sigma` times `C^8` functions
(`the_d_factors_in_the_legendre_derivative_cancel_sharply`). Thus

    R = (T - T_K)/T_K = p^4 [ sigma + A d sigma/d eps ] = p^4 d^(1/2)(sigma_0 - rho I^3 A_0 G),
    ||R||_8 <= C p^4 d^(1/2) <= C p^4.                                               (16)

This is (1): combine (16) with the exact `T_K` of (4). The second-order part adds only
`O(p^8 d^{1/2})` (section 4, (13)).

**Why eight derivatives need `C^9`, and where the `d^{1/2}` enters.** In (16) we need `sigma` in
`C^8` and `d_j sigma` in `C^8`, so `sigma` is needed in `C^9(j,z)` jointly. The surviving `d^(1/2)`
is the scalar from (6); the `C^8` control of `sigma` and `A_0 G` is `d`-free. Power count:
`p^4 . d^(1/2) . 1`.

**No eta in the derivative.** `eta` enters only through `I_inf = 1 + O(eta p^2)`, constant in `j`;
every `j`-derivative never hits `I_inf`, so (16) carries no `eta` (the `eta` is at relative
`1 + O(eta p^2)` inside the bounded factors).

## 6. Legendre transform: the turns `omega`, and `Delta = O(p^6)` given the reads

By `ETA-SMOOTH` the inner longitude rate in turns is `1/(2 pi I^3) + p^6 xi^3 h`, `h` `C^9`-bounded,
`xi = W/q0`. Since `omega = T/(2 pi I^3) + (1/2 pi)∫_0^T p^6 xi^3 h dt` and `I` is constant on the
circuit, with `H-LEG` `p^3 omega = p^3 T/(2 pi I^3) + Delta`,

    Delta = (p^3/2 pi) ∫_0^T p^6 xi^3 h dt.                                          (17)

**The coefficient is `O(p^6)`, not `O(p^4)`.** By (17) and the exact outer clock `p^3 dt/d psi =
q0^(3/2)/(sqrt K W^2) F4` (r3-k3-twist-C8 section 3.4, `F4 = 1 + O(p^4)`), the integrand measure is

    p^6 xi^3 h . p^3 dt/d psi = p^6 (W/q0)^3 h . q0^(3/2)/(sqrt K W^2) F4
                              = p^6 W h F4/(q0^(3/2) sqrt K) = p^6 W . (bounded),        (18)

a **positive power of `W`** (no `1/W`), so `∫_0^{2 pi} p^6 W . (bounded) d psi = O(p^6)`,
using `∫_0^{2 pi} W d psi = 2 pi`. Hence `Delta = O(p^6)` GIVEN the read `ETA-SMOOTH` and the exact
clock (`the_longitude_rate_correction_coefficient_is_p6_so_delta_is_absolute_p6`,
`the_rate_correction_times_the_time_measure_is_p6_w`). This is not an independent derivation of
`dU/dI`; it restates those reads. The order is settled **given them**. The previous
pass's alternatives `O(p^4/d)`, `O(p^4 d^{-3/2})` came from writing `dU/dI = (1/p^2) dU/dt` and
bounding only the partial `t`-derivative; the full `dU/dI = 2 pi p^6 xi^3 h = O(p^6)` includes the
dominant term, so those counts are **over-estimates**. (The `I` enters `U` also through `W`, `q0` and
the section `psi`, whose derivatives are `O(1)`.)

**The turns.** The main term of `p^3 T/(2 pi I^3)` is `(K/I^3)(rho/(2D))^(3/2) >= c_0 d^(-3/2)` with
`c_0` fixed positive, and its reciprocal has `C^8` norm comparable to itself because `D = d j g(j)`,
`j in [1,6]`. Hence

    Delta / main = O(p^6 d^(3/2)) <= C p^4     (0 < p <= 1, 0 < d <= 1),              (19)

(`the_absolute_p6_longitude_correction_is_relative_p4`). Therefore (2) holds with
`r = R + Delta/main`, `||r||_8 <= C p^4`. The `I^3` cancels between `T` and `omega` exactly
(`the_time_prefactor_carries_the_extra_inner_action_cube`), so the time `T` carries no inner action
and `omega` does.

## 7. The exact prefactor against `Omega_0(t)`, and eta only in the value

The exact scalar identity is

    P(D) := (K/I^3)(rho/(2D))^(3/2) = c(t) Omega_0(t),   c(t) = I_inf^(3/2)(1+p^2 t/(2 I_inf))^(-3/2).  (20)

Indeed `(1/I^3)(t/D)^(3/2) = c(t)`
(`the_exact_prefactor_is_I_inf_to_the_three_halves_times_the_centring_factor`). For `p^3 T` the
exact prefactor is `2 pi I^3 c(t)`; for `p^3 omega` it is `c(t)`.

**Value.** Write `I_inf = 1 + e_eta`, `|e_eta| <= C eta p^2`, and `A = p^2 d/(2 I_inf) = O(p^2 d)`.
Then `c(t) = I_inf^(3/2)(1 + A j)^(-3/2)` and

    c - 1 = (I_inf^(3/2) - 1)(1+Aj)^(-3/2) + [(1+Aj)^(-3/2) - 1] = O(eta p^2) + O(A j) = O(p^2(eta+d)).  (21)

**Derivative.** For `k >= 1`, `D_j^k c = I_inf^(3/2) A^k` times a bounded factor, so
`|D_j^k c| <= C_k (p^2 d)^k <= C_k p^2 d`. Because `I_inf^(3/2) = O(1)` is constant in `j` and
`A = O(p^2 d)`, the right side has **no `eta`**. For `C_T = I^3 c`, written exactly as
`I^3 c = I_inf^(9/2)(1+2Aj)^3(1+Aj)^(-3/2)`, the value is `1 + O(p^2(eta+d))` and
`D_j C_T = O(A) = O(p^2 d)`, no `eta` (`the_prefactor_value_has_eta_and_d_but_its_j_derivative_has_no_eta`,
`the_value_error_and_the_differentiated_error_have_different_carries_eta`,
`the_j_derivative_of_the_time_prefactor_also_has_no_eta`).

**Combining.** Against `Omega_0(t)`, `p^3 omega/Omega_0 = c(t)(1+r) = 1 + (c-1) + cr` and
`p^3 T/Omega_0 = 2 pi C_T(t)(1+R) = 2 pi[1 + (C_T-1) + C_T R]`. The value error is
`O(p^2(eta+d)) + O(p^4)`; the differentiated error is `O(p^2 d) + O(p^4 d^{1/2})`. This is (3). The
`p^2 d` is exactly the `j`-derivative of the prefactor scalar; it is not an `O(p^4/d)` term.

## 8. Every `d`-dependent derivative

The audit the task asks for. All `d`-dependence is one of the following, and in each case it causes
no loss.

| Place | `d`-dependence | derivative cost |
| --- | --- | --- |
| Operator | `t = d j`, so `d/dt = d^(-1) d/dj` | `d/dj` on `j in [1,6]` is `O(1)`; `d` is only the scalar `t = dj`. |
| `D(j) = d j g(j)` | explicit factor `d` | `D'(t) = g + j g' = 1/I^3 in [1/2,2]` (H-DPRIME). |
| `eps = -p^2 D/rho` | `d eps/dj = -(p^2 d/rho) D'` | `O(p^2 d)`; `dj/d eps = -rho I^3/(p^2 d)`, exact. |
| band width | `u2 = -2q0 eps/(p^2 K)` spans `O(d)` | `d eps/d u2 = O(p^2)`; band in `eps` is `O(p^2 d)`. |
| `A = S_K/(dS_K/d eps)` | `A = p^2 d A_0(j)` | `||A||_8 <= C p^2 d`. |
| `sigma = d^(1/2) sigma_0` | explicit `d^(1/2)` | `d_j sigma = d^(1/2) G`, `||d_j sigma||_8 <= C d^(1/2)`. |
| `d sigma/d eps = (dj/d eps) d_j sigma` | `d^(-1/2)/(p^2)` | `||d sigma/d eps||_8 <= C/(p^2 d^(1/2))` by (8). |
| product `A d sigma/d eps` | `d * d^(-1/2)` | `O(d^(1/2))`; exact cancellation (15). |
| `delta^2 S` (section 4) | `O(p^{3+kappa} d^{1/2})`, `kappa > 0`, `SO2-ANALYTIC` | contribution `O(p^{4+kappa} d^(1/2))` by (13). |
| `Omega_0(t)` | `d^(-3/2) K (rho/(2j))^(3/2)` | `d` is a scalar; relative `j`-derivative `O(1)`. |
| prefactor `c(t)` | `A = p^2 d/(2I_inf)` | value `O(p^2 d)`, derivative `O(p^2 d)`, no `eta`. |
| `Delta` (turns) | `O(p^6)` given `ETA-SMOOTH` + clock (reads) | relative `O(p^6 d^(3/2)) <= C p^4` by (19). |
| endpoints `psi_0, psi_end` | length `2 pi + O(p^4)` in `C^8` | inside `H-REG`; not differentiated here. |

So the `d`-scaling causes no loss. The reciprocal `d`-powers in `A` and in `d sigma/d eps` come from
the same band width `O(p^2 d)` and cancel exactly, leaving the sharp `d^(1/2)`. This is the precise
sense of "`d` enters only through `j = t/d`".

## 9. Frame and chart terms, N185-3, N185-4

The frame `(f,g,m)`, the spin cosine `c_sp = sigma_s p + p^2 v`, and the chart change `CHG` enter the
action only through `u` in `U = p^6 xi^3 u` and through the definition of `W`. Both alignments are
covered: note 185 section 3 sets `theta = 0` for alignment and `theta = pi` for opposition, each
with the section near periapsis, so the centred-chart statements are section-independent and the read
[r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) covers both; no alignment case is dropped.

* **CHG (read, note 185 section 2).** The changes of `N, zeta, xi` are `O(p^7 xi^4)`, `O(p^7 xi^4)`,
  `O(p^7 xi^5)`, with derivatives. After the `xi^3` extraction these are below the `p^4` relative
  scale and are `C^9` functions of the section data; they add to `sigma` inside `H-REG`.
* **Frame terms (N185-3, read).** For `c = O(p)` the frame and apsides move by `O(p^4)` per unit
  `chi`, and for `psi` they cancel exactly; the frame contributes to `u` at relative `O(p^4)`, no `1/W`.
* **N185-3 (read).** At fixed `psi` the slow state is `C^8` in `(j,z)` with bounds free of `p,d`; the
  outer elements and anomalies are smooth through `W = 0`. This supplies the section data used in
  (10) and (18) and the endpoint bounds.
* **N185-4 (read).** `W = W0(1 + p^4 W0^2 h)`, `h` `C^9`; `e - e0 = p^4 W^3` times a smooth bounded
  function. This supplies the section energy root.

None is rederived here; they are the named `sorry` steps. Their role is to make `H-REG` and `H-LEG`
true; they do not enter the algebra of sections 3 to 7.

## 10. The dichotomy: `O(p^4 + p^2 d)` against `O(p^4/d)`

* **Centred chart, exact prefactor.** The relative error and its first eight `(j,z)`-derivatives are
  `O(p^4 d^(1/2))`, a fortiori `O(p^4)`, constants free of `d` for every `0 < d <= d0` (sections 3, 5).
  This is `(1),(2)` and needs no lower bound on `d` beyond `d > 0`.
* **Centred chart, against `Omega_0(t)`.** Value error `O(p^4 + p^2(d+eta))`; every positive
  `j`-derivative `O(p^4 d^(1/2) + p^2 d) = O(p^4 + p^2 d)`, and the `p^2 d` is the exact prefactor
  derivative, `eta`-free (section 7). So the differentiated twist/return-time error is
  `O(p^4 + p^2 d)`, **not** `O(p^4/d)`.
* **Physical chart.** A different chart. From
  [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) (read, not rederived), the exact shift is
  `D_B - D = p^4 Theta`, `Theta = (gamma/2) W0^3(1+O(p^2)) > 0` at a periapsis section. With
  `x = p^4 Theta/D ~ p^4/d`, exactly `p^3 omega = P(D_B)(1+x)^(3/2)(1+r)`, so the mismatch is
  `(1+x)^(3/2) - 1 + O(p^4) = O(p^4/d)` when `x` is bounded. But the physical band is a chart on the
  centred band only when `4 p^4 Theta_max <= d` (i.e. `d >= C p^4`); below `d < p^4 theta_m/12` it
  maps to centred `t < 0`, so the two positive bands are not compared. Hence `O(p^4/d)` is **not** an
  error bound on the centred H6 band, and H64 (centred `j`) never takes it.

## 11. What is open, honestly

1. **H-REG and SO2-ANALYTIC** (sorries): the value regularity `delta S = p^3 s`, `s` in `C^9(j,z)`
   with fixed-tube bounds and no `1/W` pole, and the bounded enclosed-area second coefficient that
   makes `delta^2 S = O(p^{3+kappa} d^{1/2})` benign for `kappa > 0`. Hand-proved in the sibling
   given `U-A`; section 4's earlier "exact" form (12) is corrected to a conditional analyticity
   bound, so the only residual analytic step is the `C^9` `d`-free smoothness of the enclosed area in
   the section data. Its failure (a `xi^(-1)` pole) would raise the centred error to `O(p^4/d)`.
2. **U-A, CHG, N185-3, N185-4, ETA-SMOOTH** (sorries): reads of note 185 sections 1 to 4; `U-A` also
   reads note 52 section 1 this pass.
3. **Given the reads:** the turns correction `Delta` is `O(p^6)` given `ETA-SMOOTH` and the exact
   clock (section 6), so its order is no longer ambiguous *given those reads*. **Corrected this
   pass:** the earlier "exact" second-order action form (12) was wrong (moving endpoints); the
   surviving second-order bound is conditional on `H-REG` via `SO2-ANALYTIC` (section 4).
4. **Not claimed:** sharpness of the exponent (no smaller power is shown); any `p`-derivative; the
   value of the constant; the case `d <= 0`. The `F`-restoration is not in this leaf (`G6` of note
   185 (6)); the stated results are `F`-free.
5. **Strict closure: no.** Seven named `sorry` steps (six reads plus `SO2-ANALYTIC`), read-only joins
   into note 185, the enclosed-area smoothness, and no independent whole-argument check. Conditional
   progress is not closure.

## 12. Checks run

    uv run chemlean three_bodies/leaves/h4-k3-twist-action-p4-preservation.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-action-p4-preservation.chem.py

Result: "not finished (31 theorems; resting 7 on sorry, 17 on assumptions)". `--sorries` lists exactly
`H-REG`, `SO2-ANALYTIC`, `U-A`, `CHG`, `N185-3`, `N185-4`, `ETA-SMOOTH` (seven gaps). The section-4/6
scalar theorems (`the_action_derivative...`, `the_moving_endpoint_boundary_term...`,
`the_action_difference_splits...` pointwise only, `the_second_order_remainder_is_benign` conditional
on `SO2-ANALYTIC`, `the_rate_correction_times_the_time_measure_is_p6_w`,
`the_longitude_rate_correction_coefficient_is_p6_so_delta_is_absolute_p6`) pass, so the sorry count is
7. `ruff check` and `ruff format --check` pass. The full suite, full-repo `ruff`, and
`general_theorem.chem.py --sorries` belong to the final judge; no repo float run; the section-4 toy
was a scratch numeric check (evidence only). Only the two assigned files were written.

## 13. The step this supplies to the parent

k3-twist asked to settle the differentiated twist error `O(p^4 + p^2 d)` versus `O(p^4/d)` and the
value-versus-derivative clause, including `N185-3`, `N185-4`, the centred return time, the
frame/chart terms and every `d`-dependent derivative. This leaf supplies: the Legendre transform
preserves the scalar `O(p^4)` action error in `T` and `omega` through eight `(j,z)`-derivatives with
`d`-free constants, with the sharp bound `O(p^4 d^(1/2))`; the sharp `d^(1/2)` power of the action
remainder derived from the sibling's `delta S = p^3 s` and the exact Kepler scale; the Legendre
energy derivative derived from the value regularity; the **exact moving-endpoint identity** making
the first-order action shift exact, and the second-order remainder bounded as `O(p^{3+kappa} d^{1/2})`
for `kappa > 0` and benign only under `H-REG` (the earlier "exact" second-order form is corrected,
`SO2-ANALYTIC`); the **turns correction `Delta = O(p^6)` given the reads**; the exact prefactor `c(t)`
(and `2 pi I^3 c` for `T`) with value `O(p^2(d+eta))` and `j`-derivative `O(p^2 d)`, `eta` only in
the value; and the chart dichotomy locating `O(p^4/d)` in the physical chart, valid only for
`d >= C p^4`. It does not close k3: `H-REG`, `SO2-ANALYTIC` and the five note-185 reads are open,
and the parent H64 still needs the `F`-restoration and the width exponent.
