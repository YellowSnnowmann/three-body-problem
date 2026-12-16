# H4 K1: the invariant kernel is true, and it *retains* the v-coefficient — no rescue of S4a

Lemma `h4-k1-data-invariant-kernel`. Kind: new-math, with a repaired structural
refutation and a decisive computation. Program:
[h4-k1-data-invariant-kernel.totum.py](h4-k1-data-invariant-kernel.totum.py).

**Status: the literal lemma is proved; the rescue it was meant to supply is refuted and the
branch is decided. The previous pass's central theorem was FALSE and is repaired here.**
The literal lemma (section 2) is true and correctly proved. The rescue — that the invariant
kernel restores the two powers of `p` the contract chart lost — is refuted, and the branch is
decided against Strategy A. But the previous pass argued the refutation through a false claim:
that the leading `v`-row coefficient is an *outer* (fast mode 0) function. It is not; for the
actual generator the coefficient carries the resonant fast mode 2. This pass keeps the true
conclusion, removes the false theorem, and states the precise obstruction correctly. A repair
round then fixed two cosmetic defects and one read: the `chi` sign now matches the source
(`{H0, chi F} = -(F - A F)`), the `O(p^9)` remainder is justified from the even-power multipole
expansion (the `v`-row remainder is stated honestly as `O(p^6)`), and the outer-bracket identity
cart-s4a (5) is derived at the model point rather than read.

What is new here, beyond the previous pass:

1. **The correct valuation law (section 4).** `{v,F}_p = (dv/dLambda){Lambda,F}_p` exactly,
   with `dv/dLambda = A'(Lambda) p^-3 + B'(Lambda) p^-1` and `A'(Lambda) != 0`. The leading
   coefficient of the `v`-row is the single product `A'(Lambda) c_m`, where `c_m` is the
   leading coefficient of the `Lambda`-row. It is **nonzero iff `c_m != 0`**, and it carries
   the fast mode of `c_m`, **not** necessarily mode 0. The previous "outer" claim is dropped.

2. **The precise obstruction as a two-case dichotomy (section 5), exact.** The `v`-row factors
   through the invariant `Lambda`, so its leading coefficient is the product of an *invariant*
   factor `A'(Lambda)` and the `Lambda`-row coefficient. Either (i) the `Lambda`-row coefficient
   is a function of `(K,Lambda)` alone (fast mode 0) — then the lemma says it is a fixed point of
   the fast average, i.e. **retained**, refuting the rescue's claimed mechanism; or (ii) it carries
   a nonzero fast mode `k != 0` — then (the actual case) its mode-`k` part is **unchanged by the
   only normal-form freedom** (adding a fast-invariant generator), so no admissible choice of
   generators removes it. The rescue cannot live in either branch.

3. **The actual order-six generator from the raw interaction (section 6).** The quadrupole of
   `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]` is derived by exact expansion, and
   its rotation derivative is computed at a rational arc point: the leading `Lambda`-row
   coefficient is the resonant fast mode 2 with nonzero `p^7` amplitude, so the `v`-row is `p^4`,
   not `p^6`. Hence the contract's `C p^6 d^-9` and `C_n d^-9 p^(n-3)` are false.

No claim is weakened, no bound widened, no case dropped. The false theorem of the previous pass
is named false and replaced. The second sentence of the lemma (`G_s`, `Z_s` have no invariant
summand) is true and is **not** what the rescue needs (section 7).

## 0. Sources, and whether they were read

* [h21-equivariant-normal-form](h21-equivariant-normal-form.md), sections 1 to 3, **read in
  full.** The scheme `E_s = H0 + rho B - Psibar + M_s + Z_s` with `A M_s = M_s`, `A Z_s = 0`,
  `Z_6 = -(Psi - Psibar)`, `G_s = chi Z_s`, the weights `s = 6, 7, ...`, the displacement counts,
  and J5 (the parameter `p` is a Casimir for invariant functions). This is the identification read
  in section 6 (join J5 / sorry `NF-IDENTIFICATION`).
