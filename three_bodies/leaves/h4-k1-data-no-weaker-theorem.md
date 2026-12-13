# H4 K1: the two-power loss is intrinsic, and the contract's branch is decided

Lemma `h4-k1-data-no-weaker-theorem`. Kind: impossibility / dichotomy, **decided**. It serves
S4a of [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) and the
fleet's choice between Strategy A and Strategy C.
Program: [h4-k1-data-no-weaker-theorem.chem.py](h4-k1-data-no-weaker-theorem.chem.py).

**Status: proved-conditional; `strict_closed = false`.** The dichotomy is proved as an exact
equivalence, and the branch is **decided**: the two-power loss in the contract's reduced action
row `v` is intrinsic, no weaker or reindexed replacement removes it, **and Strategy A**
(the contract's `p^6` / `p^(n-3)`) **is false**. Hence Strategy C (the `p^4` / `p^(n+5)` one) is
the unique correct statement inside the fixed chart. The proof of the loss is exact algebra; the
decision of the branch rests on one named read input, `ACTUAL-NF-STRUCTURE` (that the order-six
part of the interaction is the actual H21 generator), taken from
[h21-equivariant-normal-form](h21-equivariant-normal-form.md) and the quadrupole of note 95
through [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md) and
[h4-k1-data-v-displacement-p6](h4-k1-data-v-displacement-p6.md). Nothing here weakens a claim;
the false statements are named false.

This leaf goes beyond the previous attack in three ways. (1) It fixes the logic of the decision:
the contract bounds a **sup over the arc**, so one arc point with a nonzero leading coefficient
already refutes the uniform `p^6` claim; no "global rescue" is required to be excluded. (2) It
adds the no-repair facts that a rescaling of `v` and the homological-equation freedom cannot
cancel the row. (3) It states the residual honestly: the only untested escape is a *different*
reduced-action chart, which is outside the lemma.

## 0. The lemma, precisely

Fix the masses. Use the family of note 183, so the total spin `|L|` is conserved and

    p = rho sqrt(K)/|L|,   Lambda = p H = |Y' x V'|,   H = |h| = Lambda/p,
    C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H),   v = (C - sigma p)/p^2.

Let `G_6, G_7, ...` be the H21 normal-form generators of
[h21-equivariant-normal-form](h21-equivariant-normal-form.md) (weight `s` means
`|G_s|, |G_s'| <= C p^s` on the tube), `Z_s` their remainders, and `Phi~_n` the composite of
their time-one maps. Write `{,}_p = {,}_in + (p/rho){,}_out` for the scaled bracket and
`val` for the least exponent of a Laurent series in `p`.

**Theorem (the loss is intrinsic; no repair).**

(1) `v = A(Lambda) p^-3 + B(Lambda) p^-1` with `A' = -rho(K+Lambda^2)/(2 Lambda^2) < 0` for
every `Lambda > 0`. Hence on the fixed-`|L|` family, for any perturbation (in particular every
generator below, which preserves `|L|`, J2) whose `Lambda`-row `{Lambda,F}_p` has leading
exponent `m` and nonzero coefficient `c_m`, the `v`-row has leading exponent **exactly** `m-3`
and leading coefficient `A'(Lambda) c_m != 0`; no cancellation is possible.

(2) A generator of weight `s` has `{Lambda,G_s}_p = O(p^(s+1))`, so its `v`-row is
`O(p^(s-2))`, generically exactly `p^(s-2)`. The contract's `O(p^s)` would need
`{Lambda,G_s}_p = O(p^(s+3))` (two extra powers): that is Strategy A.

(3) No repair inside the fixed chart: no `d`-power `beta0`, no relabelling, no rescaling of `v`,
and no homological-equation (gauge) freedom of the generator removes the loss.

**Theorem (the branch is decided).** For the actual H21 normal form the leading `Lambda`-row
coefficient of the first generator is nonzero. Hence `val{Lambda,G_6}_p = 7`, the `v`-displacement
of `Phi~_n - id` is `Theta(p^4)`, the clocked remainder of weight `a` is `Theta(p^(a-5))`, and
Strategy A is false.

