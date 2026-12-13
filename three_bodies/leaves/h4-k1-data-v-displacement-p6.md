# H4 K1: the `p^6` v-displacement claim is false, and the `p^4` displacement is unremovable

Lemma `h4-k1-data-v-displacement-p6`. Program:
[h4-k1-data-v-displacement-p6.chem.py](h4-k1-data-v-displacement-p6.chem.py).

**Status: refuted, now as a precise obstruction.** The lemma claims the first nonzero
displacement of the contract action `v` under the near-identity map `Phi_n` is `O(p^6)`, because
the `p^4` quadrupole displacement "is a monomial in `(K, Lambda)` and is annihilated by the
invariance of invariant-kernel". Both the mechanism and the conclusion fail:

* **The mechanism is the averaging operation run backwards.** A Laurent coefficient of `v` that is
  a function of `(K, Lambda)` alone is *fast-invariant*, and fast-invariance is the condition for a
  term to be **retained** by the averaging, never the condition for it to be removed. The nonzero
  factor `A'(Lambda)` multiplies the resonant row; it does not kill it.
* **The displacement is `Theta(p^4)`, and this cannot be repaired.** The stronger point, proved
  here by the resonance route (and stated generally in
  [no-weaker-theorem](h4-k1-data-no-weaker-theorem.md)), is that the `p^4` displacement is
  **unremovable**: it lives in the resonant (fast mode `+-2`) part of `{Lambda, G_6}_p`, and the
  only freedom in the normal-form construction — adding a fast-invariant function to the generator
  — has a fast mode-`0` `Lambda`-row, so it cannot touch the resonant part. No admissible choice of
  the normal-form map gives `O(p^6)`.

Hence `||Phi~_n - id||_{C^9} <= C p^6 d^-9` is **false**. The honest order is `C p^4 d^-9`
(agreement with [cart-s4a](h4-k1-data-cart-s4a.md), [angle-s4a](h4-k1-data-angle-s4a.md),
[v-laurent-firstintegral](h4-k1-data-v-laurent-firstintegral.md)). The `d`-exponent `9` is a
separate Cauchy-loss power and is untouched.

This leaf is the specific-lemma refutation. Its relation to the sibling
[no-weaker-theorem](h4-k1-data-no-weaker-theorem.md), which already states the general dichotomy and
the no-repair facts, is stated plainly so nothing is double-counted:

1. It gives an **independent derivation route** to the same `p^4` verdict, through the averaging
   primitive `chi` and the **resonance** (fast mode `2`) of the seed's `Lambda`-row, rather than
   through the direct `Delta Lambda` computation. The two routes agree on every exponent.
2. It isolates the **two** read inputs the specific lemma actually needs, instead of the one broad
   `ACTUAL-NF-ORDER-SIX`.
3. It settles the lemma's own **success criterion** ("the leading `v`-coefficient … is exactly the
   killed invariant monomial") precisely: the criterion is met only vacuously, because invariance
   is the condition for *retention*.
4. It supplies the **sup-norm lower bound** `||Phi~_n - id|| >= c p^4`, the sharp failure of the
   claimed upper bound. The general "no repair inside the fixed chart" (reindexing, `beta0`, a
   rescaling of `v`, and the gauge freedom) is the sibling [no-weaker-theorem](h4-k1-data-no-weaker-theorem.md)
   sections 4 and 5; it is cited, not re-claimed here.

## 0. Sources, and whether they were read

Read directly for this leaf:

* [note 183](../notes/183-b-polar-torque.md), sections 1 and 2, **read.** The chart `L = s+rho h`,
  `p = rho sqrt(K)/|L|`, `Lambda = pH`, `C`, `v = (C-sigma p)/p^2`, the normal form
  `E = -1/(2I^2)+rho B-<Psi>+p^12 D+O(p^n)`, and the displacement statement
  "`O(p^6)` in the inner variables and `O(p^7)` in the scaled outer variables".
* [note 95](../notes/95-b-forced-pair.md), section 1, **read.** The interaction
  `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`, with the symbols `nu, gamma, K, rho`.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md), sections 1 to 3, **read.** The
  scheme `Z_6 = -(Psi - <Psi>)`, `G_s = chi(Z_s)`, `{H0, G_s} = -Z_s`, `A G_s = 0`, and that the
  generators are rotation invariant and defined only up to a fast-invariant (`ker{H0,.}`) function.