* [r2-g1-h21-induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md), section 1,
  **read.** The data D1 to D4: the interaction `Psi = p^6 psi` holomorphic and bounded, the outer
  term `rho B = p^2 rho J'`, the scaled bracket `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`, and the
  circle action `g_t` of `H0` with frequency `omega = I^-3` bounded away from zero.
* [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md), sections 1 and 2, **read in full.**
  `g_t` is the flow of `X_I = w^3 (u, -q/r^3)`, the Kepler flow of `H0 = -1/(2I^2)` on `(q,u)`,
  `2 pi`-periodic on the tube, independent of the outer variables. This is the fast flow whose
  invariants are the `ker{H0,.}`.
* [r3-k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md), section 3,
  **read in full.** Lemmas P and M: the primitive `chi F = I^3 (2 pi)^-1 int (s-pi) F o g_s ds`
  and the fact that `A` averages over a compact group, so `A^2 = A`.
* [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md) and
  [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md), **read in full.** The contract chart, the exact
  Laurent form of `v`, the `v`-row scaling, the quadrupole, and the outer-bracket identity
  `{Lambda, W}_out = W_beta` at an apsis (cart-s4a (5)). The arc point at which the leading
  coefficient is nonzero. The outer-bracket identity is no longer taken as a read: section 6(d)
  derives it at the rational model point from the standard outer bracket, and the program checks
  the gradient `grad_V Lambda = -e_beta` exactly.
* [h4-k1-data-v-displacement-p6](h4-k1-data-v-displacement-p6.md) and
  [h4-k1-data-no-weaker-theorem](h4-k1-data-no-weaker-theorem.md), **read in full.** The sibling
  passes that reach the same `p^4` / `p^(n-5)` verdict by the resonance route. They agree on every
  exponent and on the non-removability of the resonant coefficient; their read inputs are shared.
* [h4-k1-data-v-laurent-firstintegral](h4-k1-data-v-laurent-firstintegral.md) and
  [h4-k1-data-v-row-cancel](h4-k1-data-v-row-cancel.md), **read in full.** The exact Laurent form
  of `v`, and the fact that an invariant is a fixed point of `A` (re-derived here).
* Note 183, sections 1 and 2, **read.** `p = rho sqrt(K)/|L|`, `Lambda = pH`, `C = (|L|^2-1-rho^2
  H^2)/(2 rho H)`, `v = (C - sigma p)/p^2`, the units `alpha+beta=1`, `nu=alpha beta`,
  `lambda=gamma/nu`, `K = 1+gamma`, `rho = gamma/(K nu)`.

No outside paper is used. No float run is used; the program is exact rational arithmetic with a
fast-angle Fourier mode label. Textbook facts named and not looked up: Fourier averaging over a
compact group is a projection; Leibniz's rule for Poisson brackets.

## 1. Setting

On the fixed family, `|L| = rho sqrt(K)/p` is constant, so `p` is frozen (h21 J5). The fast flow
`g_t` is the Kepler flow of `H0 = -1/(2 I^2)` on the inner Cartesian variables `(q,u)`,
`2 pi`-periodic, frequency `omega = I^-3` bounded away from zero on the tube (D4); it acts on
`(q,u)` only and fixes the scaled outer variables `(Y', V')`. `K = 1+gamma` is a mass constant,
and `Lambda = p H = |Y' x V'| > 0` on the arc. The circle mean `A`, the primitive `chi`, and the
normal form are

    A F = (1/2 pi) integral_0^(2 pi) F o g_t dt,
    chi F solves {H0, chi F} = -(F - A F),   A F = 0 => A(chi F) = 0,
    E_s = H0 + rho B - Psibar + M_s + Z_s,   A M_s = M_s,   A Z_s = 0,   G_s = chi Z_s.