**Corollary.** The contract's `||Phi~_n - id||_{C^9} <= C p^6 d^-9` and
`||Z_n||_{C^9} <= C_n d^-9 p^(n-3)` are false. The unique correct statement in the fixed chart is
`||Phi~_n - id||_{C^9} <= C p^4 d^-9` and `||Z_(n+5)||_{C^9} <= C_n d^-9 p^n` (Strategy C).

## 1. Sources, and whether they were read

* [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md), **read in full.** Used for the exact Laurent
  formula, `dv/dLambda`, the `a-5`/`s-2` exponents, and the definition of `S4a-RESCUE`.
* [h4-k1-data-cart-s4a](h4-k1-data-cart-s4a.md), **read in full.** Used for the contract chart,
  the quadrupole `psi~` and the `beta`-derivative `{Lambda,W}_out = W_beta` at the arc family
  (its (5)), and the `n+5` reindex.
* [h4-k1-data-v-displacement-p6](h4-k1-data-v-displacement-p6.md), **read in full.** Used for the
  explicit quadrupole expansion and the identity `G_6 = -p^6 U + O(p^8)`, `U = chi(psi~)`.
* [h4-k1-data-quadrupole-v-coeff](h4-k1-data-quadrupole-v-coeff.md), **read in full.** Used for
  the generic non-vanishing of the `p^4` coefficient and its `3 gamma/16` lower bound.
* [h4-k1-data-v-laurent-firstintegral](h4-k1-data-v-laurent-firstintegral.md), **read in full.**
  Used for the fact that the coefficients are functions of `Lambda` alone and that an invariant is
  a fixed point of the averaging, not a term it removes.
* [h4-k1-data-v-row-cancel](h4-k1-data-v-row-cancel.md), **read in full.** Used for the
  refutation of the `S4a-RESCUE` mechanism and the explicit countermodel.
* [h4-k1-data-reindex-n5](h4-k1-data-reindex-n5.md) and
  [h4-k1-data-contract-correct](h4-k1-data-contract-correct.md), **read in full.** Used for the row
  table, the `n+5` reindex, the `b0 = 36` ledger, and the downstream consequences carried in
  section 7.
* [h21-equivariant-normal-form](h21-equivariant-normal-form.md), sections 1 to 3, **read.** Used
  for the weights `s = 6, 7, ...`, the displacement counts, `Z_6 = -(Psi - A Psi)`,
  `G_6 = chi(Z_6)`, and the averaging operator. Its J1 to J6 are inherited.
* [r3-k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md), **read in full.** This is the
  leaf whose claims `beta0 = 9, p^(n-3)` and `p^6 d^-9` the dichotomy classifies; the first is
  correct in its `d`-part, the two `p`-exponents are two powers too strong.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md), sections 0, 1, 4, 7,
  8, **read.** Used for the exact S4a statement and the `b0` ledger.
* Note [183](../notes/183-b-polar-torque.md), section 1 and its (1), **read directly.** Used for
  `p`, `sigma`, `C`, `v`, `Lambda = pH`, the outer bracket factor `p/rho`, and the normal-form
  displacement `O(p^6)` inner / `O(p^7)` scaled outer.
* Note 95, **not read directly.** Its interaction `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha
  q| - 1/R]` and the quadrupole are quoted through cart-s4a and v-displacement-p6, which I read in
  full; the expansion to second order is re-derived in the program. Nothing beyond that quoted
  identification rests on note 95.
* [H-ROUND3.md](H-ROUND3.md) (k1), [H-README.md](H-README.md), [LEAF_B.md](../../LEAF_B.md)
  H/H6/H7, **read.**

No outside paper is used. Textbook facts, **not looked up**: the chain rule for Poisson brackets,
differentiation of a rational function, the valuation of a product of Laurent series (valuation
adds except for cancellation), and `p^(-2) -> infinity`. No float run is used; all arithmetic in
the program is exact rational.

