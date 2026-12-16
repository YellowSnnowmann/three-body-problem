# h4-k3-twist-parent-rebasing: the pole resolved, the exact centred error, and the parent inserts supplied

Lemma `h4-k3-twist-parent-rebasing` (serves k3-twist / H6 / H41 / C0 / ledger / H64, kind reduction).
Checks: [h4-k3-twist-parent-rebasing.totum.py](h4-k3-twist-parent-rebasing.totum.py).

**Status: proved-conditional.** `strict_closed = false`: named reads and the two bookkeeping items
remain (section 12).

The substantive advance of this third pass is that the **k3 pivot is resolved**. [H-ROUND3](H-ROUND3.md)
states it: "The pivot is whether a correction in N185-3, N185-4 or ETA_SMOOTH can carry a `1/W`
(`xi^-1`) pole. Note 185 section 3 asserts there is none, but this is not rederived. If one exists,
the centred error becomes `O(p^4/d)`." The previous two passes *read* the `C^8` bound of the correction
factors from note 185; the pivot is exactly the fear that a `(j,z)`-derivative manufactures a `1/d`.
Section 3 **proves** it does not, from one structural fact:

> **every `(j,z)`-derivative of the frozen eccentricity `e_f` is `O(d)`.**

Because `e_f = sqrt(1 - 2 q_f D/(rho K))` with `D = O(d)` whose derivatives are `O(d^k)`, and
`q_f = 1 + O(p)` with derivatives free of `d`, every `d^k_{(j,z)} e_f` is `O(d)`; so `W_f = 1 + e_f cos psi`
has all its `(j,z)`-derivatives `O(d)`, and with `W_f >= c d` (the outer orbit is near-parabolic,
`1 - e_f ~ 2 q_f D/(rho K)`) the log-derivative `(d^k W_f)/W_f` is bounded. Each Faa-di-Bruno term of
`d^k(1/W_f^2)` is then `w^{-2}(C d/w)^m <= w^{-2}(C/c)^m`, a constant multiple of `1/W_f^2`: **no
power of `d`**. With that, the centred differentiated error is `O(p^4)` with constants free of `d`.

**What the answer to the core question is.** `O(p^4 + p^2 d)` and `O(p^4/d)` are not two competing
errors of the map. The map's error is `O(p^4)` (section 5). The `p^2 d` is the mismatch of the exact
prefactor `Omega~(t) = K(rho/(2D(t)))^{3/2}` from the simple closed form `Omega_0(t) = K(rho/(2t))^{3/2}`,
an **exact scalar identity** `Omega~ = c(t) Omega_0` with `c(t) - 1 = O(p^2(d + eta))` (section 8). The
`p^4/d` is the mismatch of `Omega~` from the physical benchmark `Omega_0(D_B)`, again **exact**: the
shift `D_B - D(t) = p^4 Theta` is absolute, so the benchmark ratio is `(t/D)^{3/2}` evaluated at the
wrong point (section 2). Neither is an error of the dynamics; both are readings of the same `r`.

`read-only joins` remain (`U-A`, `U-A-SIZE`, `RATES-FLOW`, `CS2-exact`, `B-kepler`, `F-drift`,
`H41-rest`, `N185-4-ROOT`, `CHART`, `G6`), as does the sharpness obstruction `SHARP-P4` and the two
bookkeeping items `PARENT-WRITE`, `SECOND-READ`.

## Sources, and whether read