Every function below splits by its fast-angle Fourier modes: `A F` is the mode-0 part, `F - A F`
the oscillatory part. A function of `(K, Lambda)` alone, and more generally any `g_t`-invariant
function, is mode-0. `v` and its derivative are, with `H = Lambda/p`,

    v = A(Lambda) p^-3 + B(Lambda) p^-1,   A(Lambda) = rho(K-Lambda^2)/(2 Lambda),
    dv/dLambda = A'(Lambda) p^-3 + B'(Lambda) p^-1,
    A'(Lambda) = -rho(K+Lambda^2)/(2 Lambda^2) < 0,   B'(Lambda) = 1/(2 rho Lambda^2).     (1.1)

(The coefficient functions `A(Lambda)`, `B(Lambda)` and derivatives `A'`, `B'` are unrelated to the
average operator `A`, as in the sibling leaves: `A F` applies the operator, `A(Lambda)` is a
function of the single variable `Lambda`.)

## 2. The literal lemma, proved

**Claim 1.** For any function `F = F(K, Lambda)` of the two first integrals, `A F = F` and
`chi(F - A F) = 0`; equivalently `F` lies in `ker{H0,.}` with zero oscillatory part.

*Proof.* `{H0, K} = 0` (`K` a constant), and `{H0, Lambda} = 0` because `g_t` acts on the inner
variables only and fixes `Y', V'` (J2); so `Lambda`, and hence `F`, is `g_t`-invariant. A
`g_t`-invariant function is fixed by the average over the compact group `g_t`: `F o g_t = F`, so
`A F = F`, `F - A F = 0`, `chi(F - A F) = 0`. QED.

**Claim 2.** `G_s = chi Z_s` and `Z_s` contain no `g_t`-invariant summand, in particular none
that is a function of `(K, Lambda)` alone.

*Proof.* By the normal-form invariant, `A Z_s = 0`, so `Z_s` has no mode-0 (invariant) part at
all. And `A G_s = A chi Z_s = 0`, so `G_s` has none either. A function of `(K, Lambda)` alone is
mode-0 (Claim 1), so it cannot occur. QED.

Both claims are exact and use only the normal-form construction and the projection property of
`A`. The program checks the mode algebra exactly: a mode-0 object is fixed by `A` and has zero
primitive; `chi` swaps `cos`/`sin` at each nonzero frequency and kills only mode 0.

## 3. The averaging is a projection; the kernel is the *retained* part

Let `P = Fix A = {F : A F = F}` (the mode-0 functions) and `Q = ker A` (the zero-mean,
oscillatory functions).

**Theorem A (projection).** `A(A F) = A F` for all `F`; `P = ker{H0,.}` is its range and
`Q = im{H0,.}` its kernel; `P (+) Q` is the whole space and `P cap Q = {0}`. The normal-form step
at order `s` removes `Z_s in Q` through the near-identity map `Phi_{G_s}`, `G_s = chi Z_s in Q`,
and retains `M_s in P`.

*Proof.* Averaging over the compact group `g_t` is a projection whose range is the invariant
functions and whose kernel is the zero-mean functions: `P (+) Q` is the mode decomposition. A
function is `g_t`-invariant iff `{H0, F} = 0`, so `P = ker{H0,.}`. Since `{H0, e^{iks}} = ik omega
e^{iks}` with `omega = I^-3 != 0` on the tube, `{H0,.} : F -> {H0,F}` maps mode `k` to mode `k`
and kills mode `0`; its image is exactly the zero-mean functions, and it is invertible there with
inverse `chi` (this is the homological equation `{H0, G} = -Z`, solvable for `G` iff `A Z = 0`).
Hence `im{H0,.} = Q`, `chi F = 0` for `F in P`, and `chi` is injective on `Q`. The step
`E_{s+1} = E_s o Phi_{G_s}` cancels `Z_s` because `{H0, G_s} = -Z_s`. QED.

So the normal-form inference "a mode-0 summand survives" is sound: the operator that removes
`Z_s` acts on `Q`, and `P cap Q = {0}`. **Terminology matters:** invariance is the condition for a
term to be *retained*, never for it to be *removed*. The previous pass's slogan ("the killed
invariant monomial") is the reverse of this.

## 4. The exact `v`-row, and the corrected valuation law