## 2. The exact reduced action and its derivative (proof of (1))

On the family `|L|^2 = rho^2 K p^-2` and `H = Lambda p^-1`, so `2 rho H = 2 rho Lambda p^-1` and
`rho^2 H^2 = rho^2 Lambda^2 p^-2`. Insert in `C`:

    C = (rho^2(K-Lambda^2) p^-2 - 1)/(2 rho Lambda p^-1)
      = rho(K-Lambda^2)/(2 Lambda) p^-1 - p/(2 rho Lambda),
    v = (C - sigma p) p^-2
      = rho(K-Lambda^2)/(2 Lambda) p^-3 - (1/(2 rho Lambda) + sigma) p^-1.        (2.1)

This is an identity in `p` for every `p > 0`, with no remainder; the support is exactly `{-3,-1}`.
Differentiate in `Lambda`:

    dv/dLambda = A'(Lambda) p^-3 + B'(Lambda) p^-1,
    A'(Lambda) = -rho(K + Lambda^2)/(2 Lambda^2),   B'(Lambda) = 1/(2 rho Lambda^2).  (2.2)

For `Lambda, K, rho > 0`, `A'(Lambda) < 0`, so it never vanishes. At `Lambda^2 = K`, where the
`p^-3` coefficient `A` of `v` itself vanishes, `A' = -rho != 0`. So the vanishing of the Laurent
coefficient `A` does **not** remove the loss; only a vanishing of `A'` would, and `A'` never
vanishes.

The program recomputes (2.1) and (2.2) from the definition of `C` by exact dual numbers
(`the_exact_laurent_form_and_derivative_agree`), checks the support and `B != 0`
(`v_is_supported_on_the_powers_minus_three_and_minus_one`), and checks `A' < 0` and `A' = -rho`
at `Lambda^2 = K` (`the_derivative_of_v_has_a_nonzero_p_minus_three_coefficient`).

## 3. The three-power drop and the two-power loss (proof of (2))

Let `F` be rotation invariant with

    {Lambda,F}_p = c_m p^m + c_(m+1) p^(m+1) + ... ,   c_m != 0,

the coefficients being functions of the outer variables. Since `v` depends on phase space only
through `Lambda` (section 2 and J2), the chain rule is an identity:

    {v,F}_p = (dv/dLambda){Lambda,F}_p.                                           (3.1)

Inserting (2.2):

    {v,F}_p = A'(Lambda) c_m p^(m-3) + [A'(Lambda) c_(m+1) + B'(Lambda) c_m] p^(m-2) + ...

The leading coefficient `A'(Lambda) c_m` is a product of two nonzero factors, so it is nonzero;
there is no cancellation at order `m-3`. Therefore

    val({v,F}_p) = m - 3     exactly.                                             (3.2)

**The generator row.** `Lambda = |Y' x V'|` is `O(1)` with `O(1)` scaled-outer derivatives. The
scaled-outer bracket of a weight-`s` generator carries the factor `p/rho` (J3), and `Lambda` is an
outer function, so `{Lambda,G_s}_in = 0` and

    {Lambda,G_s}_p = (p/rho){Lambda,G_s}_out = O(p^(s+1)).                         (3.3)

Thus `m >= s+1`, and on the generic branch `m = s+1`:

    {v,G_s}_p = O(p^(s-2)),   generically exactly p^(s-2).                         (3.4)

The two-power loss is the gap between the contract's `p^s` and (3.4): the inner coordinates move
by `O(p^s)`, but `v` — built from `C`, whose field is `O(p^(s+1))`, after two divisions by `p` —
moves by `O(p^(s-2))`. The clock `c_chi = |Y'|^2/(p^3 Lambda)` multiplies this by `p^-3`, giving
the clocked `O(p^(s-5))`. The program checks (3.2) for all `m` and several nonzero `c_m`
(`the_chain_rule_lowers_the_lambda_row_by_exactly_three_powers`) and (3.4) with the rescued row
(`the_generic_and_strategy_a_generator_rows`).