* [h4-k1-data-cart-data-complete](h4-k1-data-cart-data-complete.md), sections 5 and 6, **read.**
  The exact scaled bracket `{F,G}_p = {F,G}_in + (p/rho){F,G}_out` (5.4), derived there.
* [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md), **read in full.** Its section 3 counterexample
  `psi_6 = gamma(3(N.q)^2-q.q)/(2|Y'|^3)`, its eq (5) `{Lambda, W}_out = W_beta`, and the point
  `beta = pi/4`.
* [h4-k1-data-v-laurent-firstintegral](h4-k1-data-v-laurent-firstintegral.md), **read in full.**
  The sibling that derives the quadrupole shape from note 95 and reaches the same `p^4` verdict.
* [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md), **read in full.** Defines the exact obligation
  `S4a-RESCUE` and gives the abstract saturating countermodel `F_a`.
* [r2-g1-h22-r1-displacement-vs-statement](r2-g1-h22-r1-displacement-vs-statement.md), **read in
  full.** Its `f0` and its `|f0| >= sqrt(41/59)` lower bound, the mean-square nonvanishing.
* [r2-g1-h21-induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md), sections 0 to
  3, **read.** The normal-form order counts and the `O(|p|^s)` inner / `O(|p|^(s+1))` outer
  displacement step.
* H-README, H-ROUND2, H-ROUND3 and [LEAF_B.md](../../LEAF_B.md) sections H/H6/H7, **read** for the
  G1/G2 ledger and the place of S4a in the parent.

No outside paper is used. No float run is used; the program is exact rational arithmetic.
Textbook facts used by name and not looked up: the chain rule for Poisson brackets, Fourier
averaging, and the integral `(2 pi)^-1 int_0^(2pi) (t-pi) cos(2(s+t)) dt = sin(2s)/2`.

## 1. The exact chart and the two-power chain rule

Fix the masses and the fast family, so `|L| = rho sqrt(K)/p` is constant and `Lambda = pH > 0` on
the arc. Substituting `H = Lambda/p` in `C = (|L|^2-1-rho^2 H^2)/(2 rho H)`:

    C = rho (K-Lambda^2)/(2 Lambda) p^-1 - p/(2 rho Lambda),
    v = (C - sigma p) p^-2
      = A(Lambda) p^-3 + B(Lambda) p^-1,                                 (1)
    A(Lambda) = rho (K-Lambda^2)/(2 Lambda),   B(Lambda) = -(1/(2 rho Lambda)+sigma).

The right derivative of the leading coefficient is

    A'(Lambda) = -rho (K+Lambda^2)/(2 Lambda^2) < 0                       (2)

for every `Lambda > 0`, `K > 0`, `rho > 0`, and it never vanishes (at the zero `Lambda^2 = K` of
`A` itself one has `A' = -rho`). Checked (`the_exact_laurent_form_holds…`,
`the_derivative_of_the_leading_coefficient_never_vanishes`).

The chart bracket is `{F,G}_p = {F,G}_in + (p/rho){F,G}_out` on the scaled outer variables (5.4 of
cart-data-complete; derived there, not read). Because `v` factors through `Lambda`, the chain rule
is an exact identity:

    {v, F}_p = (dv/dLambda) {Lambda, F}_p
             = (A'(Lambda) p^-3 + B'(Lambda) p^-1) {Lambda, F}_p.         (3)

So if the `Lambda`-row is `c p^(a+1)` with `c != 0`, then the first term of (3) is
`A'(Lambda) c p^(a-2)`, **two powers** below the weight `p^a`, and the leading factor
`A'(Lambda)` is a nonzero function of `Lambda` alone. Checked
(`the_chain_rule_loses_exactly_two_powers_of_p`): support `{a-2, a}`, coefficient `A'(Lambda)`.

## 2. The lemma's mechanism is backwards

The lemma's premise is true: the coefficients `A(Lambda)`, `B(Lambda)` of `v` are rational
functions of `Lambda` and the mass constants, with no fast-angle or outer-direction argument, so
they lie in `ker{H0,.}`, the fast flow's invariants. The lemma's *step* from that premise to
"annihilated" is the error.

