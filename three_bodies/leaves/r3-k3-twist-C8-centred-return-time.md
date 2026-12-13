# r3-k3-twist-C8-centred-return-time: the C^8 return time in the centred chart

Lemma `r3-k3-twist-C8-centred-return-time` (serves k3-twist, kind reduction). Second attempt.
Checks: [r3-k3-twist-C8-centred-return-time.chem.py](r3-k3-twist-C8-centred-return-time.chem.py).

**Status: reduced (sharper than the first attempt).** The statement as written is **wrong in one factor**:
`K/I^3` belongs to the turns `omega`, not to the time `T` (section 1). With that corrected, the C^8 claim
follows from three **pointwise** facts about the slow vector field (SLOW, N185_4, ETA_SMOOTH), all read
from note 185 sections 3 and 4, and the exponential claim is note 185 (6) (G6, quoted). The first
attempt rested on I1, I2 (of h63) and TOM_C8, which are statements about **integrated** quantities with
eight derivatives uniformly through `W ~ d`. This attempt proves those three from the pointwise facts:

* **New idea.** Integrate the **time**, not the turns. The time integrand in `psi` is
  `q0^(3/2)/(sqrt(K) p^3 W^2) * dchi/dpsi`, where the `1/W^2` is **exact** (the outer clock). Every other
  factor is a ratio `1 + O(p^4)` with no pole at `W = 0`. So the "pole of order 1/W" that h63 section 5
  feared cannot occur in `T`.
* **TOM_C8 is shown** (given ETA_SMOOTH): the rate correction times the time integrand is `p^6 W` times a
  smooth factor, a positive power of `W`. So `p^3 (omega - T/(2 pi I^3))` is `O(p^6)` in C^8, absolutely.
* **I1, I2 of h63 are shown** from SLOW, N185_4, ETA_SMOOTH. So Claim A of h63 follows as well.

Chemlean: 20 theorems, 4 on `sorry` (SLOW, N185_4, ETA_SMOOTH, G6), 8 on stated hypotheses. Nothing is
proved outright, because the four sorries remain.

## Joins made by reading, and sources

No program checks these joins.

* **Note 185 sections 2 to 4, equations (1) to (6): read.** Used for SLOW, N185_4, ETA_SMOOTH (sorries)
  and G6 (sorry, quoted: I did not redo its Gronwall induction).
* **r2-g6c-h63-long-period-twist: read.** I use its steps 3a to 3c as proved there by hand
  (`W_f >= c d`; positive-order derivatives of `e_f` are `O(d)`; derivatives of `1/W_f`, `1/W_f^2` are
  `O(1/W_f)`, `O(1/W_f^2)`) and its Kepler mean `mean(1/W^2) = (1-e^2)^(-3/2)` (hand-derived and
  chem-checked there). Its inputs I1, I2 are **not** used: they are derived here.
* **r2-g2-corrected-interface-contract sections 0 to 3 and 7: read.** For `(C0)`, `Omega_0`, REM_C8, the J6 line.
* **r3-k3-twist-chart-split, r3-k3-twist-frame-term: read (first 60 lines).** For the two charts and the
  frame rate `|Omega| <= C p^3`, `O(p^4)` for `c = O(p)`.
* **First attempt of this leaf (same file names, previous commit): read.** Sections 2, 5 are kept.
* **Textbook, not looked up:** smooth dependence of ODE solutions on data and initial time, with
  Gronwall bounds on the variational equations; the implicit function theorem; Leibniz and Faa di Bruno;
  `||fg||_{C^8} <= 2^8 ||f|| ||g||`.
* **No paper is used. No float run is made.**

Joins that no program checks:

* **EXACT_CHI.** `dchi/dtime = sqrt(K q0) p^3 xi^2`, `xi = W/q0` (note 185 section 3, "Reconstruct").
  This is `H/R^2` with `H = sqrt(K q0)/p`, `1/R = p^2 xi`: the definition of the outer clock `chi`, so exact.
