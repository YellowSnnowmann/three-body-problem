# h4-k2-graph-nf-ham-zero-drift. E2: the symplectic normal form has no action drift

Round 4 leaf, kind new-math. It serves the k2-graph core and
[r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md).
Program: [h4-k2-graph-nf-ham-zero-drift.chem.py](h4-k2-graph-nf-ham-zero-drift.chem.py).

**Status: proved-conditional. Strict closure: no.** The substance of E2, the exact zero `j`-drift of
the symplectic normal form, is proved below. Two inputs remain, both named: the read reduced
equations `P-HAM`, and — only for the uniform-in-`n` `C^9` bounds, not for the drift — the d-free
tube `TUBE`. No `sorry` remains for the drift.

**This pass closes the previous independent checker's gap.** The previous version proved the zero
drift of the normal form but rested its "no tube" claim on the finite normal-form Lemma 6.1, whose
only input for the smallness of the oscillation `P = K_P - <K_P>_lambda` was the *tube* bound
`|P| <= 4 C_f p^3`. The checker established that the claim is true but unproved as written: with
`gamma = O(p^3)` and a per-step correction `O(gamma^2/delta_i^2)`, and with the sharp
`delta_i = rho/(4(i+1)^2)`, the correction `(i+1)^4 gamma^2` is *not* small, so the divisor argument
is not closed by that bound alone. It also noted the correct tube-free bound: `d_lambda P = -f
Ghat^t = X_t/lambda'`, and the arc-field reads give `|X_t| <= C p^3`, `lambda' >= c1 p^-3`, hence
`|d_lambda P| = O(p^6)`. **This pass supplies and proves that bound** (section 5a): the oscillation
is *sixth order* in `p`, `|P| <= C p^6`, from the reduced equations alone, with no tube. The finite
normal form then exists on a fixed mass-only polydisc, and the zero `j`-drift is exact, **given the
reads only**. `TUBE` is needed only for the uniform-in-`n` bounds (E1's part).

**This pass also states precisely what E2 can and cannot give.** E2 as literally worded asks the
return map to be `(lambda + omega0(j), j)`. Split: the `j`-row is exactly `j` (section 7), and it
needs only the clock identity and the sixth-order bound; the `lambda`-row being a function of `j`
alone needs, in addition, the invariant graph `z = z_*(j)` (the parent's `S4(EXCL)` / `J-graph`).
Section 8 gives a **precise obstruction**: a lambda-free symplectic normal form can have a
`z`-dependent lambda-increment, so lambda-freeness does not give the literal lambda-row. This is
scoping, not a weakening: the parent's use of E2 (killing the constant drift) is exactly the `j`-row.

## What is new over the previous attempt (four changes)

1. **The oscillation is sixth order and needs no tube** (section 5a, the fix). `|P| <= C p^6` from
   `|X_t| <= C p^3`, `lambda' >= c1 p^-3`, and the exact identity `d_lambda hbar = -clock X_t`, all
   in the reduced-equation reads. This supplies the small `gamma` that Lemma 6.1 needs, so the
   finite normal form and its zero drift are **tube-free**.
2. **The zero drift is separated from the uniform bounds.** Theorem B (section 7) needs only the
   clock identity of section 4 and the sixth-order bound; `TUBE` appears only in Theorem A's
   uniform-in-`n` constants, which are E1's, not E2's.
3. **The lambda-row is scoped with an obstruction** (section 8): a lambda-free normal form need not
   have a `z`-independent lambda-increment, so E2's literal lambda-row is not a consequence of the
   symplectic scheme; it is the invariant graph.
4. **Two notational corrections are kept** (section 3): `K_raw = (G/R^2) K_P` (the sources' `H`
   hides the physical Hamiltonian and the outer angular momentum), and "the same `C^9` bounds" means
   the same order with constants free of `d, n`, not equal constants.

## 0. Notation

Reduced coordinates `(lambda, theta, t, z)`, `z = (a, kappa, eta, c, phi, v)`, `m = 8`; `lambda` is
the inner mean longitude (fast angle), conjugate to the centred action `t`, `theta` the angle of
`N = Y/R` in the frame, and `z` the rest (h41 section 2, arc-field section 0). Sources overload `H`
for **two** objects; to keep them apart write

    hbar = eps + rho B - Psi,      the physical Hamiltonian (note 95 line 48, read);
    G    = |Y x V| = |H_vec|,      the outer angular momentum (the sources' H);
    n(a) = a^(-3/2),   u = 1 + e cos(theta - phi),   1/R = K u / G^2,   R^2 = G^4/(K^2 u^2).

chi clock `dchi/dt = G/R^2` (arc-field section 0). `E` is the energy value: the shell is
`{hbar = E}`. The physical lambda rate is `g := dlambda/dt = n(a) + delta_l` (arc-field section 1,
a read); `delta_l` is the tide part, `|delta_l| <= C p^6` (joint-regime section 4, chlambda 7.5).
The chi-clock reduced field is `X = X_K + X_tide`, `X_K = ((R^2/G) n(a), 1, 0, 0)` (arc-field
section 2; the `1` is the **theta** row, the `t` and `z` rows of `X_K` are zero), and
`lambda'(chi) = (R^2/G)(n(a)+delta_l)` (arc-field section 1). Write `X_t` for the **t-row** of `X`,
`X_x = (X_theta, X_t, X_z)`, `f = K^2 u^2/(G^3 n(a))`, `Ghat = X_x/(1 + delta_l/n)`. The
**lambda-clock field** (divide `X` by `lambda'`) is `X_lambda = (1, f Ghat)`.

The **Poincare Hamiltonian** is

    K_P := (hbar - E)/g,        g = n(a) + delta_l.                       (0.1)

Here and below `G = |Y x V|` (the sources' `H`); `clock := G/R^2 = 1/lambda'` is the chi-clock rate.

## 1. Sources, and read status

* [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md), sections
  1, 2, 4, 5: **read in full.** Source of E1, E2, E3 and of the constant-drift warning.
* [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md), sections 0, 4, 5, 6,
  9: **read in full.** Source of the factorisation, of `f`, of `K_raw`, of `|delta_l| <= C p^6`, and
  of NF-ham as an open statement.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to 6: **read in
  full.** Source of `X_K`, of `lambda' >= c1 p^-3`, of the tide-row bound `|X_t| <= C p^3` (kind 2
  and 3, section 2, and the means, section 5), of `|Z_osc| <= C p^3`, and of the ratio
  `|Z_osc|/lambda' <= C p^6` (section 6). Its inner steps `CH_strip, CH_rates, CH_p_analytic` are
  named sorries there; they are reads here.
* [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md): **read in full.** Proves
  `CH-lambda` (the `TUBE` below), conditional on `CHART-FIELD` (the reduced field, read) and `IC`.
* [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md): **read in full.** A parallel proof of
  the same target; the module recursion and the two-section comparison are checked there. Not a
  premise here.
* [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md), sections 1, 5, 6: **read.** Its
  warning that zero drift does not make the **exact** graph lambda-independent is accepted and
  sharpened (section 8).
* [h42-exact-reduced-return](h42-exact-reduced-return.md), section 1 and J1: **read.** `J1`: the
  physical flow is the Hamiltonian flow of `hbar = eps + rho B - Psi` for
  `omega = d(u.dq + rho V.dY)`.
* [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README.md](H-README.md);
  [H-ROUND2.md](H-ROUND2.md); [H-ROUND3.md](H-ROUND3.md): **read.**
* Note [95](../notes/95-b-forced-pair.md), lines 40 to 52: **read** for `hbar`. Notes
  [183](../notes/183-b-polar-torque.md), [184](../notes/184-b-polar-band.md),
  [185](../notes/185-b-shrinking-band.md): **quoted through the leaves above, not reopened.** Note
  52 and Neishtadt 1984: **not read.** No paper is used; nothing rests on a quoted one.
* Cauchy on a polydisc, the periodic primitive, Taylor with integral remainder, the ratio test,
  `sum k^-2 = pi^2/6`, `pi/2 < 2`: standard, each use written inline.

## 2. Statement of E2, and what it is

The task's E2: *there is a symplectic (Lie-series) normal form of the lambda-clock Hamiltonian
`K = (hbar-E) f/(1+delta_l/n)` on `{K = 0}`, with the same `C^9` bounds as the Newton chart, whose
return map is exactly `(lambda + omega0(j), j)`; equivalently the averaged normal-form field has no
`j`-component.* It splits into four steps, of different character:

* **(a) the clock identity** (section 4): the lambda-clock field is `X_{K_P}` on the shell. A reading
  of the reduced equations (`P-HAM`), **not** a theorem of this leaf.
* **(b) the quantitative inputs** (section 5): the oscillation `P = K_P - <K_P>` obeys `|P| <= C p^6`
  (5a) and the fast frequency obeys `d_t K_0 in [1/2, 3/2]` (5b). **Both are tube-free.**
* **(c) the symplectic normal form and the zero drift** (sections 6, 7): the finite normal form
  exists on a fixed mass-only polydisc, and a lambda-free Hamiltonian has `t' = -d_lambda K_nf = 0`
  **exactly**. This is the substance of E2.
* **(d) why it is needed** (section 8): the constant-drift counter-model, and the lambda-row
  obstruction.

## 3. Two corrections to the statement

1. **`K_raw` is `K_P` times a lambda-free factor.** With `f = K^2 u^2/(G^3 n(a))` and
   `G^2 = R^2 K u` (from `1/R = K u/G^2`), `f n(a) = G/R^2` (program:
   `the_stated_multiplier_is_the_lambda_clock_hamiltonian_times_G_over_R2`). Hence

       K_raw := (hbar - E) f/(1+delta_l/n) = (hbar-E) G/R^2 /(n+delta_l) = (G/R^2) K_P.

   `G/R^2` is lambda-free. The source leaves write `K_P = (H-E)/(n+delta_l)` with `H = hbar` while
   the factor `H/R^2` there uses `H = G`; their single symbol `H` hides two objects. The algebra is
   checked in the program theorem named above.
2. **"The same `C^9` bounds" cannot mean identical constants.** The Newton chart of the r3 leaf is
   the non-symplectic shear `Phi_n = (lambda, x+u)`; the Lie chart of section 6 is a composition of
   Hamiltonian flows. They are different maps, so their constants differ. What is true, and what the
   parent needs, is the same **order** (`O(p^3)`) with all constants free of `d` and of `n`
   (section 9), not equal numbers.

## 4. The clock identity: the lambda-clock field is `X_{K_P}` on the shell

**Lemma 4.1 (proved).** `K_raw = (G/R^2) K_P`; both have the same oriented orbits.

*Proof.* Section 3, item 1; `G/R^2 > 0`. QED.

**Lemma 4.2 (proved given the reduced equations).** On `{hbar = E}`, `d_t K_P = 1`, where `d_t` is
the `t`-derivative and `t` is conjugate to `lambda`.

*Proof.* `K_P = (hbar-E)/g`, `g = n+delta_l`. Then
`d_t K_P = d_t(hbar-E)/g - (hbar-E) d_t g/g^2`. On the shell `hbar-E = 0` kills the second term, and
`d_t hbar = g` is the physical lambda rate `{lambda, hbar}` (arc-field section 1, read), so
`d_t K_P = g/g = 1`. QED. (Program: `the_poincare_hamiltonian_has_unit_t_frequency`.)

**Lemma 4.3 (proved given the reduced equations).** `grad K_P = grad hbar/g` on the shell, so
`X_{K_P} = X_{hbar}/g` there.

*Proof.* `dK_P = dhbar/g - (hbar-E) dg/g^2 = dhbar/g` on the shell; apply the linear symplectic `J`.
QED. (Program: `the_clock_matches_the_poincare_gradient_on_the_shell`,
`the_lambda_clock_field_is_hamiltonian_on_the_shell`.)

**Lemma 4.4 (clock identity; proved given the reduced equations).** On the shell `X_lambda = X_{K_P}`,
and `X_{K_P}` is tangent to the shell.

*Proof.* The lambda clock is the chi clock divided by its lambda-rate: `X_lambda = X/lambda'(chi)`
with `X = X_{hbar}/clock` (`clock = dchi/dt = G/R^2`, so the chi-clock field is `X = X_{hbar}/clock`)
and `lambda'(chi) = g/clock`. Hence `X_lambda = (X_{hbar}/clock)/(g/clock) = X_{hbar}/g = X_{K_P}` on
the shell by Lemma 4.3. The shell is `{K_P = 0}` (`g > 0`), and `X_{K_P}(K_P) = {K_P,K_P} = 0`, so it
is invariant. QED. (Program: `the_lambda_clock_field_is_hamiltonian_on_the_shell`.)

**What Lemma 4.4 uses (`P-HAM`, a read).** The physical flow is Hamiltonian for `hbar` (note 95, h42
J1, read); the reduction by rotation preserves it (`h42` section 1, read); the chi factorisation
`lambda'(chi) = (G/R^2) g` (arc-field section 1, joint-regime section 4, read); `(lambda, t)` is a
canonical pair, so `{t, hbar} = -d_lambda hbar`. The global reduced canonical coordinates, the
centred action `t`, and transversality of the two sections are the same read. No smallness is used.

**Lemma 4.5 (holomorphy; proved given the reduced equations).** There is a polydisc `U` about every
real band point, of radius `rho` mass-only and independent of `d`, on which `hbar`, `n(a)`,
`delta_l`, `g` are holomorphic and `|g| in [1/2, 2]`.

*Proof.* On the band `a in [4/5, 6/5]`, `r = |q|` is bounded below, `R = |Y| >= 1/(8 p^2) > 0`
(arc-field part (i)), so `eps = |u|^2/2 - 1/r`, `B = |V|^2/2 - K/R`, `Psi` are holomorphic on a fixed
neighbourhood; `n(a) = a^{-3/2}` is holomorphic with `|n| in [1/2, 2]`; `delta_l` is a finite sum of
tide terms, holomorphic there with `|delta_l| <= C p^6` (joint-regime section 4); and
`|delta_l/n| <= C p^6 <= 1/10`, so `|g| in [1/2, 2]`. QED.

## 5. The two quantitative inputs, both tube-free

### 5a. The oscillation is sixth order, and needs no tube (the fix)

**Lemma 5.1 (oscillation; proved from the reduced equations, no tube).** Let `P := K_P - <K_P>_lambda`
(the `lambda`-mean-zero part). On `U`,

    |d_lambda K_P| <= C_1 p^6,        |P| <= (pi/2) C_1 p^6 <= 2 C_1 p^6.

*Proof.* Two exact facts, both on `U`, then the bounds.

(i) `d_lambda hbar = -clock X_t`. The t-rows of the two fields are the rates of `t`: the chi-clock
field has `X_t = dt/dchi`, and the physical field has `X_hbar^t = dt/ds = {t, hbar} = -d_lambda
hbar` with `s` the physical time. Since `X = X_{hbar}/clock` (Lemma 4.4's read), `X_hbar^t =
clock X_t`, i.e. `d_lambda hbar = -clock X_t`. Everything is holomorphic on `U`.

(ii) `d_lambda K_P = d_lambda hbar/g - (hbar-E) d_lambda g/g^2`. On the shell `hbar-E = 0`; on `U`,
`|hbar - E| <= C_2 rho`.

The bounds. `|clock| = G/R^2 = K^2 u^2/G^3 <= K^2 (2)^2 /(sqrt(K)/(2p))^3 = 32 sqrt(K) p^3 =: ck p^3`
using `|u| = |1 + e cos(theta-phi)| <= 2` (band `|e| <= 1`) and `G >= sqrt(K)/(2p)` (arc-field (i)),
so `ck = 32 sqrt(K)`, mass-only. The t-row of the tide obeys `|X_t| <= C_X p^3` (arc-field section 2,
kinds 2 and 3, and section 5 for the means; the t-row is a tide row, `X_K^t = 0`). Hence by (i)

    |d_lambda hbar| = |clock| |X_t| <= ck C_X p^6 =: A_h p^6,  A_h mass-only.

The `lambda`-dependence of `g = n(a) + delta_l` is only in `delta_l` (`n(a)` is lambda-free), and
`|d_lambda delta_l| <= A_d p^6` on `U` (Cauchy on the strip of a function bounded by `C p^6`,
mass-only). With `|g| >= 1/2` and `|hbar - E| <= C_2 rho`:

    |d_lambda K_P| <= A_h p^6/(1/2) + (C_2 rho)(A_d p^6)/(1/2)^2 = (2 A_h + 4 C_2 rho A_d) p^6 =: C_1 p^6,
    C_1 positive and mass-only.

Finally `P` is holomorphic, lambda-periodic, and has lambda-mean zero, so `P = I(d_lambda P)` with
the mean-zero primitive `I`, and the sharp primitive bound `|I h| <= (pi/2) sup|h|` (program:
`the_periodic_primitive_is_at_most_pi_over_two`; `pi/2 < 2`). Hence `|P| <= (pi/2) C_1 p^6 <= 2 C_1
p^6`. QED. (Program: `the_action_row_of_hbar_is_sixth_order`,
`the_poincare_hamiltonian_oscillation_is_sixth_order`, `the_reciprocal_of_the_divisor_is_at_most_two`,
`the_oscillation_is_sixth_order_without_a_tube`.)

**Why the previous bound was a factor `p^3` too weak.** The previous Lemma bounded `|f Ghat^t| <=
|f| |Ghat| <= C_f p^3 * 2` using the tube datum `|Ghat| <= 2`. But `|Ghat| <= 2` is dominated by the
**theta** row of `Ghat` (which is `X_theta/(1+delta_l/n) ~ 1`); the **t**-component `Ghat^t = X_t/g`
is a tide row of size `O(p^3)`, so `|f Ghat^t| <= C_f p^3 * O(p^3) = O(p^6)`. Equivalently
`f Ghat^t = X_t/lambda'` with `lambda' >= c1 p^-3`. The bound `O(p^6)` is the sharp one for the
divisor, and it uses only the arc-field reads, not `TUBE`. (Program:
`x_t_over_lambda_prime_is_sixth_order`.)

**Corollary 5.1' (small `gamma`).** Since `C_1` is mass-only, for any prescribed mass-only `gamma_0`
there is `p_1` mass-only with
`gamma := sup_U |P| <= 2 C_1 p^6 <= gamma_0` for `p < p_1`. So the oscillation is small on a fixed
polydisc, **uniformly in `d`**, with no tube input. This is exactly the input Lemma 6.1 lacked.

### 5b. The fast frequency is in `[1/2, 3/2]`, also tube-free

**Lemma 5.2 (frequency; proved from the reduced equations and Lemma 4.5, no tube).**
`d_t K_P = 1 + O(hbar-E)` on `U`; hence `d_t K_0 = 1 + O(rho)` and, for `rho` mass-only small,
`|d_t K_0 - 1| <= 1/2`, so `d_t K_0 in [1/2, 3/2]` and `1/d_t K_0 in [2/3, 2]`, with no `d` and no
`p`.

*Proof.* `d_t K_P = d_t hbar/g - (hbar-E) d_t g/g^2 = 1 - (hbar-E) d_t g/g^2` by `d_t hbar = g`
(Lemma 4.2's read); `d_t g` is bounded (mass-only, `g` tame), and `|hbar-E| <= C_2 rho` on `U`, so
`|d_t K_P - 1| <= C rho`. On the shell it is exactly `1`. Averaging over `lambda`, `d_t K_0 = 1 +
O(rho)`. Choose the (mass-only) polydisc radius `rho` with `C rho <= 1/2`. Nothing here uses the
tide magnitudes or `TUBE`. QED. (Program:
`the_frequency_of_K_0_is_between_a_half_and_three_halves`.)

**Non-resonance.** `d_t K_0 in [1/2,3/2]` is the only non-resonance input: every Fourier mode `k != 0`
of `lambda` has divisor `i k d_t K_0` with `|k d_t K_0| >= 1/2 != 0`. So **no** `lambda`-mode is
resonant (program: `the_unit_frequency_has_no_resonant_mode`), which is what lets the normal form
remove the whole oscillation.

**What `TUBE` would add, and is not used here.** `TUBE` (= the chlambda `CH-lambda`) gives
`|f| <= 600 sqrt(K) p^3` and `|Ghat| <= 2` on the d-free polydisc, with `sigma0, tau0, C_f, d0`
mass-only (chlambda Lemma 1, conditional on `CHART-FIELD` and `IC`). Those two bounds are exactly
what the **uniform-in-`n` `C^9`** constants of Theorem A need (the geometric gain `q^n`), and they
are what the previous version wrongly also used for `gamma`. This leaf's `gamma` comes instead from
the sixth-order bound of 5a, so E2's zero drift does not use `TUBE`.

## 6. The symplectic normal form

**Lemma 6.1 (finite normal form; proved from Lemma 4.5, Lemma 5.1, Lemma 5.2, no tube).** Assume
`K_P` holomorphic on a fixed mass-only polydisc `U` (Lemma 4.5), `d_t K_0 in [1/2,3/2]` on `U`
(Lemma 5.2), and `gamma = sup_U |P| <= gamma_0` for a mass-only `gamma_0` (Corollary 5.1' gives
`gamma = O(p^6)`, so this holds for `p < p_1`). Then for each **fixed** `N` the
homological recursion runs `N` steps on a fixed smaller polydisc and gives a canonical (symplectic),
real-on-the-real-set chart `Phi_N` and a lambda-free `K_nf^{(N)}` with `K_P o Phi_N - K_nf^{(N)} =
O(gamma^{N+1})` (an `N`-dependent constant).

*Proof.* The one-step homological equation is `{chi_j, K_0^{(j)}} = P_j`, solved by
`chi_j = I(P_j)/d_t K_0^{(j)}`. `K_0^{(0)} = K_0`, `P_0 = P`, and the recursion preserves
holomorphy and lambda-periodicity. Set `K_0^{(j+1)} = K_0^{(j)} + <Q_j>`, `P_{j+1} = Q_j - <Q_j>`
with `Q_j` the one-step residual. On a fixed polydisc, `Q_j = O(gamma_j^2)` and
`d_t<Q_j> = O(gamma_j^2)`, so `gamma_{j+1} <= A gamma_j^2` and the divisor obeys

    d_t K_0^{(j)} = d_t K_0 + O(sum_{i<j} gamma_i^2) = d_t K_0 + O(gamma^2),
    |d_t K_0^{(j)}| >= 1/2 - A gamma^2 >= 1/4      for gamma <= min(1/2, 1/(2 sqrt(A))),

so every `chi_j` is holomorphic and bounded (`|chi_j| <= 4 (pi/2) gamma_j`) on the polydisc. For a
**fixed** `N` the total domain loss (`sum_{j<N} |chi_j|`) and the correction sizes are finite, so a
fixed smaller polydisc works, the time-one flows `phi_j` exist there, and (being Hamiltonian flows)
are canonical and real. The composition `Phi_N = phi_0 o ... o phi_{N-1}` is canonical and real, and
`K_nf^{(N)} = K_0 + sum <Q_j>` is lambda-free. No convergence of the whole series and no tube are
used; only `gamma <= gamma_0` (mass-only small), which Corollary 5.1' gives. QED.

**Theorem A (uniform-in-`n` bounds; proved given `TUBE`, Theorem A of the r3 leaf).** With the
`TUBE` datum, there are mass-only `p_1`, `q in (0,1)`, `C_k`, such that for all `p < p_1` and every
`n` there is `Phi_n = phi_0 o ... o phi_{n-1}` on a fixed tube of half the width with

    K_P o Phi_n = K_nf,n + R_n,   d_lambda K_nf,n = 0,
    |R_n| <= gamma q^n,           ||R_n||_{C^k} <= C_k gamma q^n,   ||Phi_n - id||_{C^k} <= C_k gamma,  k <= 9,

all constants free of `d` and of `n`. *Proof.* The geometric recursion `gamma_{j+1} <= [16 A rho^-2
gamma_j (j+1)^4] gamma_j` with `delta_j = rho/(4(j+1)^2)`; `max_j (j+1)^4 q^j = 81/2` at `j=5`, and
the mass-only smallness `1296 A gamma <= q rho^2` closes the induction (program:
`the_summable_margins_leave_a_fixed_tube`, `the_geometric_recursion_preserves_the_decay`,
`the_quartic_geometric_peak_is_81_halves`, `the_smallness_condition_covers_the_peak`). The **only**
place `TUBE` enters is the smallness `gamma <= q rho^2/(1296 A)` at *every* step for `n ~ p^-3`; the
drift of E2 does not need it. The full constant chase is in
[h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md); this leaf needs only the shape. QED.

## 7. The zero `j`-drift is structural (E2-core)

**Theorem B (exact zero drift; proved, no tube).** Let `K_nf` be holomorphic on `U` and lambda-free,
`d_lambda K_nf = 0`. Then the flow of `X_{K_nf}` has `t' = -d_lambda K_nf = 0` identically, for every
finite order, with no convergence, no averaging error and no area-preservation input. Its first
return to a transverse section has `j`-row **exactly** `j`, `j = t/d`, with no graph input.

*Proof.* In canonical coordinates `t' = {t, K_nf} = -d_lambda K_nf = 0`. So `t`, hence `j`, is
constant along every orbit; the return map fixes `j`. QED. (Program:
`the_lambda_free_normal_form_has_zero_action_rate`, `the_normal_form_return_keeps_j`,
`any_lambda_free_truncation_has_zero_j_drift`.)

**Corollary B' (E2-core, no tube).** Assume `P-HAM` (section 4) and the reduced-equation reads of
section 5a. Then there is a symplectic normal form at every finite order whose normal-form field has
no `j`-component, with `d`-free bounds for each fixed order, and **no tube input**. In particular the
parent's use of E2, to rule out the constant drift `c` of the decision leaf's counter-model, rests
on `P-HAM` and the sixth-order reads, not on `TUBE`.

*Proof.* Lemma 6.1 gives `Phi_N` and lambda-free `K_nf^{(N)}` (its `gamma <= gamma_0` is Corollary
5.1', which is tube-free); Theorem B gives the zero `j`-drift. QED.

**Why "averaged normal-form field" is the right object.** The clause of E2 is `t' = 0`, `K_nf`
lambda-free. It holds because `K_nf` is an average over `lambda` (`<Q>` at each step), and `d_t K_0`
has no zero (5b): the normal form removes the whole oscillation, not only its mean. No flux or
exactness input is used, and none is needed.

## 8. Why E2 cannot be dropped, and what its lambda-row needs

**E2 is not implied by E1 (proved algebra; the counter-model is the decision leaf's).** A lambda-free
area-preserving return map `(lambda + omega0(j), j + c(j))` has Jacobian `[[1, omega0'], [0, 1+c']]`,
determinant `1 + c'` (program: `a_lambda_free_area_preserving_map_has_a_constant_drift`). Area
preservation forces `c' = 0`, i.e. `c` **constant**, not `c = 0`. The decision leaf's sections 1 and
5 show a constant drift `s` with `m s > 1/4` breaks claim (c). So E1 plus area preservation does not
give the lemma; the Hamiltonian zero of E2 is a separate input. The flux route gives only the
**mean** of `e2`, quadratically, and only given exactness (program:
`the_flux_route_gives_the_mean_drift_only_quadratically`); Theorem B gives the whole `j`-row,
exactly, with neither.

**The lambda-row needs the invariant graph (precise obstruction).** Lambda-freeness gives the `j`-row
exactly `j`, but **not** that the lambda-increment is a function of `j` alone. Example (program:
`a_lambda_free_field_can_have_a_z_dependent_lambda_increment`): on the slow variables `(t, W)` with
`W` a component of `z`, take the lambda-free `K_nf = t^2/2 + t W`. Then `t' = -d_lambda K_nf = 0`
(the `j`-row is exactly `j`), while the lambda-rate is `lambda' = d_t K_nf = t + W`, which **depends
on `W`**, a component of `z`. So the lambda-increment `Delta lambda = integral (t+W) ds` is a function
of `(j, z)`, not of `j` alone; the literal E2 lambda-row `lambda + omega0(j)` is false without an
extra condition. It is true **on an invariant graph** `z = z_*(j)` (`Z(j, z_*(j)) = z_*(j)`), where
`omega0(j) := Delta lambda(j, z_*(j))` (program:
`the_implicit_zero_gives_an_invariant_lambda_free_graph`). That graph is the parent's `S4(EXCL)` /
`J-graph` ([h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) sections 2 to 5), a separate
dynamical input built by a fixed-point argument with the hyperbolic structure of H24; it is **not** a
consequence of the symplectic scheme and is not proved here.

**What E2 does not give.** It does not make the exact graph lambda-independent. A pure rotation at
fixed action preserves every graph, including lambda-dependent ones (graph-transform section 6); the
exact `j`-row is `j + e2` with exponentially small `e2` from `R_n` (E1/E3), and the exact graph is a
separate parent input. E2 supplies the normal-form zero, which is what E3 compares with.

## 9. Interface: the tube leaf, the Newton chart, the parent

**`TUBE`.** [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md) proves `CH-lambda`
on the full d-free polydisc for every `d in (0,d0]`: `f, Ghat` holomorphic, real on the band,
`2 pi`-periodic, `|f| <= 600 sqrt(K) p^3`, `|Ghat| <= 2`, widths mass-only; conditional on
`CHART-FIELD` (the reduced field, read) and `IC` (the true section coordinates). Its `TUBE` remains
the one `sorry`. It is needed here only for Theorem A's uniform-in-`n` constants, not for E2's drift.

**The Newton chart.** The Newton chart of
[r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) has
`|Phi_n - id| <= 3.25 M`, `M = C_M p^3`, `|R_n| <= 4*32^-n`, `C^9` constants free of `d`. Theorem A
has the same order with geometrically small remainders; the constants differ (section 3, item 2).

**The parent.** E1 is Theorem A plus the rate `gamma q^n <= C p^3 exp(-c0/p^3)` (program:
`the_geometric_remainder_has_a_d_free_rate`). E2 is Theorem B and Corollary B'. E3 is the
real-vs-normal comparison, not proved here. The parent's exponent arithmetic (`beta = c0 - 17a/2`,
the H6 cutoff `a = c0/N_H`, `N_H = B+J+11 >= 18`) is the r3 leaf's, unchanged and conditional on E1
to E3. `J-graph` is the parent's `S4(EXCL)`; it is **not** an input of E2 (section 8).

## 10. Verdict, sorries, joins, not claimed

**Proved here (hand proof, algebra in the program).** The clock correction 4.1; the clock identities
4.2, 4.3, 4.4; holomorphy 4.5; the **tube-free sixth-order oscillation 5.1** and its small-`gamma`
corollary; the frequency 5.2 and non-resonance; the finite normal form Lemma 6.1 (no tube); the
structural zero drift Theorem B and Corollary B'; the constant-drift obstruction; and the lambda-row
obstruction.

**Named `sorry` (in the program, `--sorries`).**

1. **`TUBE`.** The chlambda `CH-lambda`: the d-free polydisc and its `f, Ghat` bounds (open there on
   `CHART-FIELD` and `IC`). Needed only for the *uniform-in-`n` bounds* (Theorem A), **not** for the
   zero drift.

**Joins made only by reading.**

* `P-HAM`: the physical flow is the Hamiltonian flow of `hbar` (note 95, h42 J1); the reduction by
  rotation; the chi factorisation `lambda' = (G/R^2) g`; the canonical pair `(lambda, t)` and the
  identity `{t, hbar} = -d_lambda hbar`; the global reduced canonical coordinates, the centred action
  `t`, and transversality of the two sections. No program checks these.
* The reduced-equation order estimates of section 5a: `|X_t| <= C p^3` (arc-field kinds 2 and 3, the
  t-row) and `lambda' >= c1 p^-3` (arc-field part (i)). These are the arc-field `CH_strip`/`CH_rates`
  reads; `|delta_l| <= C p^6` is joint-regime section 4.
* `TUBE`'s inner reads `CHART-FIELD` and `IC`.
* The standard analytic facts written inline (Cauchy, the periodic primitive, Taylor with integral
  remainder, the ratio test).

**Not claimed.** That the exact return map has zero drift or a lambda-independent graph (section 8).
That the literal E2 lambda-row `lambda + omega0(j)` holds without the invariant graph (section 8,
obstruction). That `K_raw` has the **absolute** frequency bound `1/2 <= d_t K_0 <= 3/2`:
`d_t K_raw = G/R^2` degenerates like `d^2 p^3` at apocentre, so the clean absolute form is the `K_P`
case and the `K_raw` form is relative, through the lambda-free factor `G/R^2` (section 3). E1 and E3.
The parent `S4(EXCL)` graph. Any float computation as proof.

**Strict closure: no.** `TUBE`, `P-HAM` and the arc-field order reads are unproved here, and no
second agent has checked this argument. Conditional progress is not closure.

## 11. Checks

Ran in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` (branch `h-polar-leaves`):

```
uv run chemlean three_bodies/leaves/h4-k2-graph-nf-ham-zero-drift.chem.py
  -> the @main summary, then
     "not finished (37 theorems; resting 1 on sorry, 30 on assumptions)", exit 0
uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-nf-ham-zero-drift.chem.py
  -> the same, then exactly one sorry:
     line 596: theorem 'the_d_free_tube_and_the_bounds'
       to show: TUBE: chlambda CH-lambda (CHART-FIELD + IC): d-free tube of f, Ghat
uv run ruff check three_bodies/leaves/h4-k2-graph-nf-ham-zero-drift.chem.py
  -> "All checks passed!", exit 0
uv run ruff format --check three_bodies/leaves/h4-k2-graph-nf-ham-zero-drift.chem.py
  -> "1 file already formatted", exit 0
```

The `@main` summary printed is: *"E2: the oscillation of the Poincare Hamiltonian is sixth order
(|P| <= C p^6) from the reduced equations alone, with NO tube; the fast frequency lies in
[1/2,3/2]; the finite symplectic normal form exists on a fixed mass-only polydisc and its j-row is
EXACTLY j at every order; the literal lambda-row needs the invariant graph, which the symplectic
scheme does not supply. TUBE is needed only for the uniform-in-n bounds."*

The markdown is 448 lines. The full test suite, ruff over the whole repo and the general-theorem
`--sorries` check were not run; they belong to the final judge. No float run is used as proof. Only
the two assigned files were written (both appear as untracked in `git status`); chemlean, the
round-1/2/3 leaves and `CONTINUE.md` were not touched, and no commit was made.