Let `A` denote the fast average, projecting a function onto its zero Fourier mode. For `x` in
`ker{H0,.}` (a fast-invariant, mode `0`), `A x = x`: an invariant is a **fixed point** of the
average, i.e. it **survives**. A term is *killed* by averaging exactly when its zero mode is
absent. This is checked (`an_invariant_is_a_fixed_point_of_averaging_not_killed`): a mode-`0`
term is fixed and a mode-`2` term averages to zero. So "the coefficient is a function of
`(K,Lambda)`" is the condition for **retention**, the opposite of the lemma's claim.

The controlling factor of the displacement is `A'(Lambda)` of (2). It is a function of
`(K, Lambda)` alone — so in the lemma's limited sense the coefficient "is the invariant monomial"
— and it is **nonzero**. A nonzero invariant multiplying a nonzero resonant row is nonzero, not
zero. So the success criterion holds only in the vacuous sense that the invariant factor appears;
it does not give `O(p^6)` (`the_success_criterion_is_met_only_vacuously`).

## 3. The order-six generator's resonant row

By [h21](h21-equivariant-normal-form.md) section 3, the weight-six seed is
`Z_6 = -(Psi - <Psi>)`. Expanding note 95's interaction to second order in `q/R` (the dipole
cancels; derived in v-laurent-firstintegral section 5),

    psi_6 = gamma (3(N.q)^2-|q|^2)/(2|Y'|^3),     Z_6 = -p^6 psi~_6 + O(p^8),   (4)

where `psi~_6 = psi_6 - <psi_6>` is the oscillatory (zero fast-mean) part and the weight `p^6` is
the scaling `R = |Y'|/p^2`. On the circular inner orbit `q(s) = (cos s, sin s, 0)`,
`Y' = |Y'| N(beta)`,

    psi~_6 = C(Y') cos(2s),      C(Y') = 3 gamma cos^2(beta)/(4|Y'|^3).      (5)

Checked (`the_oscillatory_quadrupole_really_is_the_frequency_two_term`). The outer derivative of
the amplitude is

    {Lambda, C}_out = C_beta = -3 gamma sin(2 beta)/(4|Y'|^3),              (6)

nonzero at `beta = pi/4` (`|Y'|=1`): `C = 3/8`, `C_beta = -3/4`
(`the_outer_beta_derivative_…_is_nonzero`). Its source is the outer-bracket identity
`{Lambda, W}_out = W_beta` (cart-s4a (5), read; join `OUTER-BRACKET-BETA`).

Now `Lambda` is fast-invariant, so `{Lambda, .}_p` preserves fast modes and commutes with the
primitive. Two structural facts, both checked:

* **Mode preservation.** `chi` maps mode `k != 0` to mode `k` and kills only mode `0`
  (`chi_preserves_every_nonzero_fast_mode_and_kills_only_the_mean`).
* **The seed's `Lambda`-row is resonant.** From (4),(5),(6) and the bracket scaling,

      {Lambda, Z_6}_p = -p^6 {Lambda, psi~_6}_p + O(p^9)
                      = -p^6 (p/rho) C_beta cos(2s) + O(p^9)
                      = -(C_beta/rho) p^7 cos(2s) + O(p^9).                 (7)

  At `beta = pi/4` this is `(3/4) p^7 cos(2s)`: **fast mode `2`, order `p^7`, nonzero**
  (`the_order_six_lambda_row_…_at_p_seventh`).

Applying `chi` (which commutes with `{Lambda, .}_p`) gives the generator's `Lambda`-row

    {Lambda, G_6}_p = chi({Lambda, Z_6}_p) = (3/8) p^7 sin(2s) + O(p^9),     (8)

again fast mode `2`, order `p^7`. Then the chain rule (3):

    {v, G_6}_p = (dv/dLambda){Lambda, G_6}_p
               = A'(Lambda) p^-3 (3/8) p^7 sin(2s) + B'(Lambda) p^-1 (3/8) p^7 sin(2s) + O(p^9)
               = (A'(Lambda)(3/8)) p^4 sin(2s) + (B'(Lambda)(3/8)) p^6 sin(2s) + O(p^9)
               = (-9/16) p^4 sin(2s) + (3/16) p^6 sin(2s) + O(p^9)        (9)

at `A'(Lambda) = -3/2`, `B'(Lambda) = 1/2`. **The first nonzero displacement is `O(p^4)`, fast
mode `2`, with nonzero `p^4` coefficient** (`the_actual_v_displacement_is_p_to_the_fourth_not_p_to_the_sixth`).

## 4. The precise obstruction: the `p^4` displacement is unremovable

A numerical bound alone would leave open that a cleverer choice of the normal-form generators
avoids the `p^4`. It does not. The reason is a **resonance**, and this is where this leaf's
independent route lands; the general no-repair statement is the sibling
[no-weaker-theorem](h4-k1-data-no-weaker-theorem.md) section 5.4, and the mode-resolved form below
agrees with it.

The normal-form construction does not determine `G_6` uniquely. By [h21](h21-equivariant-normal-form.md)
section 3 the generator is `G_6 = chi(Z_6)` and the construction fixes it only up to the kernel of
`{H0, .}`: one may replace `G_6` by `G_6 + g` for **any** fast-invariant function `g` (a function
of the inner action `I` and the outer variables `Y', V'`). This is the full freedom; there is no
other.

**Claim.** For every admissible `g`, the fast mode-`2` part of the `v`-displacement of
`G_6 + g` equals that of `G_6`, and its first nonzero power is `p^4`.

Proof. Both `{Lambda, .}_p` and the product by a fast-invariant preserve fast modes, so
`{Lambda, g}_p` is a fast mode-`0` function. Therefore

    mode_2({Lambda, G_6 + g}_p) = mode_2({Lambda, G_6}_p) + mode_2({Lambda, g}_p)
                                = mode_2({Lambda, G_6}_p) + 0,

the mode-`2` part of `g`'s `Lambda`-row being zero because `g` has no fast mode `2`. Applying
`chi` (which preserves nonzero modes) and the chain rule (3) (whose factor `dv/dLambda` is fast
mode `0`, so it also preserves fast modes),

    mode_2({v, G_6 + g}_p) = (dv/dLambda) mode_2({Lambda, G_6}_p)
                           = (A'(Lambda)(3/8)) p^4 sin(2s) + O(p^6),       (10)

independent of `g`. This is nonzero since `A'(Lambda) != 0` and `3/8 != 0`. Checked
(`adding_a_fast_invariant_leaves_the_resonant_v_displacement_untouched`,
`the_resonant_coefficient_is_present_for_every_kernel_choice`) for several mode-`0` `g`
including constant, `p^2`, and `p^-1` coefficients. `square`

**Consequence 1 (no alternative generator).** No choice of the normal-form generators gives a
`p^6` displacement of `v`. The earlier leaf's hedge ("the only freedom is adding a function of
`Lambda`") understated the freedom (it is the whole kernel) and, as shown, the larger freedom still
cannot help: the obstruction is the *resonance* of the seed's `Lambda`-row, not a choice.

**Consequence 2 (later generators do not cancel).** The later seeds have weight `s >= 9`, so
`{v, G_s}_p = O(p^(s-2)) = O(p^7)` and higher. The Lie-commutator corrections begin at weight `12`,
i.e. `O(p^9)` or smaller in the `v`-displacement. So the composite displacement is
`{v, G_6}_p + O(p^7)`, whose mode-`2` part is still (10). The composite map therefore has a
mode-`2` `v`-displacement `= c p^4 sin(2s) + O(p^6)` with `c != 0`.

**Sup-norm lower bound.** The displacement field has the Fourier mode-`2` coefficient `c p^4` with
`|c| = 9/16` at the model point; the supremum over the inner phase is at least that amplitude, so
`||Phi~_n - id||_{C^0} >= c p^4 > C p^6 d^-9` for small `p` at fixed `d`. Hence the claimed
`p^6` bound is false, not merely unproven
(`the_p_six_bound_fails_on_the_resonant_mode`: `|Delta v|/p^6 = |c|/p^2` grows without bound).

**Remark (which "displacement").** The contract measures `||Phi~_n - id||_{C^9}`, a **sup** over
the fast phase, so the resonant mode `2` at order `p^4` is what it sees: the relevant order is
`p^4`, neither the claimed `p^6` nor the *fast-averaged* displacement, which is smaller (the
mode-`2` term has zero mean, so the mean displacement first appears at the second Lie order,
`O(p^10)`). The lemma's `p^6` is wrong on the sup reading; on the averaged reading it would be
wrong in the other direction. No choice of the reading makes it `p^6`.

## 5. Consequences for the parent

Carried through, as required:

* **S4a.** `||Z_n||_{C^9} <= C_n d^-9 p^(n-3)` and `||Phi~_n-id||_{C^9} <= C p^6 d^-9` are both
  **false** as written. The reduced-action rows lose two powers of `p` (§1), and the `p^4`
  near-identity displacement is unremovable (§4). `S4a-RESCUE` of [angle-s4a](h4-k1-data-angle-s4a.md)
  is **not** discharged; the corrected statements are `p^(n-5)` and `p^4` respectively.
* **`N1`.** The `p^6` displacement clause of `N1` does not hold; the honest displacement is `p^4`.
  This agrees with [h22-r1](r2-g1-h22-r1-displacement-vs-statement.md), whose own `b`-oscillation
  is `Theta(p^6)` in `b`, i.e. `Theta(p^4)` in `u = b/p^2`, the chart coordinate.
* **`beta0' = 9`, `b0 = 36`.** These are the exponents of `d` (the Cauchy loss on the polydisc of
  radius `~d`, cart-s4a section 5) and are **separate** from the `p`-exponents. This leaf refutes
  only the `p^6`, so the `d`-ledger arithmetic `b0 = beta0 + 27 beta1 + 27 = 36` is untouched as
  conditional arithmetic. But a statement of S4a that *bundles* the `p^6` displacement with
  `beta0' = 9` is unsupported in its `p`-part.
* **Node H.** Removed: a proposed rescue of S4a. Confirmed: the corrected `p`-orders `n-5` and
  `p^4`. H6, H7, G1, G2 remain open.

This leaf does not by itself settle G1, G2, H6 or H7; it removes a rescue and fixes the orders.

## 6. What a rescue would have to do

The obstruction is exactly: the weight-six seed's `Lambda`-row carries the resonant fast mode `2`
at order `p^7`. A rescue must do **one** of:

1. **Different reduced action chart.** Change the chart so that the two lost powers of `p` do not
   appear in the differentiated remainder. This is the second alternative in `S4a-RESCUE` of
   [angle-s4a](h4-k1-data-angle-s4a.md), a different statement, not established here. The rescue
   the task calls *Strategy A* (same chart, an invariance argument) is refuted, and the dichotomy
   "the contract's `p^6`/*Strategy A* holds **iff** the resonant row vanishes to two extra powers"
   is exact in [h4-k1-data-no-weaker-theorem](h4-k1-data-no-weaker-theorem.md); its
   *Strategy C* (`p^4` / `p^(n+5)`) is the correct statement.
2. **A two-order vanishing of the resonant row.** Show `{Lambda, Z_6}_p = O(p^9)` for the actual
   system. Section 3 shows `= (3/4) p^7 cos(2s) + O(p^9)`; the resonant part is nonzero, so this
   is **false** for the actual quadrupole.

Neither is available in the given chart. The correct repair is the reindex `n -> n+5` with the
near-identity order `p^4` (cart-s4a, reindex-n5), which does not change the `d`-ledger.

## 7. Named sorries and joins made only by reading

The program has exactly two `sorry`, both read inputs to the H21 framework:

* **`NF-ORDER-SIX-WEIGHT`.** That the order-six seed is `Z_6 = -p^6 psi~_6 + O(p^8)`, with
  `psi~_6` the oscillatory part of the note-95 quadrupole and `p^6` the weight from `R = |Y'|/p^2`,
  is inherited from the H21 normal form (note 183 section 1, [h21](h21-equivariant-normal-form.md)).
  The *shape* of `psi_6`, its zero-mean split (5), and the dipole cancellation are derived in
  [v-laurent-firstintegral](h4-k1-data-v-laurent-firstintegral.md) section 5; only the weight and
  the normal-form realization are read. The chain-rule algebra of sections 1 to 4 does not depend
  on the identification beyond the *fact* that the `Lambda`-row is mode `2` at order `p^7`.
* **`OUTER-BRACKET-BETA`.** That `{Lambda, W}_out = W_beta` for an outer function `W` at the model
  point (cart-s4a section 3.1 eq (5)). The bracket *scaling* `{F,G}_p = {F,G}_in + (p/rho){F,G}_out`
  is derived in cart-data-complete (5.4); the `beta`-derivative form is read. Only the nonvanishing
  of `{Lambda, C}_out` is used.

Joins made only by reading:

* **J1.** The contract's action `v` is note 183's `v = (C-sigma p)/p^2`, with `|L|` the family-fixed
  total spin so `p` is constant on the family. Read from note 183 section 2.
* **J2.** `Lambda = pH = |Y' x V'|` is invariant under the fast inner Kepler flow `g_t`, so
  `{H0, Lambda} = 0`. Read from note 183 and h21 section 3 (J1/J3). The inner Kepler flow acts on
  `(q,u)` and fixes the outer variables; the primitive and its mode structure are note 52 section 2
  read through h21 (W3).
* **J3.** The primitive convention `{H0, chi F} = +(F - A F)`, `chi(cos ks) = sin(ks)/(k omega)`,
  with `omega` the fast frequency, and that `chi` solves the homological equation. Read from h21
  section 3.
* **J4.** The freedom in `G_6` is exactly the kernel `ker{H0,.}`. Read from h21 section 3
  (`G_s = chi(Z_s)`, defined up to the primitive's kernel).
* **J5.** The parent consumes S4a through `W^9 eps`, `n = N+27`. Read from
  [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md).

No source is quoted without a named join, and nothing rests on a paper that was only seen quoted.
Both sorries are inherited framework inputs, shared with the sibling leaves; neither is created
by this leaf.

## 8. Checks

    uv run chemlean three_bodies/leaves/h4-k1-data-v-displacement-p6.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-v-displacement-p6.chem.py

The first reports `not finished (17 theorems; resting 2 on sorry)` and prints

    exact Laurent form: {-3: Fraction(1, 2), -1: Fraction(-1, 2)}
    {Lambda, Z_6}_p = {('c', 2): {7: Fraction(3, 4)}}  (mode 2, order p^7)
    {Lambda, G_6}_p = {('s', 2): {7: Fraction(3, 8)}}
    Delta v (mode 2) = {('s', 2): {4: Fraction(-9, 16), 6: Fraction(3, 16)}}
    the p^6 bound is false; the p^4 displacement is unremovable

The second lists exactly the two sorries above. The program checks, in exact rationals: the Laurent
form and support `{-3,-1}`; `A' < 0` everywhere; the `{a-2, a}` chain-rule support and its leading
coefficient; the quadrupole zero-mean split; `C_beta != 0` at the model point; that `chi` preserves
every nonzero fast mode and kills only the mean; that the seed's `Lambda`-row is mode `2` at order
`p^7` with coefficient `3/4`; that the `v`-displacement is mode `2`, support `{4,6}`, `p^4`
coefficient `-9/16`; that adding any fast-invariant leaves the mode-`2` displacement unchanged and
its `p^4` coefficient fixed; the divergence of `|Delta v|/p^6`; and that an invariant is fixed by
averaging while a zero-mean term is killed.
`uv run ruff check` and `uv run ruff format --check` both pass on the program. No float run is used,
and no file other than this leaf's two owned files was written.

## 9. Honest strict-closure status

This leaf is **not strictly closed**. The refutation is complete *conditional on the H21
normal-form framework*: the two named sorries (`NF-ORDER-SIX-WEIGHT`, `OUTER-BRACKET-BETA`) and the
joins J1 to J5 are inputs shared with the sibling k1/H21 leaves. In particular the *existence* of
the near-identity map `Phi_n` with the declared generators and order is not re-derived here; it is
the H21 construction. Given that framework, the failure of the `p^6` bound is proved exactly, and
the `p^4` displacement is shown unremovable. `strict_closed = true` would require the framework
itself to be closed, which it is not.