## 4. The dichotomy is exact (the contract holds iff Strategy A)

By (3.2), for a generator of weight `s`:

    val({v,G_s}_p) >= s   <=>   val({Lambda,G_s}_p) >= s+3.                        (4.1)

The clocked remainder of weight `a` is `O(p^(a-3))` — the contract's claim — iff the `Lambda`-row
is `O(p^(a+3))`, i.e. the two coefficients at `p^(s+1)` and `p^(s+2)` of the leading `Lambda`-row
vanish. This is **Strategy A**. If they do not vanish, the unconditional bound is `p^(s-2)`, which
is **Strategy C**. The program checks (4.1) as a valuation equivalence over a range
(`the_dichotomy_is_exact`). There is no third exponent supported by the input: the `Lambda`-row's
leading exponent is either `s+1` (generic, giving `p^(s-2)`), or `s+2` (one vanishing, giving
`p^(s-1)`, which still fails the contract since `s-1 < s` in the exponent), or `>= s+3`
(Strategy A). So the contract holds exactly in the Strategy-A case.

## 5. No repair inside the fixed chart (proof of (3))

### 5.1 Reindexing does not help

The deficit `(weight) - (v-row exponent) = s - (s-2) = 2` is affine in `s`. A relabelling of the
normal-form order is a bijection `s -> s+k`, shifting weight and exponent together, so the deficit
stays `2`. A relabelling that names the `p^(n+5)` field by the index `n` only *restates* the true
bound `||Z_(n+5)|| <= C p^n`; it cannot convert the false `p^(n-3)` claim about the weight-`n`
field into a true one. The program checks the shift invariance
(`no_reindex_removes_the_deficit`).

### 5.2 A `d`-power `beta0` does not help

The true `v`-row is `p^(s-2)`; a claimed bound is `C p^s d^(-beta0)`. Their ratio at a point with
nonzero leading coefficient is

    p^(s-2)/(C p^s d^(-beta0)) = p^(-2) d^(beta0)/C  ->  infinity   as  p -> 0,

for every fixed `d > 0`, every `beta0`, and every `C`. S4a is a **fixed-`d`** statement, so no
`beta0` repairs it: the deficit is purely in `p`, and increasing `beta0` weakens only the `d` side.
The program exhibits a failing `p = 10^-N` for each tested `(C, beta0, d, s)` with `beta0` up to
`100` (`no_d_power_beta0_repairs_the_lost_p_powers`,
`the_contract_claims_are_false_and_the_corrected_ones_are_the_only_ones`).

### 5.3 Rescaling `v` does not help

Replacing `v` by `k v` (`k != 0`) multiplies every `v`-row by `k` and leaves the exponent `m-3`
unchanged. A rescaling that changed the exponent would have to change the `p`-power of `v`, hence
the chart; that is the escape of section 8, not a repair inside the chart. The program checks the
exponent invariance under `k in {2, -3, 1/5}` (`rescaling_v_does_not_change_the_exponent`).

### 5.4 The homological-equation freedom does not help

The homological equation `{H0, G_s} = -Z_s` is solved by `G_s + h` for any `h` in `ker{H0, .}`,
i.e. any function constant on the inner Kepler orbits — a function of `(I, b, Y', V')`, hence
**independent of the inner mean longitude**. Its bracket with `Lambda` is

    {Lambda, h}_p = {Lambda, h}_in + (p/rho){Lambda, h}_out = (p/rho){Lambda, h}_out,