* **CANON.** `(lambda, I)` canonical; with `F` omitted `H0 = -1/(2I^2) + rho B + U` has no `lambda` (note 185 (1)).
* **ALIGN.** Near the alignments the section `theta = theta_s` (0 or `pi`) sits near periapsis:
  `|psi_0| <= pi/3` at the start (note 185 section 3, "so the section is near periapsis in both cases").
* **The hand proofs of sections 2 to 5.** The program checks their scalar algebra only.

## 0. Notation

Setting of note 185 section 4: `F` omitted unless said, `0 < p < p0`, `|E + 1/2| <= eta p^2`, band
`d <= t <= 6d`, `0 < d <= d0`, `j = t/d in [1,6]`, `eps = p d`. `I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`,
`D(t) = t (I + I_inf)/(2 I^2 I_inf^2) = d j g(j)`. `psi = theta - phi` (true anomaly), `W = 1 + e cos psi`,
`q0 = p^2 H^2/K`, `q_f = q0` at the section, `e_f = sqrt(1 - 2 q_f D/(rho K))`, `W_f = 1 + e_f cos psi`,
`e0 = sqrt(1 - 2 q0 D/(rho K))` with the current `q0`, `W0 = 1 + e0 cos psi`. `y` is the slow state
(the slow variables `z` of note 184, `q0`, `phi`, the outer elements); `lambda`, `I` are not in `y`.
`omega` = turns of `lambda` in one circuit, `T` = physical time of the circuit. `||.||_8` is the C^8 norm in `(j,z)`.

## 1. The statement, and what is wrong with it

As given: `p^3 T = 2 pi (K/I^3)(rho/(2D))^(3/2)(1 + R)`, `||R||_8 <= C p^4`, and the exact return map
differs from the normal-form map in `C^8(lambda,j,z)` by `C eps^(-B) exp(-b0/p^3)`.

* **C1 (wrong factor, shown).** `T = 2 pi I^3 omega` up to the rate correction, so the `I^3` cancels
  (`the_inner_action_cube_cancels_...`). Section 3 below gets `p^3 T = 2 pi K (rho/(2D))^(3/2)(1+R)`
  directly, with no `I` and no `q` (`the_period_main_term_has_no_q_and_no_action`). This is the contract's
  `2 pi Omega_0`, the outer Kepler period. Read literally, the task's formula is **false** for `T`: the
  ratio is `I^3 > 1 + 3 p^2 t` when `E = -1/2` (`the_literal_prefactor_...`), not `1 + O(p^4)` once
  `t > C p^2`. With `K/I^3` the formula is right for `omega` (Claim A of h63, section 4 here).
* **C2 (the "normal-form map").** Note 185 (6) compares the circuit map with `F` against the map with
  `F` omitted, `P0`. It says nothing about the contract's truncated normal form (S4a, NF_slow, NF_freq,
  error `d^(-B_N) p^N`). I read "normal-form map" as `P0`.

**Corrected statement (CS).** In the setting of section 0, with constants free of `p` and `d`:

* **(CS1)** `p^3 T = 2 pi K (rho/(2 D(t)))^(3/2) (1 + R)`, `||R||_8 <= C p^4`.
* **(CS1')** `p^3 omega = (K/I^3)(rho/(2 D(t)))^(3/2) (1 + r)`, `||r||_8 <= C p^4` (h63 Claim A).
* **(CS2)** `P0(lambda, j, z) = (lambda + omega(j,z), j, z + zeta(j,z))` exactly.
* **(CS3)** With `F` restored the circuit map differs from `P0` in `C^8(lambda,j,z)` by `C eps^(-B) exp(-b0/p^3)`.

(CS1) holds for every `d in (0, d0]`. Only (CS3) needs `d >= exp(-a/p^3)` to be small (section 5).

## 2. (CS2): t is exactly conserved when F is omitted (kept from the first attempt)

By CANON, `dI/dtime = -dH0/dlambda = 0`, so `I` and `t` are exactly constant, and `j' = j`. No other
equation contains `lambda`, the section `theta = theta_s` does not mention it, and `dlambda/dtime =
dH0/dI` is a function of the other variables. So the return map is the skew product (CS2). Hence `T`
and `omega` are functions of the start point `(j, z)` alone, and the twist of `P0` is `d omega/dj`
with no drift of `j` inside the circuit. Note 185 section 3 ("a circuit changes t by
`O(p^-5 exp(-b0/p^3))` from the sole term F") agrees.

## 3. (CS1) from three pointwise facts

### 3.1 The three facts (named sorries)

* **SLOW.** Use `psi` as clock (it is monotone, see below). With `F` omitted, `dy/dpsi = G(psi, t, y)`,
  where `G` has C^9 norm bounded uniformly in `p`, and in `t in [0, 6 d0]` **including** `W -> 0`. The
  `q0` and `phi` components of `G`, and `dpsi/dchi - 1`, are `p^4` times functions with bounded C^9
  norm. The section data `y(psi_0)` are C^9 in `(t, z)` with bounded norm. Read from note 185 section 3:
  "Division by the chi rate thus leaves a factor xi in every perturbation", "dH/dchi = O(p^3)" (so
  `dq0/dchi = O(p^4)`), "the frame and the inertial apsides move by O(p^4) per unit chi" for `c = O(p)`,
  "the same estimates hold with bounded derivatives in t and z".
* **N185_4.** `W = W0 (1 + p^4 W0^2 k(psi, t, y))`, `k` with bounded C^9 norm (note 185 (4), second line).
* **ETA_SMOOTH.** The longitude rate in turns is `1/(2 pi I^3) + p^6 xi^3 h(psi, t, y)`, `h` C^9-bounded
  (note 185 section 4: "1/(2 pi I^3) + O(p^6 xi^3)", with the section 2 rule that every bound is a smooth
  factor after extracting `xi^3`). Used only for (CS1'), not for (CS1).

Each is a statement about the vector field at a point, not about a flow or an integral. That is why
they are strictly smaller than I1, I2, TOM_C8 of the first attempt.

### 3.2 Derivatives at fixed psi

Let `y(psi; j, z)` be the solution from the section. By SLOW and the textbook smooth-dependence
theorem (variational equations plus Gronwall over a `psi`-interval of length at most `2 pi + 2`), every
`(t,z)`-derivative of `y` at fixed `psi` through order 8 is bounded uniformly in `p`, `d`. The start
`psi_0 = theta_s - phi_0(z)` depends on `z`; the derivative of the solution in its initial time is
`-(D_y flow) G`, again bounded, since `G` has no pole. With `t = d j`, each `j`-derivative is `d` times a
`t`-derivative, so `(j,z)`-derivatives are bounded too (`d <= 1`). Moreover
`q0(psi) - q_f = int p^4 G_q dpsi` and `phi(psi) - phi_0 = int p^4 G_phi dpsi` have `||.||_8 <= C p^4`.

### 3.3 The circuit in psi (I2 of h63, shown)

Since `theta = psi + phi` and `d phi/dpsi = p^4 G_phi`, `dtheta/dpsi = 1 + O(p^4) > 0`. The circuit ends
where `psi + phi(psi; j,z) = theta_s + 2 pi`. By the implicit function theorem, `psi_end(j,z)` exists and,
since `1/(1 + phi_psi) in (0, 2]` (`the_end_of_the_circuit_moves_...`), has bounded C^8 norm. Then
`delta := psi_end - psi_0 - 2 pi = -(phi(psi_end) - phi_0)`, so `||delta||_8 <= C p^4`. By ALIGN,
`|psi_0| <= pi/3`, and for small `p` also `|psi_end - 2 pi| <= pi/2`: at both ends `cos psi >= 0`, so
`W_f >= 1`. That is I2 of h63.

### 3.4 The time integrand (I1 for T, shown)

By EXACT_CHI, `dtime/dchi = q0^(3/2)/(sqrt(K) p^3 W^2)` exactly
(`the_time_per_unit_chi_is_...`). Hence

    p^3 dT/dpsi = q_f^(3/2)/(sqrt(K) W_f^2) * F1 F2 F3 F4,

    F1 = (q0/q_f)^(3/2),   F2 = (W_f/W0)^2,   F3 = (W0/W)^2,   F4 = dchi/dpsi.

Each `F_i = 1 + X_i` with `||X_i||_8 <= C p^4` at fixed `psi`, uniformly in `psi` on the circuit:

* **F1.** `q0/q_f = 1 + (q0 - q_f)/q_f`, `q_f >= 1/2` (`q0 = 1 + O(p^2)`), and 3.2.
* **F2.** `e0^2 - e_f^2 = 2 (q_f - q0) D/(rho K)`. By 3.2 and `D = d j g(j)` this has `||.||_8 <= C p^4 d`.
  Divide by `e0 + e_f` (at least 1, bounded derivatives) to get `e0 - e_f`. So
  `(W0 - W_f)/W_f = (e0 - e_f) cos psi / W_f`. By h63 step 3c (`d^k(1/W_f) = O(1/W_f)`), Leibniz, and
  `W_f >= c d` (h63 step 3a), `||(W0 - W_f)/W_f||_8 <= C p^4 d/(c d) = C' p^4`
  (`the_eccentricity_shift_over_the_frozen_denominator_is_relative_p4` is the order-0 case). **The `d`
  cancels**, which is the whole point. Then `F2 = (1 + X)^(-2)` with `||X||_8 <= C p^4`.
* **F3.** By N185_4, `F3 = (1 + p^4 W0^2 k)^(-2)`. `W0` has bounded C^8 norm (`e0` does). No division by `W`.
* **F4.** `F4 = (1 + p^4 G_psi)^(-1)` by SLOW.

`C^8` is an algebra and `(1+X)^(-1)` is a Neumann series for small `||X||_8`, so
`F1 F2 F3 F4 = 1 + eps_T` with `||eps_T||_8 <= C p^4`. Also the `psi`-derivatives of `eps_T` (and mixed ones)
are `O(p^4)` where `W_f >= 1/2`, i.e. near both ends: every factor there is smooth in `psi` too.

This is I1 of h63 for the time instead of the turns, with no rate factor in it.

### 3.5 Integration (h63 steps 3d to 3f, applied to T)

Split `p^3 T = (q_f^(3/2)/sqrt K) [ M + E_bulk + E_end ]` with

    M      = int_{psi_0}^{psi_0 + 2 pi} dpsi / W_f^2 = 2 pi (1 - e_f^2)^(-3/2) =: 2 pi S,
    E_bulk = int_{psi_0}^{psi_0 + 2 pi} eps_T / W_f^2 dpsi,
    E_end  = int_{psi_0 + 2 pi}^{psi_end} (1 + eps_T) / W_f^2 dpsi.

* `M` does not depend on `psi_0` (periodic integrand). By h63 section 2 it is `2 pi S`.
* `E_bulk`: differentiate at fixed `psi`. Inside, Leibniz and step 3c give `|d^k(eps_T/W_f^2)| <= C p^4/W_f^2`,
  whose integral is at most `C p^4 2 pi S`. The endpoint terms sit where `W_f >= 1` and carry at least one
  factor of `eps_T` or its `psi`-derivatives, so they are `O(p^4)`. Total `||E_bulk||_8 <= C p^4 S` (`S >= 1`).
* `E_end`: an integral over an interval of length `delta` (`||delta||_8 <= C p^4`) of a function that is
  smooth, with bounded mixed derivatives, where `W_f >= 1`. So `||E_end||_8 <= C p^4`.

By `the_period_main_term_has_no_q_and_no_action`,
`(q_f^(3/2)/sqrt K) 2 pi S = 2 pi K (rho/(2D))^(3/2)` exactly. Put `R = (E_bulk + E_end)/(2 pi S)`.
`log S = -(3/2)(log q_f + log d + log j + log g(j)) + const`: `log d` is a constant, and the other
terms have bounded `(j,z)`-derivatives on `j in [1,6]` (`the_log_derivative_of_the_main_term_...`).
So `||1/S||_8 <= C/S` and `||R||_8 <= C p^4`. **This is (CS1), given SLOW and N185_4.** The constant is free
of `d` because `d` enters only through `j = t/d` and `W_f >= c d`, and both were used in relative form.

## 4. (CS1'): from time to turns (TOM_C8, shown)

By ETA_SMOOTH and 3.4,

    p^3 (d omega/dpsi - (1/(2 pi I^3)) dT/dpsi) = p^3 * p^6 xi^3 h * dT/dpsi
        = p^6 (W q0^(-3/2)/sqrt K) h F4,

a **positive** power of `W` (`the_rate_correction_has_no_pole_in_the_psi_integrand`). It is C^8-bounded at
fixed `psi` by 3.2, and so is its integral over the circuit, endpoints included. `I` is constant on the
circuit (section 2). Hence

    p^3 omega = p^3 T/(2 pi I^3) + A,    ||A||_8 <= C p^6.

The main term of `p^3 T/(2 pi I^3)` is `(K/I^3)(rho/(2D))^(3/2) >= c d^(-3/2)` with `||1/main||_8 <= C/main`
(`I^(-3)` has `j`-derivatives `O(p^2 d)`). So `A/main` is `O(p^6 d^(3/2)) <= O(p^4)` in C^8
(`the_turns_correction_is_below_p4_relative_to_the_period`), and `1 + r = (1 + R) + A/main`. **This is
(CS1'), h63 Claim A, now from SLOW, N185_4, ETA_SMOOTH.** The first attempt's worry (TOM_C8 needs
`O(p^6)` derivatives relative to `1/W^2`) goes away: the bound is absolute, not relative.

So the inputs of h63 change: I1 and I2 are corollaries here; I3 is only for Claim B, untouched.

## 5. (CS3): restoring F, and the width threshold

(CS3) is note 185 (6), quoted (G6). It compares two maps in the same coordinates, so the chart does
not matter for it. Its loss is `eps^(-B)`. With `d >= exp(-a/p^3)`:

* `eps^(-B) exp(-b0/p^3) <= p^(-B) exp(-(b0 - a B)/p^3)`, small iff `a B < b0`
  (`the_power_loss_in_the_width_is_absorbed_...`);
* against the twist scale `p^(-3) d^(-3/2)` the condition is `a (B - 3/2) < b0` (`the_twist_scale_...`).

Note 185 section 5 asks `a (B + J + 10) < b0`, which implies both. I do not choose `a`; that is h64.
So `P_exact = P0 + E`, `||E||_{C^8(lambda,j,z)} <= C eps^(-B) exp(-b0/p^3)`, with the `lambda`-increment of
`P0` given by (CS1').

## 6. What this gives to the contract, h43, h64

**REM_C8 (contract section 7, item 5), centred chart.** Put `Omega~(t) = K (rho/(2D(t)))^(3/2)` and
`Rem = p^3 T - 2 pi Omega~ = 2 pi Omega~ R`. One `t`-derivative is `d^-1` times a `j`-derivative, and
`Omega~ <= C d^(-3/2)`, so `||Rem||_{C^8(t)} <= C p^4 d^(-19/2)`: **REM_C8 with `a_R = 4`, `B_R = 19/2`**
(`eight_t_derivatives_...`), now conditional on SLOW and N185_4 only. `B_R` is crude; the contract asks
for some `B_R` and some `a_R > 0`. Replacing `Omega~` by `Omega_0(t) = K(rho/(2t))^(3/2)` multiplies by
`c(t) = I_inf^(3/2)(1 + p^2 t/(2 I_inf))^(-3/2)`: value `1 + O(p^2(d + eta))`, but its `j`-log-derivative
is at most `(3/4) p^2 d/I_inf`, with no `eta` (`the_log_derivative_of_the_prefactor_scalar_...`).

**h43 sign condition (J6).** `Q = K (rho/2)^(3/2) d^(-5/2)`. On the band, `|Omega~'| <= 2Q`, `Omega~ <= 2 Q d`.
If `|R|, |R_j| <= e4 = C_R p^4`, then `|Rem'| = |Omega~' R + Omega~ R_j/d| <= 4 Q e4`, and the shear is
`m_d = (3/2) Q 6^(-5/2) >= (3/2) Q/89` (`six_to_the_five_halves_...`). So `|Rem'| <= m_d/4` once
`C_R p^4 <= 3/2848`, **with no `d`** (`the_derivative_of_the_remainder_is_below_a_quarter_...`). In the
`t_B` chart the same needs `d >= C' p^4`. The `a'` and `b_t` terms of the full h43 line are not touched here.

**h64.** The twist error is `O(p^4)` with no `d` (CS1'), so the `d <= p^4` branch is not needed; the
width exponent must satisfy `a (B - 3/2) < b0` at least (section 5), and note 185's `a(B+J+10) < b0`.

**For the map's twist** (the invariant circle uses `omega`, not `T`): use (CS1'). The `T` form (CS1) is
what the contract's REM_C8 names. They differ by the `I^(-3)` factor and by `A = O(p^6)` (section 4).

## 7. What is left, as smaller statements

1. **SLOW** (sorry): the slow field in the `psi` clock is C^9-bounded through `W = 0` and `t = 0`, with the
   `q0`, `phi` and `dpsi/dchi - 1` parts of size `p^4` times C^9-bounded functions. Pointwise. Needs
   `c = O(p)` on the neighbourhood (the frame-term leaf's C-SMALL) for the `p^4` of the frame.
2. **N185_4** (sorry): `W = W0 (1 + p^4 W0^2 k)`, `k` C^9-bounded. Pointwise (the energy root near `e = 1`).
3. **ETA_SMOOTH** (sorry): rate correction `p^6 xi^3 h`, `h` C^9-bounded. Only for (CS1'). Pointwise.
4. **G6** (sorry, quoted): note 185 (6).
5. **Reading of "normal-form map"**: `P0`. If the contract's truncated form is meant, (CS3) is the wrong
   comparison and the right one is (D) of the contract (`d^(-B_N) p^N`).

Removed since the first attempt: I1, I2 (derived in 3.3, 3.4), TOM_C8 (derived in section 4).

Where this could still fail: if a correction in SLOW, N185_4 or ETA_SMOOTH carried a negative power of
`xi` (a pole at `W = 0`), sections 3.4 and 4 would lose a factor `1/d`. Note 185 section 3 states the
opposite ("a factor xi in every perturbation"). I did not rederive its bracket estimates.

## 8. What was checked

* By hand: sections 2 to 6, on the joins listed at the top.
* By chemlean: the scalar steps named in the text. 20 theorems: 16 pass (8 on stated hypotheses), 4 rest
  on `sorry`.
* Not run: test suite, ruff (as instructed). No float run.

## Run

```
uv run chemlean three_bodies/leaves/r3-k3-twist-C8-centred-return-time.chem.py
uv run chemlean --sorries three_bodies/leaves/r3-k3-twist-C8-centred-return-time.chem.py
```

Result: "not finished (20 theorems; resting 4 on sorry, 8 on assumptions)". `--sorries` lists SLOW,
N185_4, ETA_SMOOTH, G6.