`v` is a function of `Lambda` alone on the family (1.1), and all generators and remainders are
rotation invariant (h21), so the frozen-`p` bracket satisfies the exact chain rule

    {v, F}_p = (dv/dLambda) {Lambda, F}_p.                                              (4.1)

**Theorem B (valuation law, mode-agnostic).** Fix a fast mode `(kind,k)` and let the mode-`(kind,k)`
part of `{Lambda,F}_p` be `R(p) = c_m p^m + c_(m+1) p^(m+1) + ...` with `c_m` not the zero
function. Then the mode-`(kind,k)` part of `{v,F}_p` has valuation **exactly** `m - 3`, with
leading coefficient `A'(Lambda) c_m`, which is **not the zero function** and carries the same fast
mode `(kind,k)`.

*Proof.* `dv/dLambda` in (1.1) is mode-0 (a function of `Lambda` alone), so multiplication by it
acts fast-mode-wise: mode `(kind,k)` of `{v,F}_p` is `(dv/dLambda) R(p)`. The lowest power is
`A'(Lambda) c_m p^(m-3)`; `A'` never vanishes (`A' < 0` everywhere on the arc), and `c_m` is not
the zero function, so `A'(Lambda) c_m` is not the zero function. No other term contributes at
order `m - 3`, so there is no cancellation. QED.

For a weight-`s` generator `{Lambda, G_s}_p = O(p^(s+1))` (join J3), so on the generic branch
`val = s+1` and the `v`-row is `O(p^(s-2))`. For `s = 6` the `v`-row is `p^4`. **Correction of the
previous pass.** Theorem B does **not** say the leading coefficient is an outer (mode-0) function.
It says it carries the fast mode of `c_m`; the mode-0 case is only the special case `k = 0`. The
previous pass assumed `c_m` outer and concluded `A'(Lambda) c_m` outer; that conclusion is false
whenever `c_m` has a nonzero fast mode, which is what the actual generator has (section 6).

**Corollary.** `A'(Lambda)` is mode-0, so it creates no fast mode: the `v`-row coefficient is
mode-0 **iff** the `Lambda`-row coefficient is; and since `A'(Lambda)` is itself a function of
`(K, Lambda)` alone (never zero), the `v`-row coefficient is a function of `(K, Lambda)` alone
**iff** the `Lambda`-row coefficient is. In particular the rescue's premise — "the offending
coefficient of `v` is a function of `(K,Lambda)` alone" — holds exactly when the `Lambda`-row
coefficient is such a function, and not otherwise.

## 5. The precise obstruction: a two-case dichotomy

The rescue (Strategy A) asserts two extra powers of `p`, i.e. that the leading `Lambda`-row
coefficient `c_m` vanishes (and the next one too). By Theorem B the leading `v`-row coefficient is
`A'(Lambda) c_m`. Since `A'(Lambda) != 0`, this coefficient vanishes iff `c_m = 0`, and for no
weaker reason. The obstruction is a statement about the chart, independent of which generator is
actual:

**Theorem C (dichotomy).** Let `G_6` be the weight-six generator and let `c_m` be the leading
coefficient of `{Lambda, G_6}_p`.

* (I) **`c_m` is fast-invariant** (mode 0; the rescue's premise being the special case that `c_m`
  is a function of `(K, Lambda)` alone). Then `c_m` is a fixed point of `A` — **retained**, not
  removed by the fast averaging — so the rescue's named mechanism is refuted outright. It is not
  removable by the gauge either: if `c_m` is a function of `(K, Lambda)` alone it is invariant
  under the outer rotation generated by `Lambda`, so `A'(Lambda) c_m` is too; but
  `{Lambda, .}_p = (p/rho){Lambda, .}_out` is the outer angular derivative `(p/rho) d/d theta`
  (join J4), whose output has zero mean over the single-valued outer angle `theta`; a nonzero
  `theta`-independent function has nonzero mean, so it is not such an output.