which is **independent of the inner longitude** (mode 0 only, because `Lambda` is outer and `h` is
longitude-independent). The leading `Lambda`-row coefficient of the generator, however, is
`{Lambda, G_s}_p = -(p^(s+1)/rho){Lambda, U_s}_out`, a nonzero **mode-2** function of the inner
longitude (section 6, `sin 2s`). An inner-longitude-independent addition produces only a mode-0
`Lambda`-row term; mode 0 cannot cancel mode 2. So the freedom cannot remove the loss. The program
checks this (`no_gauge_addition_cancels_the_leading_row`). In the constructed normal form the
freedom is absent anyway: the zero-mean convention `A G_s = 0` of h21 section 3 fixes
`G_s = chi(Z_s)` uniquely. As a special case, adding `f(Lambda)` changes `{v, .}` by exactly zero
(`{Lambda, f(Lambda)}_p = 0`), which the program also checks.

## 6. The branch is decided: Strategy A is false

This is the step beyond the previous attack. The previous attack left "which branch" open and
hedged that "a global rescue would need the coefficient to vanish on the whole arc." That is the
wrong logic: S4a bounds a **sup over the arc**, so it is enough to find **one** arc point where the
leading coefficient is nonzero. The `C^9` norm dominates its zeroth-derivative `v`-component, so
`||Phi~_n - id||_{C^9} >= |(Phi~_n - id)_v| = |Delta v|` at that point.

The first generator is `G_6 = -p^6 U + O(p^8)` with `U = chi(psi~_6)`, `psi~_6` the oscillatory
(mode-2) part of the quadrupole (h21; note 95 quoted through cart-s4a and v-displacement-p6). At
the arc family `Y' = N(beta)` (unit `|Y'|`, `V'` perpendicular, `Lambda = |V'|`), outer functions
satisfy `{Lambda, W}_out = W_beta` (cart-s4a (5)). On the circular unit inner orbit
`q(s) = (cos s, sin s, 0)`,

    psi_6 = gamma/2 (3 (N.q)^2 - q.q)  ->  psi~_6 = 3 gamma cos^2(beta) cos 2s / 4,
    U = chi(psi~_6) = 3 gamma cos^2(beta) sin 2s / 8,
    {Lambda, U}_out = U_beta = -3 gamma sin 2 beta sin 2 s / 8.                    (6.1)

At the rational arc point `cos beta = cos s = 3/5`, `sin beta = sin s = 4/5` (with `gamma = 11/10`),
`U_beta = -1188/3125 != 0`. Hence the leading `Lambda`-row coefficient of `G_6` is

    {Lambda,G_6}_p = -(p^7/rho) U_beta + O(p^8),    coefficient  -(1/rho) U_beta != 0,

so `val{Lambda,G_6}_p = 7 = s+1` at that point: the row is **not** `O(p^(s+3)) = O(p^9)`, because
its nonzero `p^(s+1) = p^7` term is present. By (3.1) the `v`-displacement of `G_6` is

    Delta v = A'(Lambda)·(-(1/rho)U_beta) p^4 + O(p^6)
            = -3 gamma (K + Lambda^2) sin 2 beta sin 2 s /(16 Lambda^2) · p^4 + O(p^6),   (6.2)

with a nonzero coefficient at that point. Later generators start at weight seven with `v`-rows
`O(p^(s-2)) >= O(p^5)`, so they do not cancel the `p^4`. Therefore `Delta v = Theta(p^4)`, the
clocked remainder is `Theta(p^(a-5))`, and the contract's `p^6` / `p^(n-3)` is false.

**Why the invariance cannot annihilate the coefficient (structural half).** The coefficient is
`A'(Lambda)·(-(1/rho)U_beta)` at leading order; `A'` is a function of the outer first integral
`Lambda`, and the leading `Lambda`-row coefficient is likewise an outer function. Both lie in
`ker{H0,.}`: the fast inner Kepler flow moves `q,u` and fixes `Y', V'`. An element of `ker{H0,.}`
is a **fixed point** of the averaging (`A x = x`), so it **survives** the normal form; a term is
removed only when it is zero-mean (its mode-zero coefficient absent). Hence the `S4a-RESCUE`
mechanism — "the invariant coefficient is annihilated" — is impossible: being in `ker{H0,.}` is
the condition for retention. The decision is then completed by the explicit nonzero coefficient
(6.1).