**Read in this pass.** [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 7 in full.
[Note 52](../notes/52-b-averaging.md) sections 1 to 4. [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md),
[r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md),
[r3-k3-twist-band-recentering](r3-k3-twist-band-recentering.md),
[r3-k3-twist-frame-term](r3-k3-twist-frame-term.md),
[r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md),
[r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md),
[r3-k3-twist-leaf-edit-list](r3-k3-twist-leaf-edit-list.md),
[h4-k3-twist-tail-parent-assembly](h4-k3-twist-tail-parent-assembly.md),
[h4-k3-twist-eccentric-anomaly-integrand](h4-k3-twist-eccentric-anomaly-integrand.md),
[r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) sections 0 to 3,
[r2-g2-p0-ledger-h41-h43](r2-g2-p0-ledger-h41-h43.md) sections 1 to 3,
[r2-g6c-h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md) sections 3.4, 4,
[LEAF_B.md](../../LEAF_B.md) sections H/H6/H7, [H-ROUND3.md](H-ROUND3.md). All read here, not quoted.

**Read as standard, not from a paper.** The Kepler relations of section 4; Gronwall; smooth
dependence of ODE solutions on data; the implicit function theorem; Faa di Bruno;
`||fg||_{C^8} <= 2^8 ||f|| ||g||`. No paper is quoted. Nothing below rests on a paper that was only
quoted.

**Not read here.** Notes 95, 183, 184, 187 at first hand (known through the leaves above, which read
them). No float run is made; every number is exact or a read.

## 0. Setting

Units of note 95, floor one, unequal inner masses, pair 12 closest at launch. `p = rho sqrt(K)/|L|`,
`0 < p < p0`, `|E + 1/2| <= eta p^2` (eta a fixed constant). Band `d <= t <= 6d`, `j = t/d in [1,6]`,
`0 < d <= d0`, `eps = p d`. Centred chart of note 185: `I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`,
`D(t) = t(I + I_inf)/(2 I^2 I_inf^2)`. Physical chart `t_B = -rho B_phys/p^2`.
`Omega_0(s) = K(rho/(2s))^{3/2}`, `P(D) = K I^{-3}(rho/(2D))^{3/2}`, `Omega~(t) = K(rho/(2D(t)))^{3/2}`.
Outer Kepler: binding `B`, semimajor axis `a`, eccentricity `e`, mean motion `n`, eccentric anomaly
`E`, true anomaly `psi = theta - phi`, `W = 1 + e cos psi`, `q0 = p^2 H^2/K`, `xi = W/q0 = 1/(p^2 R)`.
Frozen entry quantities get a subscript `f`. `||.||_8` is the `C^8` norm in `(j,z)`.

The exact identity used throughout is note 185 (1): `-rho B = p^2 D + U + F`.

## 1. Statement

Fix the masses. With constants free of `p` and `d` unless a `d`-power is shown:

* **(T0) The centred error is `O(p^4)`, no `d`.** `p^3 T = 2 pi Omega~(t)(1 + R)` with
  `||R||_{C^8(j,z)} <= C p^4`, for **every** `0 < d <= d0`. This holds because **no correction carries
  a `1/W` pole** (section 3). The turns `omega` have the same.
* **(T1) The three readings are one statement.** `Omega~ = c(t) Omega_0(t)` and
  `Omega_0(D_B) = Omega~(t)(1+x)^{-3/2}` are both exact; `c - 1 = O(p^2(d + eta))` and `x = p^4 Theta/D`
  with `Theta > 0`. So against `Omega_0(t)`: `O(p^4 + p^2(d + eta))`; against `Omega_0(D_B)`:
  `O(p^4/d)` (the `p^4/d` is the benchmark change of section 2, and `p^4 <= p^4/d` for `d <= 1`).
* **(T2) h41 (B) bound-orbit holds with a p-only condition.** `-rho B = p^2 D + U + F` exactly; `D`
  constant with `F` omitted (CS2-exact); `|U| <= C_U/R^3`; `-B <= K/R` give `R <= 4 rho K/(p^2 d)` once
  `49 C_U p^4 <= 4 (rho K)^3`, a condition on `p` alone. The `t_B` floor `2 C_B p^4 <= d` is gone.
* **(T3) Centred REM_C8.** `||Rem||_{C^8(t)} <= C p^4 d^{-19/2}`, i.e. `a_R = 4`, `B_R = 19/2`.
* **(T4) Centred TWIST-ERR and the ledger.** `|p^3 T - 2 pi Omega_0(t)|` and its first `t`-derivative
  are at most `C(p^4 + p^2(d + eta))` times `Omega_0` and `|Omega_0'|`; the first `j`-derivative of the
  relative error is `C(p^4 + p^2 d)`. Since `p^2(d + eta) <= p` for small `p`, both imply `C(p + p^4)`.
  Ledger entries (i) and (ii-b) are **grade 0** in the centred chart.
* **(T5) The `p^2 d` lower bounds, corrected, and SHARP-P4.** The scalar `d_T - 1` has the eta-free
  positive derivative `d/dt (d_T - 1) = (p^2/2) I_inf^{7/2} g'(u) >= (9/4) I_inf^{7/2} p^2`. The
  **value** error `p^3 T - 2 pi Omega_0(t) = 2 pi Omega_0(t)(d_T(t) - 1)` is a product, and its
  `t`-derivative carries the extra `Omega_0'` term: at leading order `V'/(2 pi Omega_0) =
  -(9/8) I_inf^{7/2} p^2 - (27/4) delta_0 p^2/t`, so it is **negative** and can **vanish** at
  `t = -6 delta_0` (section 8c), where `delta_0 = delta/p^2`, `delta = E + 1/2`. The constant energy
  offset `I_inf^{9/2} - 1 = (9/2) delta_0 p^2 + O(p^4)` is not killed by `d/dt`, because it
  multiplies the `t`-dependent `Omega_0`. Hence **both** the value lower bound
  `|V| >= (c_*/2) p^2 d Omega_0` and the derivative lower bound `|V'| >= c p^2 Omega_0` hold only on
  the fixed floor `d >= C eta` (`C` absolute, `C > 6`), not for every `d`; the sub-band
  `d >= c_1 p^2` an earlier draft used is **refuted** at `d ~ eta` (section 8c). The eta-free
  statement is only for `d_T - 1` itself. The `p^4` lower bound against the exact prefactor `Omega~`
  is `SHARP-P4`.
* **(T6) H64 width.** The twist scale needs `a(B - 3/2) < b0`; note 185's `a(B + J + 10) < b0` with
  `J >= 0` implies it.

## 2. The two benchmarks are one identity

The outward Kepler change of variable is exact (note 185 (2)):

    D_B = D(t) + p^4 Theta,   Theta = gamma W0^3/(2 q0)(1 + O(p)),   Theta >= theta_m > 0.      (2.1)

Put `x = p^4 Theta/D`, so `D_B = D(1+x)`. Both prefactors have the form `f(D) = C0 D^{-3/2}`: the
turns use `f = P(D)` (`C0 = K I^{-3}(rho/2)^{3/2}`), the return time uses `f = Omega~(t)` (`C0` the
matching constant). Then, exactly,

    f(D_B) = C0 D_B^{-3/2} = f(D)(1+x)^{-3/2}.                                                  (2.2)

The physical-chart reading of the circuit increment is `f(D_B)(1+x)^{3/2}(1+R)` (chart-split (b);
`x` is the `(3/2)`-power distortion of the `D^{-3/2}` prefactor). Substituting (2.2):

    f(D_B)(1+x)^{3/2}(1+R) = f(D)(1+x)^{-3/2}(1+x)^{3/2}(1+R) = f(D)(1+R).                      (2.3)

**So the two benchmarks carry the same `R`.** The `p^4/d` enters only if one *evaluates the model
`Omega_0` at `t_B` instead of `t`*: `t_B - t` is an **absolute** shift `p^4 Theta` on a variable of
size `d`, so the model ratio `(t/t_B)^{3/2} = (1+x)^{-3/2}` and the excess of the squeeze is
`(1+x)^{3/2} - 1 >= (3/2)x` with `x ~ p^4/d`. That is the model mismatch of band-recentering
section 4, not the error of the map. The program checks (2.2) via `the_two_charts_are_one_identity`
(`f(D_B)^2 (1+x)^3 = f(D)^2`), the squeeze via `the_benchmark_change_is_a_relative_shift_of_size_x`,
and that the physical reading is the cruder one via
`the_physical_benchmark_error_dominates_the_centred_one` (`p^4 <= p^4/d` for `d <= 1`).

## 3. The pivot: no correction carries a `1/W` pole

This is the load-bearing section. The time integrand in the true anomaly is (note 185 section 4)

    p^3 dT/dpsi = (q_f^{3/2}/(sqrt(K) W_f^2)) F1 F2 F3 F4,     F_i = 1 + X_i,                      (3.1)

with `F1 = (q0/q_f)^{3/2}`, `F2 = (W_f/W0)^2`, `F3 = (W0/W)^2`, `F4 = dchi/dpsi`. The only small
denominator is `1/W_f^2`, and `W_f` is smallest at apocentre (`cos psi = -1`). The pivot asks: can a
`(j,z)`-derivative of `1/W_f^2` (or of an `X_i`) be larger than `1/W_f^2` by a power of `1/d`?

**(3a) The structural fact (Lemma N1).** The frozen eccentricity is

    e_f = sqrt(1 - 2 q_f D/(rho K)),   D = D(dj),   q_f = q0 at the section.                      (3.2)

Then `e_f = F(q_f, D)` with `dF/dq_f = -D/(rho K e_f) = O(d)` and `dF/dD = -q_f/(rho K e_f) = O(1)`.
The reads give: `D` comparable to `d` (write `D ≍ d`), with `d^k_{(j,z)} D = O(d^k)` (indeed
`d_psi`-independent, `d_z D = 0`, `d_j D = O(d)`; this is CS2-exact), and `q_f = 1 + O(p)` with
`d^k_{(j,z)} q_f = O(1)` free of `d`
(RATES-FLOW). Two elementary bounds (program `the_frozen_energy_numerator_is_order_d`) give
`D dq_f <= C Q d` and `q_f dD <= C1 d`, so the numerator `-[D dq_f + q_f dD]/(rho K)` of `d e_f` is
`O(d)`; dividing by `rho K e_f >= rho K c` (a constant, `the_frozen_eccentricity_derivative_is_order_d`)
gives

    d_{(j,z)} e_f = O(d).                                                                        (3.3)

Faa di Bruno and the same two bounds give `d^k_{(j,z)} e_f = O(d)` for every `k`: the dominant Faa
di-Bruno terms are either `F^{(m)}(q_f) (d q_f)^m = O(d^m) O(1)` (times lower `d q_f`, no worse than
`O(d)` for `m >= 1`) or the `dF/dD` term `O(1) d^k D = O(d^k) <= O(d)`. So (3.3) holds at every order.

**(3b) From `e_f` to `W_f` (Lemma N2).** `W_f = 1 + e_f cos psi`, and the `(j,z)`-derivative does not
act on `cos psi` (psi is the integration variable, not a coordinate). Hence

    d^k_{(j,z)} W_f = (cos psi) d^k_{(j,z)} e_f = O(d),   k >= 1.                                (3.4)

Also `W_f >= 1 - e_f >= c d`: `W_f` is minimized at `cos psi = -1`, and there
`1 - e_f^2 = 2 q_f D/(rho K)`, so `1 - e_f ≍ q_f D/(rho K) ≍ d`. Therefore the **log-derivative
is bounded**:

    |d_{(j,z)} W_f| / W_f <= C / c =: H,                                                          (3.5)

a constant free of `d` (program `the_log_derivative_of_every_frozen_factor_is_bounded`: `w >= c d`
and `|dw| <= G d` give `|dw/w| <= G/c`).

**(3c) From `W_f` to `1/W_f^2` (Lemma N3).** Each Faa-di-Bruno term of `d^k(1/W_f^2)` has the form
`w^{-2-m} prod_j (d^{b_j} w)` with `sum_j b_j = k`, `m` blocks. By (3.4) each factor is `O(d)`, so

    |term| <= w^{-2-m} (C d)^m = w^{-2} (C d / w)^m <= w^{-2} (C/c)^m,                            (3.6)

a **constant** multiple of `w^{-2} = 1/W_f^2`. The program checks the two elementary shapes,
`the_faa_di_bruno_chain_term_has_no_negative_d_power` (`G d / w^3 <= (G/c)/w^2`) and
`the_faa_di_bruno_square_term_has_no_negative_d_power` (`(G d)^2/w^4 <= (G/c)^2/w^2`), and the general
exponent count `the_general_faa_di_bruno_term_has_no_negative_d_power` (`(2+m) - m = 2`). So

    ||1/W_f^2||_{C^8(j,z)} <= C / W_f^2,   ||d^k(1/W_f^2)|| <= C_k / W_f^2.                       (3.7)

**This is the resolution of the pivot.** No `(j,z)`-derivative costs a power of `d`: the `d` in a
derivative of `W_f` cancels against the `d` in `W_f >= c d`. Note 185 reaches the same conclusion ("every
derivative of `1/W_f` through order eight is `O(1/W_f)`"); its one-line product-rule reason is sound
once the structural fact (3.4) is in hand, because the identity `W_f (1/W_f) = 1` closes as soon as
**every** derivative of the frozen `W_f` is `O(d) = O(W_f)` (the `d` is absorbed by `W_f >= c d`), which
(3.4) supplies at every order from one computation of the derivatives of `e_f` (`e_f` is `d`-close to
`1` and `q_f` has bounded derivatives).

**(3d) The four correction factors.** With (3.5)–(3.7):

* `F1`: `q0 - q_f = O(p^4)` in `C^8` (RATES-FLOW) and `q_f >= 1/2`, so `X_1 = O(p^4)`.
* `F2`: `e0 - e_f = O(p^4 d)` (section 5) and `W_f >= c d`, so `X_2 = (e0-e_f) cos psi/W_f = O(p^4)` —
  and, by (3.5), `d^k_{(j,z)} X_2 = O(p^4)`, no `1/d`.
* `F3`: `= (1 + p^4 W0^2 k)^{-2}` (N185-4), a function of `W0` and `k` alone with no division by `W`,
  so `X_3 = O(p^4)` and its derivatives are `O(p^4)` (program
  `the_energy_root_form_has_no_W_in_its_denominator`).
* `F4`: `= 1 + p^4 G` (RATES-FLOW), `X_4 = O(p^4)`.

`C^8` is an algebra and `(1+X)^{-1}` is a Neumann series, so `F1F2F3F4 = 1 + eps_T` with
`||eps_T||_{C^8(j,z)} <= C p^4`, no power of `d` (program `the_four_relative_corrections_are_below_p4`
checks the product of two bounds).

**(3e) The rate correction.** The turns–time relation is `p^3 omega = p^3 T/(2 pi I^3) + A` with
`A = O(p^6)` in `C^8` absolute (ETA_SMOOTH). Since `d^k(A)/A` is `O(1)` and the main term is
`2 pi Omega~ >= c d^{-3/2}`, `A/main = O(p^6 d^{3/2}) <= O(p^4)`. So the turns inherit T0 (program
`the_rate_correction_is_below_p4_relative_to_the_twist`).

## 4. The eccentric-anomaly route, and its prefactor

On the (osculating) outer ellipse, with `G = 1 - e^2`, the standard Kepler relations (read as
standard, section "Sources"; the scalar consequences are checked):

    dt/dE = a^{3/2}(1 - e cos E)/sqrt(K),   1 + e cos psi = (1-e^2)/(1 - e cos E).

With the outer Kepler ratios `a K G = H^2`, `q0 = p^2 H^2/K`, and `G = 2 q0 D_B/(rho K)`, one gets
`p^2 a = q0/G = rho K/(2 D_B)`. Hence the **unperturbed** density is

    p^3 dt/dE = (p^2 a)^{3/2}(1 - e cos E)/sqrt(K) = K(rho/(2 D_B))^{3/2}(1 - e cos E)
              = Omega_0(D_B)(1 - e cos E).                                                       (4.1)

**(4a) No pole in the unperturbed density.** Since `0 <= e < 1` and `-1 <= cos E <= 1`, the `E`-factor
obeys `1 - e <= 1 - e cos E <= 1 + e`, i.e. it lies between `1 - e >= 0` and `1 + e < 2` — in the
**numerator** (program `the_e_density_numerator_has_no_denominator`). There is no `1/W`, no
`1/(1 - e cos E)`: the `1/W^2` pole of the `psi`-density is carried entirely by the exact
`(1-e^2)^{-3/2}` inside `K(rho/(2 D_B))^{3/2}`, the **main term**. So the unperturbed pole is a
parametrisation artefact of the `psi`-clock. The scalar identity
`(rho K/(2 D_B))^{3/2}/sqrt(K) = K(rho/(2 D_B))^{3/2}` is `the_e_density_prefactor_is_Omega_zero_of_D_B`.

**(4b) What this does and does not settle.** (4.1) is the two-body density. The perturbed orbit adds
corrections — the `F1..F4` of section 3 — so whether the *perturbed* density is regular in `E` is the
same question as (3d), now settled by the structural fact (3a) rather than read. The eccentric-anomaly
route therefore **confirms** the pole is not physical and gives a second organisation of the density;
the perturbed regularity is section 3's, not independent of it. The sibling leaf
[h4-k3-twist-eccentric-anomaly-integrand](h4-k3-twist-eccentric-anomaly-integrand.md) section 8 states
this obstruction; its pointwise `Q = O(p^4/d)` for the `E`-density *ratio* does not survive the
circuit mean, which is the `O(p^4)` of section 5.

**(4c) The strategy's stated prefactor is refuted.** The brief for strategy S3 states that the only
degenerate factor is `(1-e^2)^{1/2} ~ d^{1/2}`, a *positive* power of `d`. That is **false**:
the exact density prefactor is `K(rho/(2 D_B))^{3/2} ~ d^{-3/2}`, a *negative* power of `d`, and
`(1-e^2)^{1/2}` is the numerator of the true-anomaly Jacobian `dpsi/dE = sqrt(1-e^2)/(1-e cos E)`,
not the density. **Consequence for the parents:** the re-basing below uses only (4.1) and the centred
factorization of section 3, which do not contain the refuted form; the refutation bites the statement
of S3, not any conclusion here. The `d^{-3/2}` in the prefactor is the `d^{-3/2}` of T4/T3.

## 5. The centred `C^8` bound by the four factors

Constants are free of `p` and `d`.

**(5a) The exact factorization.** With `F` omitted, `t` (hence `D`) is exactly constant (CS2-exact),
and the outer clock is exact: `dtime/dchi = q0^{3/2}/(sqrt(K) p^3 W^2)`. Writing `dchi/dpsi = 1 + p^4 G`
(RATES-FLOW), and substituting `q0 -> q_f`, `W -> W_f`, the integrand is (3.1). This is exact algebra:
`(W_f/W0)^2 (W0/W)^2 = (W_f/W)^2`, so the reference `W_f^{-2}` and the clock's `W^{-2}` cancel.

**(5b) The four factors are `1 + O(p^4)` in `C^8`.** This is (3d), with the derivative statement now
proved: `||X_i||_{C^8(j,z)} <= C p^4`, no power of `d`. The `d`-cancellations are: `F2`'s
`e0 - e_f = O(p^4 d)` against `W_f >= c d` (section 5c), and the section-3 structural fact for the
derivatives.

**(5c) `e0 - e_f = O(p^4 d)`.** `e0^2 - e_f^2 = 2(q_f - q0) D/(rho K)`, `q_f - q0 = O(p^4)` in `C^8`,
`D = O(d)`; dividing by `e0 + e_f >= 1` gives `e0 - e_f = O(p^4 d)` (program
`the_frozen_eccentricity_shift_is_order_p4_d`). Then `X_2 = (e0 - e_f) cos psi/W_f` with `W_f >= c d`
is `O(p^4)` — the `d` cancels (program
`the_eccentricity_shift_over_the_frozen_denominator_is_relative_p4`).

**(5d) The exact mean.** The frozen mean of `1/W_f^2` is `mean(1/W_f^2) = (1-e_f^2)^{-3/2} =: S`
(h63 section 2, hand; note 185 section 4), and `(q_f^{3/2}/sqrt(K)) 2 pi S = 2 pi Omega~(t)` exactly.
Split `p^3 T = (q_f^{3/2}/sqrt K)[M + E_bulk + E_end]`, `M = 2 pi S`. The bulk is
`||E_bulk||_8 <= C p^4 S` (by (3.7) and `X_i = O(p^4)`) and the endpoint `||E_end||_8 <= C p^4`
(program `the_endpoint_interval_carries_no_one_over_d`). So `R = (E_bulk + E_end)/(2 pi S)` has
`||R||_8 <= C p^4` with **no power of `d`**: this is (T0). The constant is free of `d` because `d`
enters only through `j = t/d`, `W_f >= c d`, and `D = O(d)`, all used in relative form.

## 6. h41 (B) in the centred chart

The physical argument of [h41-section-chart-uniform](h41-section-chart-uniform.md) section 3 (force
bounds, the `O(p^3)` frame rate, the arc drift, transversality) is used unchanged; only the
bound-orbit step is re-done on the centred `t`, because its `t_B` form `2 C_B p^4 <= d` is vacuous
below `d ~ p^4`. From `-rho B = p^2 D + U + F` exactly:

1. With `F` omitted, `dI/dt = -dU/dlambda = 0`, so `t` and `D` are exactly constant (CS2-exact), and
   `D >= d/2` on the arc, with no drift term.
2. `|U| <= C_U/R^3` (U-A); `B >= -K/R` (B-kepler), so `-B <= K/R`.
3. Put `x = 1/R`. Then exactly `rho K x + C_U x^3 >= p^2 D`.
4. With `x = y x_*`, `x_* = p^2 D/(2 rho K)`: `y/2 + k y^3 >= 1`, `k = C_U(p^2 D)^2/(8(rho K)^3)`.
   If `k <= 1/2` then `y >= 1`, hence `R <= 2 rho K/(p^2 D) <= 4 rho K/(p^2 d)`
   (program `the_bound_orbit_scaling_forces_y_at_least_one`,
   `the_centred_radius_bound_is_four_rho_k_over_p2d`).
5. `k <= 1/2` reads `C_U p^4 D^2 <= 4(rho K)^3`. With `D <= 7` on the band, `49 C_U p^4 <= 4(rho K)^3`
   suffices: **a condition on `p` alone** (program `the_condition_on_k_is_free_of_d_on_the_band`).
6. Restoring `F`: `F` moves `t` by `<= G = C p^{-5} exp(-b0/p^3)` per circuit (F-drift), `<= d/2` for
   `d >= exp(-a/p^3)`, `a < b0`, small `p` (program `the_centred_drift_is_below_half_d`); and the
   `F`-term in step 2 is `O(exp(-b0/p^3) p^{-6}/R^3)`, which joins `C_U`. No power of `d`.

The rest of (B) (inner drifts `O(p^3)`, transverse return, chi-window) is mass-only in h41 section 3
and takes the same form in the changed coordinates (`H41-rest`, read). So **h41 (B) holds with
`p0 = c_B min(1, (4(rho K)^3/(49 C_U))^{1/4})`, no `d`-floor.**

## 7. Centred REM_C8

By (5d)/T0, `p^3 T = 2 pi Omega~(t)(1 + R)`, `||R||_{C^8(j,z)} <= C p^4`, `C` free of `d`. With
`Omega~ = K(rho/(2D))^{3/2}`, one `t`-derivative is `d^{-1}` times a `j`-derivative, `R^{(k)}_t =
O(p^4 d^{-k})`, and `Omega~^{(i)}_t = O(d^{-3/2-i})`. Every Leibniz term of `Rem = 2 pi Omega~ R` at
`t`-order `k` is `O(d^{-3/2-i}) O(p^4 d^{-(k-i)}) = O(p^4 d^{-3/2-k})`, independently of `i`. At
`k = 8`, `||Rem||_{C^8(t)} <= C p^4 d^{-19/2}`, i.e. `a_R = 4`, `B_R = 19/2` (program
`the_c8_t_derivative_loses_one_d_per_derivative`). `B_R` is crude: it is the chain rule `t = d j`,
not a pole. This holds for every `0 < d <= d0`, which is what (C) of the contract uses on H6.

## 8. Centred TWIST-ERR, the `p^2 d`, and SHARP-P4

**(8a) The two exact scalars.** `Omega~(t) = d_T(t) Omega_0(t)` with `d_T = (t/D)^{3/2}`, and
`P(D(t)) = c(t) Omega_0(t)` with `c = I^{-3} d_T`. Both are exact. By direct algebra
`c = I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2}`, and `d_T(0) = I_inf^{9/2}`, so

    c - 1 = O(p^2(d + eta)),   d_T - 1 = O(p^2(d + eta)),   (d/dt) log c = (d/dt) log d_T = O(p^2).  (8.1)

(program `the_centred_twist_scalar_is_exact`, `the_return_time_scalar_sees_the_energy_offset`.) The
`eta` part is the **constant** `I_inf^{3/2} - 1` (turns) or `I_inf^{9/2} - 1` (return time),
`O(eta p^2)`; being a constant multiple of `Omega_0`, it survives the first `t`-derivative through the
product rule (program `the_constant_eta_offset_survives_the_derivative`).

**(8b) The value and derivative bounds.** `p^3 T - 2 pi Omega_0(t) = 2 pi Omega_0(t)[(d_T-1)(1+R) +
R]`, so with `|d_T-1| = O(p^2(d+eta))` and `|R| = O(p^4)`,

    |p^3 T - 2 pi Omega_0(t)| <= C(p^4 + p^2(d + eta)) Omega_0(t),                                 (8.2)

and the first `t`-derivative obeys the same with `Omega_0'` in place of `Omega_0` (the leading
`|Omega_0'| |d_T-1|` term carries the `p^2(d+eta)`; the `Omega_0 |d_T'|` term is `O(p^2) Omega_0 = O(p^2 d) Omega_0'` on the band; and
`Omega_0/d <= 4 |Omega_0'|` on the band, so the `1/d` implicit in `Omega_0'` is harmless). In
`j`-units the relative error's first derivative is `O(p^4 + p^2 d)` with no `eta`: the `p^2 d` is
`d (d/dt)(d_T-1) = O(p^2 d)`, the `j`-derivative of the exact prefactor. Since `p, d <= 1` and `eta`
is fixed, `p^2(d+eta) <= p` for small `p` (program
`the_derived_centred_error_implies_the_parent_twist_err`), so (8.2) implies the parent form `C(p + p^4)`.

**(8c) Sharpness: the constant offset cancels the value and its derivative; `SHARP-P4`.** Work with
the return-time scalar `d_T = I^3 c`, `d_T(t) = I_inf^{9/2} g(u)`, `u = p^2 t/(2 I_inf)`,
`g(u) = (1+2u)^3 (1+u)^{-3/2}`. Then `g(0) = 1` and, on `u >= 0`,

    g'(u) = (1+2u)^2 (9/2 + 3u) / (1+u)^{5/2} >= 9/2,

a ratio of positive terms; integrating gives `g(u) - 1 >= (9/2) u` (hand). Write `delta = E + 1/2`,
`delta_0 = delta/p^2` (`|delta_0| <= eta`), `I_inf = 1 + delta + O(delta^2)`. The **value** error is
`p^3 T - 2 pi Omega_0(t) = 2 pi Omega_0(t) Phi`, `Phi = (d_T - 1)(1+R) + R`, and

    d_T - 1 = phi_c + I_inf^{9/2}(g(u) - 1),   phi_c := I_inf^{9/2} - 1 = (9/2) delta_0 p^2 + O(p^4).  (8.3a)

**The leading model.** `I_inf = 1 + O(p^2)`, `u = (p^2 t/2)(1 + O(p^2))`, `g(u) - 1 = (9/4) p^2 t + O(p^4)`, so at `R = 0`

    d_T - 1 = p^2[(9/2) delta_0 + (9/4) t] + O(p^4),   Phi = d_T - 1 + O(p^4).                     (8.3b)

**Value (floor at `C eta`).** Since `Omega_0 = c0 t^{-3/2}`,

    V := p^3 T - 2 pi Omega_0 = 2 pi Omega_0 Phi,
    V/(2 pi c0) = p^2 (9/4) t^{-3/2}(t + 2 delta_0) + O(p^4 t^{-3/2}).                             (8.4a)

The bracket `t + 2 delta_0` vanishes at `t_c = -2 delta_0`, a **constant** `= O(eta)` in `t` (positive
only when `delta_0 < 0`); at `delta_0 = -eta`, `t_c ~ 2 eta` (`d ~ eta/3`), where `|V| ~ O(p^4)`, below
`(c_*/2) p^2 d Omega_0`, so the value lower bound fails on `d >= c_1 p^2` (program `the_constant_energy_offset_cancels_the_growth`).
If `d >= C_eta := 64 eta` then `t >= d >= C_eta` and `t + 2 delta_0 >= t - 2 eta >= t(1 - 2/64)`, so

    |V| >= (c_*/2) p^2 d · Omega_0(t)   for `d >= C_eta`,   c_* := (3/8) I_inf^{1/2},               (8.4b)

checked as `the_centred_value_sharpness_on_the_high_band`. The float check at `p = 0.01`,
`delta_0 = -1`, `d = 1/3` (evidence, not proof) gives `V ~ O(p^4)`.

**Derivative.** The scalar `d_T - 1` alone has the clean eta-free derivative

    d/dt (d_T - 1) = (p^2/2) I_inf^{7/2} g'(u) >= (9/4) I_inf^{7/2} p^2 > 0,                       (8.5a)

but the **value** derivative is `V' = 2 pi (Omega_0' Phi + Omega_0 Phi')`, and the `Omega_0'` term is the same order. From (8.4a),

    V'/(2 pi Omega_0) = -(9/8) I_inf^{7/2} p^2 - (27/4) delta_0 p^2/t + O(p^4).                     (8.5b)

This is **negative** at leading order and **vanishes at `t = -6 delta_0`**, on the band when
`delta_0 < 0` (e.g. `d = -delta_0`, `t = 6d`); at `delta_0 = -eta` this is `t ~ 6 eta`. So the
derivative lower bound `|V'| >= c p^2 Omega_0` also fails for every `d`: the constant offset is not
killed by `d/dt`, because it multiplies the `t`-dependent `Omega_0` (program
`the_constant_eta_offset_survives_the_derivative`, `the_constant_energy_offset_also_cancels_the_value_derivative`).
On the floor `d >= C_eta` (`C > 6`, so `t >= d >= C eta` and `t/2 > 3|delta_0|`) the bracket
`-(9/8) - (27/4) delta_0/t` has modulus `>= (9/8) - (27/4)/C > 0`, so

    |V'| >= c p^2 Omega_0(t)   for `d >= C_eta`.                                                   (8.5c)

**`SHARP-P4`.** The circuit mean of `eps_T = F1F2F3F4 - 1` is `O(p^4)` (section 3), but its leading
`p^4` coefficient is a definite integral of the explicit slow-flow coefficients (RATES-FLOW, U-A); **no
leaf computes it**, and it does not follow from the size bounds. So the `p^4` lower bound against the
exact prefactor `Omega~` is the named obstruction **`SHARP-P4`**. Every parent needs the `O(p^4)`
**upper** bound, which is (T0); none needs a lower bound, and none needs the `p^2 d` sharpness.
`SHARP-P4` and the value-floor correction are recorded, not used by a parent.

**What this pass corrects.** The second attempt's value lower bound dropped `phi_c` (its excess
identity holds only at `I_inf = 1`); the third attempt's derivative bound kept `phi_c` but treated
`d/dt` as killing it, dropping the `Omega_0' phi_c` term. Both are corrected. Neither weakens a parent
bound: the parents use (T0) and (T4), both upper bounds.

**(8d) Ledger.** (i) is grade 0 by section 6 (p-only). (ii-b): `|Rem'| <= C_R p^4 Q <= m_d/4` once
`C_R p^4 <= 3/2848`, p-only (program `the_two_centred_smallness_conditions_are_free_of_d`). The
ledger's shown answer `p0(d) = c d^{1/4}` is the `t_B` answer; the centred answer is
`max(0, e_kappa, e_cmp, b_fix/(N - a_fix))`.

## 9. H64 width

h64 uses the centred `j`, so the `d <= p^4` branch is the `t_B` branch and is not taken. The F-error
and the per-circuit drift need note 185's `a(B + J + 10) < b0`; the twist scale `p^{-3} d^{-3/2}`
needs `a(B - 3/2) < b0`. With `J >= 0` and `a > 0`, `a(B + J + 10) - a(B - 3/2) = a(J + 23/2) > 0`
(program `a_times_b_minus_three_halves_is_implied_by_note185s_condition`), so note 185's condition implies
the twist-scale one, which therefore adds no requirement of its own (recorded only to state the twist scale's own need).

## 10. The obstruction, `U-A`, and its decomposition

The one irreducible input is note 52's averaging. It splits cleanly:

* **`U-A-SIZE` (reduced).** `|U| <= C_U/R^3 = C_U p^6 xi^3` (since `xi = 1/(p^2 R)`) with `C_U` free
  of `p, d`. This follows from the quadrupole *ratio* bound (the psi-expansion, the chart-split leaf's
  H-LEG): `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]` with `alpha+beta = 1`; monopole and
  dipole cancel, each `|Y + s q| >= R(1 - O(p^2))`, so `|<Psi>| <= M/R^3`. Adding the remainder gives
  `|U| <= (M+M')/R^3 = C_U/R^3` (program `the_quadrupole_size_bound_is_a_ratio_bound`,
  `the_u_a_size_bound_follows_from_the_ratio_bound`). Only the expansion coefficients are not
  rederived here.
* **`U-A` (irreducible).** `U = -<Psi> + O(p^12 xi^3)`: the non-averaged part of the potential, after
  the single halving of note 185 section 2, is `O(p^12 xi^3)`, with `C^8` control after extracting
  `xi^3` (note 185 (1); note 52 sections 3, 4). No leaf rederives the halving estimate.

> **Obstruction.** The centred `O(p^4)`, the pole resolution (section 3), and every re-based parent
> statement hold **iff** `U-A` holds: `U = -<Psi> + O(p^12 xi^3)` with `|U| <= C_U p^6 xi^3 = C_U/R^3`,
> `C_U` free of `p, d`, smooth after extracting `xi^3` (note 185 (1); note 52 sections 1, 3, 4). If
> `U-A` fails, every H63 leaf fails with it. Section 3 uses `U-A` only through the reads that give the
> correction factors' sizes and the slow rows; if note 52's averaging were wrong, the pole resolution
> would rest on that error, not on a new one.

## 11. The parent inserts not applied (`PARENT-WRITE`)

This leaf owns only its own two files and may not edit round-1/2/3 leaves. The exact text owed:

* **P1 -- h41-section-chart-uniform, section 3.** Replace `p0 = c_B min(1, d^(1/4))` and
  `2 C_B p^4 <= d` by: use the centred `t`; `-rho B = p^2 D + U + F`; `D >= d/2` constant with `F`
  omitted; `|U| <= C_U/R^3`, `-B <= K/R` give `R <= 4 rho K/(p^2 d)` once `49 C_U p^4 <= 4(rho K)^3`
  (p-only); `F` moves `t` by `<= d/2` for `d >= exp(-a/p^3)`, `a < b0`. Hence
  `p0 = c_B min(1, (4(rho K)^3/(49 C_U))^{1/4})`.
* **P2 -- r2-g2-corrected-interface-contract, C0 and REM_C8.** After `(C0)` add: this is the `t_B`
  chart and needs `4 C_B p^4 <= d`; in the centred chart `||Rem||_{C^8(t)} <= C p^4 d^{-19/2}`
  (`a_R = 4`, `B_R = 19/2`), for every `0 < d <= d0`, and by section 2 it is the same `R`.
* **P3 -- r2-g2-p0-ledger-h41-h43, entries (i), (ii-b), TWIST-ERR.** Give (i) and (ii-b) two grades:
  "`1/4` in `t_B`; 0 in the centred chart"; replace TWIST-ERR by "centred: `C(p^4 + p^2(d + eta))` in
  value and first `t`-derivative, hence `C(p + p^4)`; `t_B`: `C(p + p^4/d)` for `d >= 4 C_B p^4`".
  Mark `p0(d) = c d^{1/4}` the `t_B` answer.
* **P4 -- r2-g6c-h64-width-exponent-choice, sections 6 and 7 item 1.** Replace "I do not settle I2":
  I2 is the centred `O(p^4)` (given N185-3, N185-4); `O(p^4/d)` is the `t_B` reading; h64 uses the
  centred `j`, so the `d <= p^4` branch is not taken; the width exponent needs `a(B - 3/2) < b0`,
  which note 185's `a(B + J + 10) < b0` implies for `J >= 0`.
* **P5 -- note 185, section 4, sharpness of (5).** The parent form of (5) is an upper bound; its
  sharpness at order `p^4` is `SHARP-P4`, not shown (section 8c). Record, do not use.

## 12. Audit, sorries, joins, checks

**Every `d`-dependent derivative.** One `d^{-1}` per `t`-derivative (`t = d j`), counted in
`B_R = 19/2`, not a pole. The prefactor `Omega~ = d^{-3/2}` times a function of `j` gives the `3/2`.
**No negative power of `xi`**: sections 3 (perturbed, the four `F_i`, with the derivative statement
now proved via Lemmas N1–N3) and 4 (unperturbed, exact). `p^2(d + eta)` appears only through the exact
scalars `c(t)`, `d_T(t)` of (8.1). `p^4/d` appears only in the `t_B` benchmark (section 2). Both
sections (`theta = 0`, `theta = pi`): `x^2 = 1`, `3x^2 - 1 = 2`. Signs: `U = -<Psi> > 0`, so
`D_B > D`, the physical benchmark sees the smaller twist, and the true twist exceeds `Omega_0(D_B)` by
`(1+x)^{3/2}`.

**Named sorries (`--sorries` lists these).** `U-A`, `U-A-SIZE`, `RATES-FLOW`, `CS2-exact`,
`B-kepler`, `F-drift`, `H41-rest`, `N185-4-ROOT`, `CHART`, `G6`, `SHARP-P4`, `PARENT-WRITE`,
`SECOND-READ`. The first ten are reads of note 185, note 52 and h62/h22; `SHARP-P4` is the unproved
`p^4` lower bound against the exact prefactor (8c); `PARENT-WRITE` and `SECOND-READ` are bookkeeping.
**The pole (the pivot) is no longer a sorry:** section 3 proves it from the reads.

**Joins that no program checks.** The hand proofs of sections 2 to 10; the reads above; the standard
Kepler relations and the textbook facts (smooth dependence and Gronwall, the implicit function
theorem, Faa di Bruno, `||fg||_{C^8} <= 2^8 ||f|| ||g||`). No paper is used; no float run is made.

**Checks run.**

```
uv run totum three_bodies/leaves/h4-k3-twist-parent-rebasing.totum.py
uv run totum --sorries three_bodies/leaves/h4-k3-twist-parent-rebasing.totum.py
uv run ruff check three_bodies/leaves/h4-k3-twist-parent-rebasing.totum.py
uv run ruff format --check three_bodies/leaves/h4-k3-twist-parent-rebasing.totum.py
```

The first prints `not finished (46 theorems; resting 12 on sorry, 32 on assumptions)`; no theorem
fails. The second lists exactly the thirteen named sorries above (two share one theorem). `ruff`
prints `All checks passed!` and the file is already formatted. The full-repo ruff, pytest and
`--sorries` on `general_theorem.totum.py` were not run (they belong to the final judge). Only the two
files of this leaf were written. Section 8c was corrected over two passes: the value sharpness was
repaired in the third pass (value floor) and the value-**derivative** sharpness in this repair pass
(the offset survives `d/dt`), adding `the_constant_energy_offset_also_cancels_the_value_derivative`.
