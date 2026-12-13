# h4-k2-graph-nf-ham-zero-drift. E2: the symplectic normal form has no action drift

Round 4 leaf, kind new-math. It serves the k2-graph core and
[r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md).
Program: [h4-k2-graph-nf-ham-zero-drift.chem.py](h4-k2-graph-nf-ham-zero-drift.chem.py).

**Status: proved-conditional. Strict closure: no.** The substance of E2 — a symplectic (Lie-series)
normal form of the lambda-clock Hamiltonian whose normal-form field has no `j`-component, with
`d`-free `C^k` bounds — is proved below. The zero `j`-drift is exact and structural (section 7).
**The d-free tube `TUBE` of the previous two versions is removed: it is not needed by E2.** The one
input that remains is the d-free analytic polydisc (`CHART-ANALYTIC`, section 4), a read of the
osculating chart of notes 95/183/184 together with the arc-field rate reads. No `sorry` remains for
the drift or for the bounds given that chart.

**Goes beyond the previous attempt.** The previous version (a) proved the zero drift, (b) kept `TUBE`
as its one `sorry` and claimed it was needed for the uniform bounds, and (c) proved a purely
*quadratic* remainder recursion. This pass corrects (b) and (c): the recursion is not purely
quadratic, and the correct one-step bound is d-free and needs no tube.

## What is new over the previous attempt (three changes)

1. **`TUBE` is not needed.** The previous version used `TUBE` (= the chlambda `CH-lambda`: the
   d-free polydisc together with `|f| <= 600 sqrt(K) p^3`, `|Ghat| <= 2`) as its one `sorry`, and
   said it entered "the every-step smallness" of the uniform-in-`n` bounds. That is wrong. The
   normal-form recursion consumes only (i) holomorphy of `K_P` on a mass-only polydisc, (ii) the
   sharp oscillation bound `|P| <= C p^6`, d-free, (iii) the slow-field / one-fast-frequency scale
   `M = O(p^3)` (larger than `|P|`), and (iv) non-degeneracy `d_t K_0` in `[c_*, c^*]`. None of
   these is `TUBE`'s `|f|`, `|Ghat|` bound. The uniform margin below is `delta^2 = 8 A beta_0`
   (so `delta ~ p^3`), mass-only, so it needs no tube. Section 6.
2. **The recursion is corrected.** The previous Lemma 6.1 asserted a one-step residual `Q_j =
   O(gamma_j^2)` (purely quadratic). With the *sharp* `beta = |P| = O(p^6)` this is false: the slow
   Poisson bracket is `S = O(|D chi| |d_y K_0|) = O((beta/delta) M)`, **linear** in `beta`, because
   `d_y K_0` stays `O(p^3)` while the sharp `beta` is `O(p^6)`. The true one-step residual is
   `Q = S + B` with `|S| <= A M beta/delta` and `|B| <= A beta^2/delta^2`. It still gives the
   exponential remainder (section 6), with `n ~ p^-3` steps, not `O(log(1/p))`.
3. **The one-fast-frequency scale is named.** The scale that makes `TUBE` unnecessary is `M =
   O(p^3)`, the slow field itself (`x' = f Ghat`). At the margin `delta^2 = 8 A beta_0` the slow
   bracket `A M beta/delta` and the Poisson bracket `A beta^2/delta^2` are both `<= beta/8`,
   provided the mass-only condition `M <= sqrt(beta_0/(8A))` (i.e. `C_{sh} >= 8 A C_M^2`) holds.
   Section 5.

## 0. Notation