* (II) **`c_m` has a nonzero fast mode `k != 0`.** Then `{Lambda, G_6}` also carries mode `k`.
  The only freedom in the normal-form construction is to replace `G_6` by `G_6 + g` with `g` a
  `g_t`-invariant (mode-0) function. Since `{Lambda, .}_p = (p/rho){Lambda, .}_out` and
  `{Lambda, .}_out` differentiates only the outer variables, `{Lambda, g}_p` is mode-0 for mode-0
  `g`. Hence the mode-`k` part of `{Lambda, G_6 + g}_p` equals that of `{Lambda, G_6}_p`, and,
  `dv/dLambda` being mode-0, the mode-`k` part of the `v`-row is unchanged. **No admissible
  choice of generators removes it**, and by Theorem B that mode-`k` coefficient is
  `A'(Lambda) c_k`, the zero function only if `c_k` is.

*Proof.* (I) is Theorem A and Claim 1 for the retention; the gauge part is the angular-derivative
identity of join J4 and the fact that a single-valued function has zero outer-angle mean of its
derivative. (II): the homological equation fixes `G_6 = chi Z_6` only up to `ker{H0,.} = P`
(h21 section 3, join J4); every admissible generator is `G_6 + g` with `A g = g`, i.e. `g`
mode-0. The fast-mode computation is the paragraph above. QED.

**The rescue cannot live in either branch.** In (I) the coefficient is a nonzero fixed point of
the fast average and lies outside the image of the gauge; in (II) it is a resonant
(gauge-invariant) nonzero coefficient. A fast mode is either 0 or nonzero, so there is no third
case and no parity fluke helps. The previous pass tried to reach this through the false claim that
the coefficient is mode-0; the correct and decisive statement is (II), and it needs no mode-0
hypothesis. For the actual system (section 6) it is (II).

## 6. The actual order-six generator: the quadrupole, derived

This section decides the branch. The interaction of
[h41-section-chart-uniform](h41-section-chart-uniform.md) section 3, in the units of note 183
(floor one, inner pair mass one), is

    Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R],   R = |Y|,
    alpha + beta = 1,   nu = alpha beta,   lambda = gamma/nu.                            (6.1)

**(a) The second-order expansion.** For a fixed vector `Y`, `R^2 = Y.Y`,

    1/|Y + x| = 1/R - (Y.x)/R^3 + (3(Y.x)^2 - R^2 (x.x))/(2 R^5) + O(|x|^3).             (6.2)

*Proof.* `|Y+x|^{-1} = R^{-1}(1+s)^{-1/2}` with `s = (2 Y.x + x.x)/R^2`, and
`(1+s)^{-1/2} = 1 - s/2 + 3 s^2/8 + O(s^3)`; multiplying by `R` clears the half-power. QED. The
program checks (6.2) exactly (binomial series against the closed form) at three exact vectors `Y`,
two with all components nonzero.

**(b) The quadrupole.** Apply (6.2) to `1/|Y + beta q|` (`x = beta q`) and `1/|Y - alpha q|`
(`x = -alpha q`), times `alpha`, `beta`. The constants give `alpha+beta-1 = 0`; the linear terms
`-alpha beta (Y.q)/R^3 + beta alpha (Y.q)/R^3 = 0` cancel; the quadratic terms give

    Psi = (alpha beta^2 + beta alpha^2)(3(q.Y)^2 - R^2 (q.q))/(2 R^5) + O(|q|^3)
        = gamma (3(q.Y)^2 - R^2 (q.q))/(2 R^5) + O(|q|^3),                               (6.3)

since `alpha beta^2 + beta alpha^2 = nu` and `lambda nu = gamma`. Each step is checked exactly.