The program checks (6.1) and (6.2) in exact rationals, the non-vanishing at the arc point, and the
closed form of the coefficient (`the_first_generator_has_a_nonzero_leading_lambda_row`), and that
the value is not an artefact (a control point where `sin 2 beta = 0` gives zero, so the
non-vanishing is on a dense open subset, but any one such point refutes the uniform bound).

## 7. Consequences carried to the parent

* **S4a.** `||Z_n||_{C^9} <= C_n d^-9 p^(n-3)` and `||Phi~_n - id||_{C^9} <= C p^6 d^-9` are
  **false** on the actual normal form. The correct statements are
  `||Z_(n+5)||_{C^9} <= C_n d^-9 p^n` and `||Phi~_n - id||_{C^9} <= C p^4 d^-9` (Strategy C). The
  order shift is `n+5`, not `n+3`.
* **`beta0` ledger.** `beta0 = beta0' = 9` (the `d`-slope) and `beta1 = 0` are untouched: the
  correction is in `p`, not `d`. `b0 = beta0 + 27 beta1 + 27 = 36` survives as arithmetic, now
  re-based on the `n+5` order; `b0 = 36` is not itself refuted.
* **REM_C8 / KAPPA_o1.** Neither is settled by this leaf, and neither follows from the `p^4`
  displacement. In [h4-k1-data-contract-correct](h4-k1-data-contract-correct.md) the value
  `(a_R, B_R) = (4, 19/2)` is the **centred-chart** value (its (6.3)); the contract's physical
  REM_C8 `d`-power is left **open** there, because the contract's (C0) carries a `p^3 d^(-1/2)`
  frame term besides its `p^4/d` term. `KAPPA_o1`'s `a_o = 4` is a **reading of note 184 by
  analogy**, not a consequence of the `p^4` displacement, and its `p`-power is flagged open
  there. What this leaf fixes is only the `p`-exponent of S4a that the contract's (D) consumes;
  the old `p^6` chart-error reading is withdrawn.
* **H41'(A).** Survives for fixed `d`: `C p^4 d^-9 -> 0` as `p -> 0`. Consumers that used `p^6`
  for a uniform threshold must recompute (kept `O(1)`: `p <= c d^(9/4)`).
* **H44.** Survives through route B (the two-end energy identity), not route A (the tube pullback
  fails against a `p^M` tube with `M > 4`).
* **H6.** Not newly obstructed (its `d`-ledger uses `b0 = 36`, unchanged), but its own weakest link
  `S4(EXCL)` (the `d`-uniform graph for `exp(-a/p^3) <= d <= d0`) is untouched. **H6 does not close.**

These consequences are the ones worked out in
[h4-k1-data-contract-correct](h4-k1-data-contract-correct.md), which I read; section 7 only carries
the verdict of this leaf to them.

## 8. The one escape, and what remains