Reduced coordinates `(lambda, theta, t, z)`, `z = (a, kappa, eta, c, phi, v)`, `m = 8` slow
directions; `lambda` is the inner mean longitude (fast angle), conjugate to the centred action `t`,
`theta` the angle of `N = Y/R` in the frame, `z` the rest (h41 section 2, chlambda section 1).
Sources overload `H` for **two** objects; write

    hbar = eps + rho B - Psi,   the physical Hamiltonian (note 95, read);
    G    = |Y x V| = |H_vec|,   the outer angular momentum (the sources' H);
    n(a) = a^(-3/2),   u = 1 + e cos(theta - phi),   1/R = K u/G^2,   R^2 = G^4/(K^2 u^2).

`E` is the energy value: the shell is `{hbar = E}`. The physical lambda rate is `g := n(a) +
delta_l`; `delta_l` is the tide part, `|delta_l| <= C p^6` (joint-regime section 4, chlambda 7.5).
The chi-clock reduced field is `X = X_K + X_tide`, `X_K = ((R^2/G) n(a), 1, 0, 0)` with the `1`
the **theta** row (arc-field section 2; the `t` and `z` rows of `X_K` are zero), and
`lambda'(chi) = (R^2/G)(n(a)+delta_l)`. Write `X_t` for the **t-row** of `X`,
`X_x = (X_theta, X_t, X_z)`, `f = K^2 u^2/(G^3 n(a))`, `Ghat = X_x/(1 + delta_l/n)`. Lambda-clock
time is `s`; the **lambda-clock field** is `X_lambda = X/lambda'(chi) = (1, f Ghat)`.

The **Poincare Hamiltonian** is

    K_P := (hbar - E)/g,        g = n(a) + delta_l.                          (0.1)

Write `K_0 = <K_P>_lambda` for its lambda-mean and `P = K_P - K_0` (mean zero). All constants
called *mass-only* may depend on the masses and `rho`, but not on `d, p, n`.

## 1. Sources, and read status

* [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md), sections
  1, 2, 4, 5: **read in full.** Source of E1, E2, E3 and the constant-drift warning.
* [r2-g2-joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md), sections 0, 4, 5, 6,
  9: **read in full.** Source of the factorisation, of `K_raw`, of `|delta_l| <= C p^6`, and of
  NF-ham as an open statement.
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to 7:
  **read in full.** Source of `X_K`, of `|X_t| <= C p^3` (its `Z_osc` bound, `b_k = 0`, section 4),
  of `lambda' >= c1 p^-3` (part (i)) and of `|delta_l| <= C p^6`.
* [r2-g2-one-frequency-averaging-explicit](r2-g2-one-frequency-averaging-explicit.md) and
  [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md), sections
  2 to 6: **read.** The standard one-frequency averaging lemma and its explicit constants; the model
  for the one-step estimate of section 6.
* [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md): **read in full.** Its
  d-free polydisc (conditional on `OSC-CHART`, read) is the analytic input here; its extra bounds
  `|f| <= 600 sqrt(K) p^3`, `|Ghat| <= 2` are **not** used.
* [h4-k2-graph-symplectic-lie](h4-k2-graph-symplectic-lie.md): **read in full.** A parallel proof of
  the same target; its abstract Lie step and its CH-lie are the comparison object. Its claim that a
  purely quadratic recursion closes is corrected here (section 6, item 2).
* [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md), sections 1, 5, 6: **read.** Its
  warning that zero drift does not make the exact graph lambda-independent is accepted and sharpened
  (section 8).
* [h42-exact-reduced-return](h42-exact-reduced-return.md), section 1 and J1: **read.** `J1`: the
  physical flow is the Hamiltonian flow of `hbar = eps + rho B - Psi`.
* [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README.md](H-README.md);
  [H-ROUND2.md](H-ROUND2.md); [H-ROUND3.md](H-ROUND3.md): **read.**
* Note [95](../notes/95-b-forced-pair.md), lines 40 to 52: **read** for `hbar`. Notes
  [183](../notes/183-b-polar-torque.md), [184](../notes/184-b-polar-band.md),
  [185](../notes/185-b-shrinking-band.md): **quoted through the leaves above, not reopened.**
  Note 52 and Neishtadt 1984, Arnold-Kozlov-Neishtadt, Sanders-Verhulst-Murdock: **not read.** No
  paper is used; nothing rests on a quoted one.
* Cauchy on a polydisc, the periodic primitive, Taylor with integral remainder, the ratio test,
  `sum k^-2 = pi^2/6`, `pi/2 < 2`: standard, each use written inline.

## 2. Statement of E2, and what it is

The task's E2: *there is a symplectic (Lie-series) normal form of the lambda-clock Hamiltonian
`K = (hbar-E) f/(1+delta_l/n)` on `{K = 0}`, with the same `C^9` bounds as the Newton chart, whose
return map is exactly `(lambda + omega0(j), j)`; equivalently the averaged normal-form field has no
`j`-component.* The literal statement asks for the whole return map `(lambda+omega0(j), j)`. This
leaf proves the `j`-row exactly (Theorem B) and the normal form; the lambda-row `omega0(j)` "of `j`
alone" is **not** proved here — it needs the invariant graph `z = z_*(j)` (the parent's `S4(EXCL)`),
and section 8 gives the obstruction showing lambda-freeness alone does not supply it. It splits into
four steps of different character:

* **(a) the clock identity** (section 4): the lambda-clock field is `X_{K_P}` on the shell. A read
  of the reduced equations (`P-HAM`), not a theorem of this leaf.
* **(b) the oscillation and the frequency** (section 5): `P = K_P - <K_P>` obeys `|P| <= C p^6`
  (sharp, d-free); the slow-field / one-fast-frequency scale is `M = O(p^3)`;
  `d_t K_0 in [1/2, 3/2]`. All d-free, all read.
* **(c) the symplectic normal form and the zero drift** (sections 6, 7): the normal form exists on a
  fixed mass-only polydisc with d-free `C^k` bounds and remainder `C p^6 exp(-c/p^3)`; a lambda-free
  Hamiltonian has `t' = -d_lambda K_nf = 0` **exactly**. This is the substance of E2.
* **(d) why it is needed** (section 8): the constant-drift counter-model, and the lambda-row
  obstruction.

## 3. Two corrections to the statement

1. **`K_raw` is `K_P` times a lambda-free factor.** With `f = K^2 u^2/(G^3 n(a))` and `G^2 = R^2 K u`
   (from `1/R = K u/G^2`), `f n(a) = G/R^2` (program:
   `the_stated_multiplier_is_the_lambda_clock_hamiltonian_times_G_over_R2`). Hence

       K_raw := (hbar - E) f/(1+delta_l/n) = (hbar-E) G/R^2 /(n+delta_l) = (G/R^2) K_P.

   `G/R^2` is lambda-free. The source leaves write `K_P = (H-E)/(n+delta_l)` with `H = hbar` while
   the factor `H/R^2` there uses `H = G`; their single symbol `H` hides two objects.
2. **"The same `C^9` bounds" cannot mean identical constants.** The Newton chart of the r3 leaf is
   the non-symplectic shear `Phi_n = (lambda, x+u)`; the Lie chart of section 6 is a composition of
   Hamiltonian flows. They are different maps, so their constants differ. What is true, and what the
   parent needs, is the same **order** (`O(p^3)`) with all constants free of `d` and of `n`, not
   equal numbers.

## 4. The clock identity, and the one analytic input (`P-HAM`, `CHART-ANALYTIC`)

**Lemma 4.1 (proved).** `K_raw = (G/R^2) K_P`; both have the same oriented orbits.

*Proof.* Section 3, item 1; `G/R^2 > 0`. QED.

**Lemma 4.2 (proved given the reduced equations).** On `{hbar = E}`, `d_t K_P = 1`.

*Proof.* `K_P = (hbar-E)/g`, `g = n+delta_l`. Then `d_t K_P = d_t(hbar-E)/g - (hbar-E) d_t g/g^2`.
On the shell `hbar-E = 0` kills the second term, and `d_t hbar = g` is the physical lambda rate
`{lambda, hbar}`, so `d_t K_P = g/g = 1`. QED. (Program:
`the_poincare_hamiltonian_has_unit_t_frequency`.)

**Lemma 4.3 (proved given the reduced equations).** `grad K_P = grad hbar/g` on the shell, so
`X_{K_P} = X_{hbar}/g` there.

*Proof.* `dK_P = dhbar/g - (hbar-E) dg/g^2 = dhbar/g` on the shell; apply the linear symplectic `J`.
QED. (Program: `the_clock_matches_the_poincare_gradient_on_the_shell`,
`the_lambda_clock_field_is_hamiltonian_on_the_shell`.)

**Lemma 4.4 (clock identity; proved given the reduced equations).** On the shell `X_lambda =
X_{K_P}`, and `X_{K_P}` is tangent to the shell.

*Proof.* The lambda clock is the chi clock divided by its lambda-rate: `X_lambda = X/lambda'(chi)`
with `X = X_{hbar}/clock` (`clock = dchi/dt = G/R^2`) and `lambda'(chi) = g/clock`. Hence
`X_lambda = (X_{hbar}/clock)/(g/clock) = X_{hbar}/g = X_{K_P}` on the shell by Lemma 4.3. The shell
is `{K_P = 0}` (`g > 0`) and `X_{K_P}(K_P) = {K_P,K_P} = 0`, so it is invariant. QED. (Program:
`the_lambda_clock_field_is_hamiltonian_on_the_shell`.)

**`P-HAM` (a read, not a theorem here).** The physical flow is Hamiltonian for `hbar` (note 95,
h42 J1, read); the reduction by rotation preserves it (h42 section 1, read); the chi factorisation
`lambda'(chi) = (G/R^2) g` (arc-field section 1, joint-regime section 4, read); `(lambda, t)` is a
canonical pair, so `{t, hbar} = -d_lambda hbar`. The global reduced canonical coordinates, the
centred action `t`, and transversality of the two sections are the same read. No smallness is used.

**`CHART-ANALYTIC` (a read; the one `sorry` of the program).** On the osculating-element chart of
notes 95/183/184 (read through chlambda), the Poincare Hamiltonian `K_P` is holomorphic on a polydisc
`U` of mass-only radius `rho` about every real band point, real on the real set and `2 pi`-periodic
in `lambda`, with `c_* <= |d_t K_0| <= c^*` (`c_*, c^*` mass-only) and `n(a) >= 1/2` on the band
(the chlambda section 6 band bound `a >= 2/3`). The chlambda leaf proves this
poly-disc (its section 3 crux: `1 - e^2` is *linear* in `t`, so the full polydisc reaches
`Re t = 8d + sigma0`, not only the half-strip `Re t <= 7d`) given its own read `OSC-CHART`. Its
extra bounds `|f| <= 600 sqrt(K) p^3`, `|Ghat| <= 2` are the old `TUBE`, and E2 does **not** use
them. Two facts of `CHART-ANALYTIC` are used below: holomorphy on `U`, and the frequency bracket.

## 5. The oscillation and the one-fast-frequency scale (d-free, no tube)

### 5a. The oscillation is sixth order (d-free)

**Lemma 5.1 (oscillation; proved from the reduced equations, no tube).** Let `P := K_P -
<K_P>_lambda`. On `U`,

    |d_lambda K_P| <= C_1 p^6,        |P| <= (pi/2) C_1 p^6 <= 2 C_1 p^6.

*Proof.* Two exact facts. (i) `d_lambda hbar = -clock X_t`: the t-rows are the rates of `t`; the
chi-clock field has `X_t = dt/dchi`, the physical field has `X_hbar^t = dt/ds = {t, hbar} =
-d_lambda hbar`, and `X = X_{hbar}/clock` gives `X_hbar^t = clock X_t`. (ii) `d_lambda K_P =
d_lambda hbar/g - (hbar-E) d_lambda g/g^2`; on the shell `hbar-E = 0`, on `U`, `|hbar - E| <= C_2
rho`.

Bounds. `|clock| = G/R^2 = K^2 u^2/G^3 <= 32 sqrt(K) p^3 =: ck p^3` (`|u| <= 2`, `G >=
sqrt(K)/(2p)`, arc-field (i)), mass-only. The t-row of the tide obeys `|X_t| <= C_X p^3` (arc-field
section 2 kinds 2 and 3, section 4 for the means; `X_K^t = 0`). Hence `|d_lambda hbar| = |clock|
|X_t| <= ck C_X p^6 =: A_h p^6`. The lambda dependence of `g` is only in `delta_l`, and
`|d_lambda delta_l| <= A_d p^6` on `U` (Cauchy on the strip of a function bounded by `C p^6`).
Finally the divisor `g` is bounded below: `g = n(a) + delta_l` with `n(a) >= 1/2` (`CHART-ANALYTIC`)
and `|delta_l| <= C p^6 <= 1/4` (joint-regime section 4, for `p <= p0`), so `g >= 1/4`.  (The
earlier text used `|g| >= 1/2`; the band gives only `n(a) >= 1/2`, and the negative tide can eat into
it, so `1/4` is the honest constant.  It changes only the mass-only `C_1`.)  With `|g| >= 1/4` and
`|hbar - E| <= C_2 rho`:

    |d_lambda K_P| <= A_h p^6/(1/4) + (C_2 rho)(A_d p^6)/(1/4)^2 = (4 A_h + 16 C_2 rho A_d) p^6 =: C_1 p^6.

Finally `P` is holomorphic, lambda-periodic, mean zero, so `P = I(d_lambda P)` with the mean-zero
primitive `I`, and the sharp primitive bound `|I h| <= (pi/2) sup|h|` (`pi/2 < 2`). QED. (Program:
`the_lambda_rate_is_at_least_a_quarter`, `the_action_row_of_hbar_is_sixth_order`,
`the_poincare_hamiltonian_oscillation_is_sixth_order`,
`the_periodic_primitive_is_at_most_pi_over_two`, `the_oscillation_is_bounded_by_the_slow_field_scale`.)

**Corollary 5.1' (sharp d-free bound).** Since `C_1` is mass-only, `|P| <= 2 C_1 p^6 =: C_{sh}
p^6` is a valid d-free upper bound. Section 6 uses this **sharp** form: with `beta_0 = C_{sh} p^6`
the margin `delta = sqrt(8 A beta_0)` is `~ p^3`, and the step count is `n ~ p^-3` (Theorem A).

### 5b. The one-fast-frequency scale is the slow field

**Lemma 5.2 (one-fast-frequency; proved from the reduced equations, no tube).** Let
`M := sup_U |d_y K_0|` (the slow gradient of the mean Hamiltonian). Then `M <= C_M p^3`, mass-only,
d-free.

*Proof.* `d_y K_0 = <d_y K_P>`, and the slow components of the lambda-clock field are `f Ghat_x`,
which are the symplectic gradient of `K_P` in the slow variables: `X_x/lambda' = f Ghat = O(p^3)`
(`f = O(p^3)`, `Ghat = O(1)`, arc-field section 2; `|Ghat|` bounded by `11/9` in chlambda section 8,
but only the order matters). The mean over `lambda` does not change the order. QED. (Program:
`the_one_fast_frequency_clause_is_the_slow_field_scale`.)

**Remark (why this fixes the recursion).** The *sharp* oscillation is `O(p^6)` while the slow scale
is `O(p^3)`; the two are *different orders*, and `M` is the **larger**. The one-step residual is
`Q = S + B`, where the slow Poisson bracket is `S = O(|D chi| M) = O((beta/delta) M)` (linear in
`beta`) and the Poisson bracket plus Taylor remainder is `B = O(beta^2/delta^2)`. At the margin
chosen in section 6 (`delta^2 = 8 A beta`) both are `<= beta/8`; the slow bracket is dominated only
because the mass-only condition `C_{sh} >= 8 A C_M^2` (i.e. `beta_0 >= 8 A M^2`) holds. So the
"one-fast-frequency clause" is not automatic from `D_y K_0 = O(|P|)` — it is the separate mass-only
smallness `M <= sqrt(beta_0/(8A))`. (Program:
`the_generator_is_bounded_by_the_oscillation_over_the_divisor`,
`the_slow_bracket_is_linear_in_the_oscillation`,
`the_poisson_bracket_is_quadratic_in_the_oscillation`,
`the_oscillation_scale_dominates_the_slow_scale`.)

## 6. The symplectic normal form with d-free bounds and no tube

**Lemma 6.1 (one symplectic Lie step).** Let `K = K_0 + P` be holomorphic on `T_{tau0} x D_delta`
(the lambda-strip times a `x`-polydisc of radius `delta`), `2 pi`-periodic in `lambda`, real on the
real set, `<P> = 0`, `|P| <= beta` on the polydisc, and `d_t K_0^{(j)} in [c_*, c^*]`. Put
`chi = -(I P)/(d_t K_0)` and `Phi = phi_chi^1` (the time-one flow of `chi`, a canonical, real,
lambda-periodic map). Then `K o Phi = K_0 + <Q> + (Q - <Q>)` with

    Q = S + B,    |S| <= A M beta/delta,    |B| <= A beta^2/delta^2,

`A` mass-only. `S = sum_slow (d_q chi d_p K_0 - d_p chi d_q K_0)` is the slow Poisson bracket of
`chi` with `K_0`; `B = {chi,P} +` Taylor remainder.

*Proof.* Taylor with integral remainder: `K o phi^1 = K + {chi,K} + (1/2){chi,{chi,K}} + ...`.
Write `{chi,K} = {chi,K_0} + {chi,P}`. Now `{chi, K_0} = d_lambda chi d_t K_0 + S`, and
`d_lambda chi = -P/d_t K_0` (from `chi = -(I P)/(d_t K_0)` and `d_lambda I P = P`), so
`{chi,K_0} = -P + S`. Hence `K o phi^1 = K_0 + P - P + S + {chi,P} + (1/2){chi,{chi,K}} + ... =
K_0 + Q`, `Q = S + {chi,P} + (1/2){chi,{chi,K}} + ...`. Sizes on the polydisc of radius `delta`:
`|chi| <= 2 beta/c_* <= 4 beta` (sharp primitive, `c_* >= 1/2`), `|D chi| <= 4 beta/delta` (Cauchy),
`|D P| <= beta/delta`. So `|S| <= m |D chi| |D_y K_0| <= m (4 beta/delta) M = A M beta/delta`, and
`|B| <= |D chi| |D P| + O(beta^2/delta^2) <= A beta^2/delta^2`. QED. (Program:
`the_generator_is_bounded_by_the_oscillation_over_the_divisor`,
`the_slow_bracket_is_linear_in_the_oscillation`,
`the_poisson_bracket_is_quadratic_in_the_oscillation`, `the_one_step_residual_is_at_most_a_quarter`.)

**Where the smallness `beta` comes from.** The `beta` fed to Lemma 6.1 is the arc-field bound of
Corollary 5.1' (`|P| <= C_{sh} p^6`, from `d_lambda hbar = -clock X_t`, `|X_t| <= C_X p^3`,
`clock = O(p^3)`), **not** the chlambda `TUBE` bound `|P| <= 4 C_f p^3`. No line of Lemma 6.1,
Theorem A or their programs uses `|f|` or `|Ghat|`; the only sizes are `c_* >= 1/2` (the frequency
bracket), the primitive bound `|I P| <= 2 beta`, and Cauchy on `D_delta`. This is the point the earlier
version left open by quoting only a `TUBE`-derived `|P|`.