**(c) Scaling.** With `Y = Y'/p^2`, `R = |Y'|/p^2`, `q.Y = (q.Y')/p^2`, the `p`-power of the
quadratic part is `(-4) - (-10) = 6` and the `|Y'|`-power is `-5 + 2 = -3`. So the weight-six
interaction is

    psi_6 = gamma/(2|Y'|^3) (3(N.q)^2 - q.q),   N = Y'/|Y'|.                              (6.4)

`Z_6 = -(Psi - A Psi)`, so its leading term is `-p^6 psi~_6`, `psi~_6 = psi_6 - A psi_6`. This is
the quadrupole of [cart-s4a](h4-k1-data-cart-s4a.md) section 3, **derived** here rather than read.

**(d) The `Lambda`-row is resonant mode 2.** `Lambda` is outer, so `{Lambda, .}_p =
(p/rho){Lambda, .}_out` and, at the apsis model point, `{Lambda, W}_out = W_beta`. With
`F = G = W(Y')` inserted in the standard outer bracket
`{F,G}_out = sum_i (F_{Y_i} G_{V_i} - F_{V_i} G_{Y_i})`, this is `{Lambda, W}_out =
-(grad_V Lambda).(grad_Y W)`. Direct differentiation of `Lambda^2 = |Y'|^2|V'|^2 -
(Y'.V')^2` gives `grad_V Lambda = (|Y'|^2 V' - (Y'.V')Y')/Lambda`; at the model point
`|Y'| = |V'| = 1`, `Y'.V' = 0`, `V' = -e_beta`, so `grad_V Lambda = -e_beta` and
`{Lambda, W}_out = e_beta.(grad_Y W) = W_beta` for every `C^1` outer `W` by the chain rule.
This is cart-s4a (5), **derived** here rather than read; the program verifies
`grad_V Lambda = -e_beta` in exact rationals at the 3-4-5 point and checks the coordinate
functions `W = Y'_i`, which span `grad_Y W`. Hence

    {Lambda, Z_6}_p = -(p/rho) p^6 osc(d psi_6/d beta) + O(p^9).                          (6.5)

The remainder is `O(p^9)`, not assumed: `Y = Y'/p^2` and `R = |Y'|/p^2` make the multipole
expansion of `Psi` in even powers `p^6 psi_6 + p^8 psi_8 + O(p^10)` (the cubic term
`(q.Y)^3/R^7` carries `p^-6 / p^-14 = p^8`), so `Z_6 = -p^6 psi~_6 + O(p^8)`, and the
bracket factor `p/rho` lifts the next term to `p^9`; the program checks the `p^8` power
exactly. (If the octupole vanishes the remainder is only smaller, so `O(p^9)` still holds.)

Take the circular inner orbit `q(s) = (cos s, sin s, 0)`, the outer direction `N = (cos beta, 0,
sin beta)`, `|Y'| = 1`, `gamma = 1`, `rho = 1`. Then `psi_6 = (1/2)(3 cos^2 beta cos^2 s - 1)`,
its mean is `3 cos^2 beta/4 - 1/2`, and

    psi~_6 = C(Y') cos(2s),   C(Y') = 3 cos^2(beta)/4,   C_beta = -(3/2) cos beta sin beta.

This is a **pure fast mode 2** (`osc` commutes with `{Lambda, .}`). At the rational arc direction
`cos beta = 3/5`, `sin beta = 4/5`, `C_beta = -(3/2)(12/25) = -18/25 != 0`. So

    {Lambda, Z_6}_p = (18/25) p^7 cos(2s) + O(p^9),                                      (6.6)

fast mode 2, `p^7`, nonzero coefficient. **The leading `Lambda`-row coefficient is mode 2, not a
function of `(K, Lambda)` alone: the rescue's premise is false for the actual generator.**

**(e) The `v`-row.** By (4.1) and (6.6), multiplying the leading `p^7` term by
`dv/dLambda = A'(Lambda) p^-3 + B'(Lambda) p^-1`,

    {v, Z_6}_p = A'(Lambda)(18/25) p^4 cos(2s) + O(p^6),                                 (6.7)

fast mode 2, with leading `p^4` coefficient `A'(Lambda)(18/25)`. The remainder is `O(p^6)`,
not `O(p^8)`: the `p^6` coefficient receives both `B'(Lambda)(18/25)` from the displayed
term and `A'(Lambda)` times the octupole's `p^9` Lambda-row term, so only the `p^4`
coefficient is clean — and it is the one the bound rests on. At `K = Lambda = rho = 1`,
`A' = -1`, the leading coefficient is `-18/25`, nonzero (the program prints the leading-term
contribution `{4: -18/25, 6: 9/25}`). So the actual first remainder's `v`-row is `p^4`, not
`p^6`: **Strategy A fails, and the contract's `C p^6 d^-9` and `C_n d^-9 p^(n-3)` are false.**
The one rational arc point suffices because the contract bound is a supremum over a
neighbourhood of the arc. By Theorem C(II) this is not an artefact of the generator choice: the
mode-2 coefficient is gauge-invariant.

**Remark (which object).** Section 6(e) computes `{v, Z_6}_p`; the *generator* is `G_6 = chi Z_6`.
The primitive `chi` preserves every nonzero fast frequency and the `p`-valuation, so `{v,G_6}_p`
has the same mode-2, `p^4` leading coefficient (the sibling leaf carries the `sin(2s)`,
`-9/16` form of this at `A' = -3/2`). The branch decision does not depend on the naming.

## 7. What the previous pass got wrong, and what the lemma does not do

The previous pass stated: *"the leading `v`-row coefficient is `A'(Lambda) c_m`, an outer
function ... hence in `ker{H0,.}` ... the rescue needs it removed by `chi` ... `P cap Q = {0}`, so
the rescue holds iff `c_m = 0`."* The vanishing statement inside it — the leading `v`-row
coefficient vanishes iff `c_m = 0` — is right, but for the trivial reason that `A'(Lambda) != 0`
(Theorem B); the rescue actually needs `c_m` and the next coefficient both to vanish. The
*supporting* claim, that `A'(Lambda) c_m` is outer (mode 0), is **false** (section 6(d), (6.6)).
The program of that pass encoded the coefficient as
`{0: coef}` (mode 0) and the `Lambda`-row as a bare `p`-Laurent poly with no fast mode, so it
checked the abstract mode-0 claim and missed the actual mode-2 object. This pass keeps the fast
mode explicitly, and (II) of Theorem C replaces the wrong argument with the correct one.

Claim 2 of the lemma ("`G_s`, `Z_s` have no `(K, Lambda)`-function summand") is **true** but is
not a rescue: the `v`-row is `(dv/dLambda){Lambda,G_s}_p`, which vanishes iff `{Lambda,G_s} = 0`
(a function of `Lambda` alone), so Claim 2 certifies that the row is **nonzero**. It is the reason
the two powers are lost, not a mechanism that returns them. The correct reading of the whole
lemma: **the invariant, mode-0 content is retained at full size; the oscillatory content is
removed; the `v`-row mixes them through the fixed non-vanishing outer factor `dv/dLambda ~ p^-3`,
so its leading coefficient survives.**

## 8. Joins made only by reading

* **J1.** The contract's `v` is note 183's `v = (C - sigma p)/p^2` with `C = (|L|^2-1-rho^2
  H^2)/(2 rho H)` and `|L|` the family constant, so `p = rho sqrt(K)/|L|` is frozen (note 183
  section 1; the two S4a leaves).
* **J2.** `Lambda = pH = |Y' x V'|` is a first integral of the fast inner Kepler flow `g_t`
  (which fixes `Y', V'`), so every outer function is in `ker{H0,.}` (D4; note 183; saturated-tube
  sections 1 to 2).
* **J3.** The scaled bracket `{,}_p` has outer part with factor `p/rho` (D3), so a weight-`s`
  generator has `{Lambda, G_s}_p = O(p^(s+1))` (h21 section 3; cart-data-complete section 5).
* **J4.** `{Lambda, W}_out` is the outer angular derivative `d/d theta`; the apsis form
  `{Lambda, W}_out = W_beta` was cart-s4a section 3.1 (5), and is now **derived** at the model
  point in section 6(d) (exact gradient check) rather than read. What remains a read here is that
  `{Lambda, .}_out` differentiates only the outer variables and `osc` commutes with `{Lambda, .}`
  (h21 section 3). Used for two facts: the resonant mode 2 passes through `{Lambda, .}` unchanged,
  and a single-valued function has zero mean of its outer-angle derivative.
* **J5.** The H21 normal form: generators of weight `s = 6, 7, ...`, `Z_6 = -(Psi - A Psi)`,
  `G_s = chi Z_s` free only up to `ker{H0,.}`, `A` the circle mean of D4. Read from h21 section 3
  and D1 to D4 (h21; r2-g1-h21-induction-and-p-analyticity), not re-derived.

## 9. Named sorries

The program has exactly one `sorry`, a read of the shared framework, not created here:

* **NF-IDENTIFICATION** (join J5): the normal-form scheme, the weights, `Z_6 = -(Psi - A Psi)`,
  `G_s = chi Z_s`, and `A` the circle mean. Only section 6's reading of the *actual* normal form
  uses it; sections 2 to 5 (the structural obstruction) do not.

The former `OUTER-BRACKET-BETA` sorry is **resolved**: `{Lambda, W}_out = W_beta` is derived at
the model point in section 6(d) and checked exactly in the program
(`the_outer_bracket_at_the_model_point_is_the_beta_derivative`). Only the bracket scaling (D3)
and the sign convention of `chi` remain framework inputs.

## 10. Consequences for the parent

* **S4a is not closed.** The contract's `||Z_n||_{C^9} <= C_n d^-9 p^(n-3)` and
  `||Phi~_n - id||_{C^9} <= C p^6 d^-9` are **false**; the correct conditional exponents are
  `p^(n-5)` and `p^4` ([cart-s4a](h4-k1-data-cart-s4a.md)); the order shift is `n+5`, not `n+3`.
* **The branch is decided, correctly this time.** The actual order-six `Lambda`-row coefficient is
  the nonzero fast mode 2 at `p^7`, so the rescue's premise fails (section 6(d)) and no generator
  choice repairs it (Theorem C(II)). A future rescue must use a genuinely different chart: any
  chart that keeps `v = (C - sigma p)/p^2` retains the fixed outer factor `dv/dLambda ~ p^-3`.
* **The ledger.** `beta0 = beta0' = 9`, `beta1 = 0`, `b0 = 36` remain conditional arithmetic on
  the corrected exponents ([r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md)); the
  `d`-exponent is untouched by the `p`-defect.
* **G1, G2, H6, H7 stay open.** H6's weakest link (the `d`-uniform graph construction) is
  untouched.
* **Strict closure is not met:** the leaf carries one read `sorry` (NF-IDENTIFICATION) and joins
  J1 to J5, and no second agent has checked it. It is not a new rule of proof; it repairs an
  argument.

## 11. Checks

    uv run totum three_bodies/leaves/h4-k1-data-invariant-kernel.totum.py
    uv run totum --sorries three_bodies/leaves/h4-k1-data-invariant-kernel.totum.py
    uv run ruff check three_bodies/leaves/h4-k1-data-invariant-kernel.totum.py
    uv run ruff format --check three_bodies/leaves/h4-k1-data-invariant-kernel.totum.py

The first reports `not finished (24 theorems; resting 1 on sorry)` and prints

    literal lemma: a function of (K, Lambda) is fixed by A   (retained, not killed)
    A'(Lambda) is a function of (K, Lambda) alone and nonzero: it is retained
    {Lambda, Z_6}_p = {('c', 2): {7: Fraction(18, 25)}}   (mode 2, order p^7)
    {v, Z_6}_p      = {('c', 2): {4: Fraction(-18, 25), 6: Fraction(9, 25)}}   (leading-term contribution; leading p^4, not p^6)
    the invariant factor is retained; the resonant factor is not a (K, Lambda) function

The second lists exactly `NF-IDENTIFICATION` (join J5); the former `OUTER-BRACKET-BETA` is now
derived and checked, not a sorry. `ruff check` and `ruff format --check` pass. Exact rationals
only; no float run. Only this leaf's two owned files were written.