* **A different reduced-action chart.** `S4a-RESCUE` of
  [h4-k1-data-angle-s4a](h4-k1-data-angle-s4a.md) had two branches; the first ("two extra powers in
  every reduced `v` derivative") is now refuted, and the second is "identify a *different* reduced
  action chart and prove that the whole downstream contract still applies to it." This leaf does
  **not** settle that branch, and it is the precise locus of remaining freedom: the loss is forced
  only for the note-183 chart `v`, and any chart that avoids it must be shown to carry the entire
  contract (not merely its own estimate). The angle-s4a leaf already notes that changing `v` merely
  to make the estimate pass is not a proof of S4a.
* **`ACTUAL-NF-STRUCTURE`.** The decision of the branch rests on the identification of the order-six
  interaction as the actual generator. The structural dichotomy (sections 2 to 5) does not.
* **Inherited inputs.** The H1 weight `|G_s| <= C p^s` and the outer inverse chart are inherited at
  their sources (`r3-k1-data-d-free-induction-constants`, `r3-k1-data-outer-relative-chart`), whose
  own hypotheses remain open.
* **One independent verification** has reviewed this leaf (the round-four repair verdict). It found
  the core mathematics correct — the chain-rule exponent, the exact dichotomy, the no-repair
  classification, the arc-point non-vanishing — and corrected the `REM_C8` / `KAPPA_o1` quotation
  in section 7 and J7 to match `h4-k1-data-contract-correct`. A post-repair recheck is still
  required. Under the strict rule the leaf is not closed: there are read-only joins, one read
  `sorry`, and the section-8 escape.

## 9. Named sorries and joins

**Program `sorry`.**

* **ACTUAL-NF-STRUCTURE:** that the actual H21 generators `G_s` have weights `s = 6, 7, ...` and
  that the order-six part of the interaction is `Z_6 = -(Psi - A Psi)`, so
  `G_6 = -p^6 U + O(p^8)`, `U = chi(psi~_6)`. Read from `h21-equivariant-normal-form` and the
  quadrupole of note 95 through cart-s4a and v-displacement-p6. The structural algebra of sections 2
  to 5 does not depend on it.

**Joins made only by reading (no program checks them).**

* **J1.** The contract's `v` is note 183's `v = (C - sigma p)/p^2` with
  `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`, and `|L|` is the family constant. Read from note 183 and
  the two S4a leaves.
* **J2.** `Lambda = pH = |Y' x V'|` is fixed by the fast inner Kepler flow (which fixes the outer
  variables), so every outer function lies in `ker{H0,.}`. Read from note 183 and
  `r3-k1-data-outer-relative-chart`.
* **J3.** The scaled bracket has outer part with factor `p/rho`, so a weight-`s` generator has
  `{Lambda,G_s}_p = O(p^(s+1))`. Read from note 183 and `h4-k1-data-cart-data-complete` (through the
  S4a leaves).
* **J4.** The weights `s = 6, 7, ...` and the generic `Lambda`-row; equivalently the identification
  `G_6 = -p^6 U + O(p^8)`. This is the `ACTUAL-NF-STRUCTURE` sorry.
* **J5.** `{Lambda, W}_out = W_beta` for `W` a function of the outer direction, at the arc family.
  Read from `h4-k1-data-cart-s4a` section 3.1, equation (5).
* **J6.** The H1 bounds inherited from `r3-k1-data-d-free-induction-constants`, whose R/N/S/J/O/D1
  inputs remain open there.
* **J7.** The `d`-ledger readings of section 7 (`W^9 eps`, the `b0 = 36` arithmetic, and the
  REM_C8 / KAPPA_o1 statuses as [h4-k1-data-contract-correct](h4-k1-data-contract-correct.md)
  states them: centred REM_C8 `(a_R, B_R) = (4, 19/2)`, contract REM_C8 `d`-power open, `a_o = 4`
  a note-184 reading with its `p`-power flagged open) are read from the contract and that leaf,
  not re-derived.

Nothing rests on a paper that was only quoted. Note 95 is quoted and marked so; the quadrupole is
re-derived in the program from that quoted interaction, and the rest of J4 is the named sorry.

## 10. Checks

    uv run chemlean three_bodies/leaves/h4-k1-data-no-weaker-theorem.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k1-data-no-weaker-theorem.chem.py

The first reports `not finished (14 theorems; resting 1 on sorry)` and prints

    exact Laurent form: {-3: Fraction(1, 2), -1: Fraction(-1, 2)}
    generic v-row at s=6: {4: Fraction(-3, 2), 6: Fraction(1, 2)}
    Strategy-A v-row at s=6: {6: Fraction(-3, 2), 8: Fraction(1, 2)}
    quadrupole U_beta at the arc point: -1188/3125 ; v-row coefficient: non-zero
    the loss is intrinsic; Strategy A is false; Strategy C is the only correct statement

The `--sorries` report lists exactly one gap, `ACTUAL-NF-STRUCTURE` (line 404). `uv run ruff check`
and `uv run ruff format --check` pass on the program. No float run is used; only this leaf's two
owned files were written; no round-1/2/3 leaf was edited.