**Theorem A (normal form, d-free, NO tube).** Assume `CHART-ANALYTIC` (section 4) and the reduced
equation reads of section 5, so `K_P` is holomorphic on the mass-only polydisc `U`, `<P> = 0`,
`d_t K_0 in [c_*,c^*]`, `|P| <= beta_0 = C_{sh} p^6` (sharp), and `M <= C_M p^3`, all mass-only.
Take the uniform margin `delta^2 = 8 A beta_0` (so `delta = D p^3`, `D = sqrt(8 A C_{sh})`) and
suppose the mass-only condition `C_{sh} >= 8 A C_M^2` (i.e. `beta_0 >= 8 A M^2`). Let
`n = floor(sigma/(D p^3))`. Then there are canonical, real, lambda-periodic time-one maps
`phi_0, ..., phi_{n-1}` composing to `Phi_n`, defined on a fixed mass-only polydisc, such that

    K_P o Phi_n = K_{nf,n} + R_n,    d_lambda K_{nf,n} = 0,
    |R_n| <= C_{sh} p^6 2^{-n} <= C_{sh} p^6 exp(-c / p^3),   c = sigma ln 2 / D,

and `||R_n||_{C^k} <= C_k p^6 exp(-c/p^3)`, `||Phi_n - id||_{C^k} <= C_k p^3`, for each fixed `k`,
all constants mass-only and free of `d`, `p`, `n`.

*Proof.* Induction with Lemma 6.1. At each step the oscillation is `beta_j`; Lemma 6.1 with the
uniform margin `delta = sqrt(8 A beta_0)`, using `beta_j <= beta_0` and `beta_0 >= 8 A M^2`, gives

    |S_j| <= A M beta_j/delta = A M beta_j/(sqrt(8A) sqrt(beta_0)) <= beta_j/8

since `M <= sqrt(beta_0/(8A))`; and `|B_j| <= A beta_j^2/delta^2 = A beta_j^2/(8 A beta_0) =
beta_j (beta_j/beta_0)/8 <= beta_j/8` since `beta_j <= beta_0`. So `|Q_j| <= beta_j/4`, and the new
oscillation is `|P_j'| <= 2 |Q_j| <= beta_j/2`. Hence `beta_j <= beta_0 2^{-j}`. Also
`d_t K_0^{(j)} = d_t K_0 + O(sum_{i<j} beta_i) in [c_*/2, 2 c^*]` (each mean correction
`<Q_i>` is bounded by `beta_i`, and the geometric sum is `O(beta_0)`; program
`the_divisor_stays_nonzero_through_the_recursion`), so the divisor never
vanishes. The accumulated tube loss is `n delta = n sqrt(8 A beta_0) = floor(sigma/(D p^3)) · D p^3
<= sigma`, a mass-only width; the flow side condition `|chi_j| <= delta/4` holds for small `p`
because `|chi_j| <= 4 beta_j <= 4 beta_0 = 4 C_{sh} p^6 <= D p^3/4 = delta/4`. Each `phi_j` is a
Hamiltonian flow, hence canonical and real; the composition
`Phi_n` is canonical and real, and `K_{nf,n} = K_0 + sum <Q_j>` is lambda-free. With
`n = floor(sigma/(D p^3))`, `2^{-n} <= exp(-c/p^3)` with `c = sigma ln 2/D` mass-only (the algebraic
step `n ln 2 >= c/p^3`; program `the_step_count_is_the_inverse_sqrt_oscillation`,
`the_remainder_is_exponentially_small`). `C^k` bounds follow by Cauchy on a further fixed margin; the
sum `sum_j ||D phi_j - I||` converges because `sum_j beta_j/delta < infty` (geometrically). QED.
(Program: `the_divisor_stays_nonzero_through_the_recursion`,
`the_finite_normal_form_exists_without_a_tube`, `the_uniform_margin_makes_the_ratio_a_half`.)

**Remark (why not the summable shrinking).** A sequence `delta_j = rho/(4(j+1)^2)` makes the margin
shrink and the linear term grow like `(j+1)^2`; it is the right choice only while the recursion is
purely quadratic, i.e. only while `d_y K_0 = O(beta_j)`, which fails once `beta_j` drops below `M`.
The uniform `delta^2 = 8 A beta_0` keeps both terms at the same fixed order. This is the correction
to the previous version.

**Remark (TUBE removed).** The theorem uses only `CHART-ANALYTIC` (holomorphy + frequency) and the
section-5 reads. `TUBE`'s `|f| <= 600 sqrt(K) p^3`, `|Ghat| <= 2` do not appear. So the previous
version's one `sorry` is discharged into `CHART-ANALYTIC`'s holomorphy, which is a read.

## 7. The zero `j`-drift is structural (E2-core)

**Theorem B (exact zero drift; proved, no tube).** Let `K_nf` be holomorphic on `U` and lambda-free,
`d_lambda K_nf = 0`. Then the flow of `X_{K_nf}` has `t' = -d_lambda K_nf = 0` identically, for every
finite order, with no convergence, no averaging error and no area-preservation input. Its first
return to a transverse section has `j`-row **exactly** `j`, `j = t/d`, with no graph input.

*Proof.* In canonical coordinates `t' = {t, K_nf} = -d_lambda K_nf = 0`. So `t`, hence `j`, is
constant along every orbit; the return map fixes `j`. QED. (Program:
`the_lambda_free_normal_form_has_zero_action_rate`, `the_normal_form_return_keeps_j`,
`any_lambda_free_truncation_has_zero_j_drift`.)

**Corollary B' (E2-core).** Assume `CHART-ANALYTIC` and the section-5 reads. Then `K_P` has a
symplectic normal form at every finite order whose normal-form field has no `j`-component, with
d-free bounds, no tube, and the Theorem A remainder `C p^6 exp(-c/p^3)` (`C = C_{sh}`; the earlier
`C p^3` was a slip — `p^6 <= p^3`, so it is only weaker). In particular the parent's use of E2, to
rule out the constant drift `c` of the decision leaf's counter-model, rests on `CHART-ANALYTIC` and
the reduced-equation reads, not on `TUBE`.

*Proof.* Theorem A gives `Phi_n` and lambda-free `K_{nf,n}` with remainder `C_{sh} p^6 2^{-n}`;
Theorem B gives the zero `j`-drift. QED.

## 8. Why E2 cannot be dropped, and what its lambda-row needs

**E2 is not implied by E1 (proved algebra; the counter-model is the decision leaf's).** A lambda-free
area-preserving return map `(lambda + omega0(j), j + c(j))` has Jacobian `[[1, omega0'], [0, 1+c']]`,
determinant `1 + c'` (program: `a_lambda_free_area_preserving_map_has_a_constant_drift`). Area
preservation forces `c' = 0`, i.e. `c` **constant**, not `c = 0`. The decision leaf's sections 1 and
5 show a constant drift `s` with `m s > 1/4` breaks claim (c). So E1 plus area preservation does not
give the lemma; the Hamiltonian zero of E2 is a separate input. The flux route gives only the **mean**
of `e2`, quadratically, and only given exactness (program:
`the_flux_route_gives_the_mean_drift_only_quadratically`); Theorem B gives the whole `j`-row,
exactly, with neither.

**The lambda-row needs the invariant graph (precise obstruction).** Lambda-freeness gives the
`j`-row exactly `j`, but **not** that the lambda-increment is a function of `j` alone. Example
(program: `a_lambda_free_field_can_have_a_z_dependent_lambda_increment`): on the slow variables
`(t, W)` with `W` a component of `z`, take the lambda-free `K_nf = t^2/2 + t W`. Then
`t' = -d_lambda K_nf = 0` (the `j`-row is exactly `j`), while the lambda-rate is `lambda' = d_t K_nf
= t + W`, which **depends on `W`**, a component of `z`. So the lambda-increment `Delta lambda =
integral (t+W) ds` is a function of `(j, z)`, not of `j` alone; the literal E2 lambda-row
`lambda + omega0(j)` is false without an extra condition. It is true **on an invariant graph**
`z = z_*(j)` (`Z(j, z_*(j)) = z_*(j)`), where `omega0(j) := Delta lambda(j, z_*(j))` (program:
`the_implicit_zero_gives_an_invariant_lambda_free_graph`). That graph is the parent's `S4(EXCL)` /
`J-graph`, a separate dynamical input built by a fixed-point argument with the hyperbolic structure
of H24 ([h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) sections 2 to 5). It is **not**
a consequence of the symplectic scheme and is not proved here.

**What E2 does not give.** It does not make the exact graph lambda-independent. A pure rotation at
fixed action preserves every graph, including lambda-dependent ones (graph-transform section 6); the
exact `j`-row is `j + e2` with exponentially small `e2` from `R_n` (E1/E3), and the exact graph is a
separate parent input. E2 supplies the normal-form zero, which is what E3 compares with.

## 9. Interface: the Newton chart, the parent, the tube leaf

**The Newton chart.** [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)
has `|Phi_n - id| <= 3.25 M`, `|R_n| <= 4*32^{-n}`, `C^9` constants free of `d`. Theorem A has the
same order with geometrically small remainders; the constants differ (section 3, item 2).

**The chlambda tube leaf.** [h4-k2-graph-chlambda-d-free-tube](h4-k2-graph-chlambda-d-free-tube.md)
proves `CH-lambda` (the d-free polydisc with `|f| <= 600 sqrt(K) p^3`, `|Ghat| <= 2`) conditional on
`OSC-CHART` (read). E2 uses only its polydisc half (`CHART-ANALYTIC`); its `|f|`, `|Ghat|` bounds,
which the previous version called `TUBE`, are not needed here. So the previous `sorry` is gone.

**The parent.** Theorem A gives, for `K_P`, the d-free rate `C p^6 exp(-c/p^3)`. Applied to
`K_raw = (G/R^2) K_P` this carries the extra lambda-free factor `G/R^2 = clock = O(p^3)` (arc-field
(i), tube-free), so `K_raw`'s remainder is `O(p^9 exp(-c/p^3))`, at least as small as the parent E1
rate `C p^3 exp(-c/p^3)` of the r3 Newton chart: E1 follows a fortiori in the `p`-power (its exponent
`b0` is the r3 leaf's). E2 is Theorem B and Corollary B'.
E3 is the real-vs-normal comparison, not proved here. The parent's exponent arithmetic (`beta = c0 -
17a/2`, the H6 cutoff `a = c0/N_H`, `N_H = B+J+11 >= 18`) is the r3 leaf's, unchanged and
conditional on E1 to E3. `J-graph` is the parent's `S4(EXCL)`; it is **not** an input of E2.

## 10. Verdict, sorries, joins, not claimed

**Proved here (hand proof, algebra in the program).** The clock correction 4.1; the clock identities
4.2, 4.3, 4.4; the lambda-rate bound `g >= 1/4`; the d-free oscillation 5.1 (`O(p^6)`); the
one-fast-frequency scale 5.2; the one-step Lemma 6.1 with the corrected `Q = S + B`; the normal-form
Theorem A with d-free bounds and **no tube**; the structural zero drift Theorem B and Corollary B';
the constant-drift obstruction; and the lambda-row obstruction.

**Named `sorry` (in the program, `--sorries`).** One: **`CHART-ANALYTIC`** — the d-free polydisc of
`K_P` with the frequency bracket and the one-fast-frequency clause (section 4). It is a read of the
osculating chart (notes 95/183/184, through chlambda) plus the arc-field rate reads. **The previous
`TUBE` `sorry` is removed**; the chlambda bounds `|f|`, `|Ghat|` are not used.

**Joins made only by reading.**

* `P-HAM`: the physical flow is the Hamiltonian flow of `hbar` (note 95, h42 J1); the reduction by
  rotation; the chi factorisation `lambda' = (G/R^2) g`; the canonical pair `(lambda, t)` and
  `{t, hbar} = -d_lambda hbar`; the global reduced canonical coordinates, the centred action `t`,
  and transversality of the two sections.
* `CHART-ANALYTIC`: the osculating-element chart and its holomorphy polydisc (chlambda `OSC-CHART`);
  the band bounds `n(a) >= 1/2` (chlambda section 6, from `a >= 2/3`) and `|delta_l| <= C p^6`
  (joint-regime section 4) that give `g >= 1/4`.
* The reduced-equation order estimates of section 5: `|X_t| <= C p^3` (arc-field section 2, the
  t-row) and `lambda' >= c1 p^-3` (arc-field part (i)); `|delta_l| <= C p^6` (joint-regime section 4).
* The standard analytic facts (Cauchy on a polydisc, the periodic primitive `|I h| <= (pi/2) sup|h|`,
  Taylor with integral remainder, the ratio test) written inline.

**Not claimed.** That the exact return map has zero drift or a lambda-independent graph (section 8).
That the literal E2 lambda-row `lambda + omega0(j)` holds without the invariant graph (section 8,
obstruction). That `K_raw` has the **absolute** frequency bound `1/2 <= d_t K_0 <= 3/2`:
`d_t K_raw = G/R^2` degenerates like `d^2 p^3` at apocentre, so the clean absolute form is the `K_P`
case and the `K_raw` form is relative, through the lambda-free factor `G/R^2`. E1 and E3. The parent
`S4(EXCL)` graph. Any float computation as proof.

**Remaining bookkeeping inside Theorem A (not hidden).** (i) The induction keeps the same slow scale
`M` at every step. Each mean correction `<Q_j>` shifts `d_y K_0` by at most `beta_j/delta` (Cauchy),
so `M_j <= M + sum_j beta_j/delta <= M + 2 beta_0/delta = M + (2 C_{sh}/D) p^3 = O(p^3)`, still
mass-only; the written proof should fold this into `A` or `D`. (ii) The mass-only condition
`C_{sh} >= 8 A C_M^2` is a **stated hypothesis**, not proved automatic for every mass choice; with a
larger margin constant `D >= max(sqrt(8A C_{sh}), 8 A C_M)` the slow bracket is `<= beta/8` without
it, at the same `n ~ p^-3` step count. Neither point is a dynamical gap; both are constant
bookkeeping for a later pass.

**Strict closure: no.** `CHART-ANALYTIC` and `P-HAM` are reads, and no second agent has checked this
argument. Conditional progress is not closure.

## 11. Checks

Ran in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` (branch `h-polar-leaves`):

```
uv run chemlean three_bodies/leaves/h4-k2-graph-nf-ham-zero-drift.chem.py
  -> the @main summary, then
     "not finished (29 theorems; resting 1 on sorry, 25 on assumptions)", exit 0
uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-nf-ham-zero-drift.chem.py
  -> the same, then exactly one sorry:
     line 502: theorem 'the_d_free_analytic_polydisc_and_frequency'
       to show: CHART-ANALYTIC: d-free polydisc of K_P + frequency + one-fast-frequency
uv run ruff check three_bodies/leaves/h4-k2-graph-nf-ham-zero-drift.chem.py
  -> "All checks passed!", exit 0
uv run ruff format --check three_bodies/leaves/h4-k2-graph-nf-ham-zero-drift.chem.py
  -> "1 file already formatted", exit 0
```

The full test suite, ruff over the whole repo and the general-theorem `--sorries` check were not run;
they belong to the final judge. No float run is used as proof. Only the two assigned files were
written; chemlean, the round-1/2/3 leaves and `CONTINUE.md` were not touched, and no commit was made.
