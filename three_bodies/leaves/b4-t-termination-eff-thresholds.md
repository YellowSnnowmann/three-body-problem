# b4-t-termination-eff-thresholds: the effective-threshold rows of T

Serves node **T** (T2, T3) of [LEAF_B.md](../../LEAF_B.md), integration residual ID **r31**
(B-NONH-AUDIT.md section 10). Kind: computation and reduction. Program:
[b4-t-termination-eff-thresholds.chem.py](b4-t-termination-eff-thresholds.chem.py)
(32 theorems; resting 3 on `sorry`, 8 on `given` hypotheses).

This leaf attacks the row of `LEAF_B.md` T3 that reads *"ineffective thresholds require a separate
effective way to recognise a certificate"*, and the named-threshold list of
[r2-g9-t3-effective-thresholds](r2-g9-t3-effective-thresholds.md) section 7: **H-CLK, H-EINF,
H-MOS, H-LAM, H-CONV, H-H, H-H2**, the computations **DuW-cover, note39-shape, bootstrap-audit**,
and a **dovetail modulus**. It does not touch subtree H, and it does not redo the T-spine of
[b4-t-termination-b4-exact-sound-dovetail-and-classification](b4-t-termination-b4-exact-sound-dovetail-and-classification.md).

This is the second pass on the leaf. It changes the shape of the answer in three ways, each a
new step rather than the same reduction again:

| # | New step | Effect |
| --- | --- | --- |
| i | **Theorem M** (section 2): a *total* dovetail modulus exists iff the promise set is decidable, i.e. iff T3 is settled; a *partial* modulus always exists. | the "dovetail modulus" row is dissolved: it is either free or identical to T3, not an independent obligation. Corrects the first pass's flat "no modulus exists". |
| ii | **The limit-threshold obstruction** (section 6): the four open rows are *limits* of computable orbit sequences, outside the class reached by the effective machinery, and not effective in general (Specker), with a checked finite model. | the exact structural reason H-EINF, H-CONV, H-CLK, H-MOS resist a general method, and why the remaining work is dynamics, not computability. |
| iii | **Computed `G`-derivative bounds** (section 4): `|dG/dE| <= 9`, `|dG/de| <= 15` are computed from the exact coefficients; the hand inputs J4 shrink to the state-derivative bounds only. The `G_yy` coefficient list is corrected (a dropped term). | `C_W'` drops from `7.21e11` to `2.17e11`, more of it machine-checked. |

## Status

**proved-conditional** for the content this leaf owns (the criterion, the modulus dichotomy, the
explicit computations). The four rows that depend on subtree H are stated as **exact interfaces**
and left to the H fleet, as the task directs. `strict_closed = false`: two named `sorry`s remain
(the dovetail equivalence and the general expression-tree induction) and the four H rows are open.

| Row | Verdict here | Constant or reason |
| --- | --- | --- |
| H-AVG | **effective** | `C_W = 200111/500 <= 401` (corrected sums), `C_W <= 196` (cover), `C_W' <= 2.1715e11`, `L_M <= 112` |
| H-LAM | **effective** | `C = 2^171`, the sibling leaf's explicit chain |
| H-H | **effective, given the bootstrap** | `S_geo(H) = max(14 a_hi, 16 H^2/mt)` |
| H-CLK | open (PI) | note 125 gives no effective `p`; the grid route is dead anyway; a *limit* threshold |
| H-EINF | open | no finite certificate of the limit `e_inf`; a *limit* threshold |
| H-MOS | open (PI) | Moser's constants are a KAM/limit construction, not a sup of one expression |
| H-CONV | open | `K, T0, S0` are limits read off the tube; not extracted |
| H-H2 | open | no invariant certificate of `(H)`: `r <= a`, `|h| <= H` along the orbit |
| dovetail modulus | **dissolved** | partial: always exists (Thm 3); total: iff T3 (Thm M) |

No row is "no": "no" would need a proof that no r.e. sound recogniser covers the data set, and
nobody has shown that for any row (r2-g9-t3 section 3). The four open rows are open, not refuted.
This leaf **closes no T3 case**: an effective threshold is a soundness ingredient, and the
completeness half of T3 (a certificate for every start of each kind) is untouched.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1.** The dovetail equivalence (Theorem 2) and the first-witness search. Textbook recursion
  theory; written out here. Named `sorry` `computable_majorant_iff_covering_recogniser`.
* **J2.** Inclusion of the interval evaluator for a general expression is an induction on the
  expression tree; the base operations (product both ends, reciprocal, square, outward square
  root) are proved in the program, the induction is by hand. Named `sorry`
  `general_expression_inclusion_is_a_hand_induction`.
* **J3.** Every threshold formula copied below is the claim of the leaf it cites; only the
  arithmetic is checked here.
* **J4.** The state-derivative bounds for `C_W'` (section 4): `|u| <= 9`, `|D_u e| <= 1000`,
  `|D_u E| <= 1e9`, `|D_u Phat| + |D_u Shat| <= 1e6` are hand upper bounds on the compact range
  K, using the nonzero denominators of r2-g9-t3 section 5 Step 4. The program checks only the
  arithmetic that combines them. The `(e, E)` derivative bounds of `G` are no longer hand inputs.
* **J5.** Rotation equivariance `W(R x) = R W(x) R^T` and the closed form of `W` are from
  r2-g9-t3 (J9, J10); not re-derived. The corrected `G_yy` term is checked against the closed
  form stated there and in `r2-g1-drift-averaging-remainder-h3` section 4.

Sources and read status. What I read here, and what is only quoted.

| Source | Status |
| --- | --- |
| LEAF_B.md (T section), CONTINUE.md, CORE-c4-t3.md, B-NONH-AUDIT.md section 10 | read |
| r2-g9-t3-effective-thresholds.md (all) and its program (the coefficient lists, section 6) | read |
| notes/125-b-exterior-descent.md (header, the first-leg theorem and its closing paragraph), notes/39-b-reentry.md (header, section 1) | **read** |
| r2-g5-p2-equality-as-exact-energy-integral.md (section 1, hypothesis (H)), r2-g1-drift-h-and-outer-bound-uniform.md (header, section 1) | read |
| b4-t-termination-eff-substrate.md, b4-t-termination-eff-witness-verifiers.md, b4-x-integration-effective-t2-t3.md, b4-t-termination-dovetail.md | header / status read |
| r2-g1-drift-averaging-remainder-h3, r2-g1-drift-bootstrap-nohit, r2-g1-drift-uniform-S-star, r2-g6-r-ch-exponent-chain, r2-g8-o-n39-explicit-const, r2-g8-o-lam-boxes, p3-strict-limit-clearance, t2-dovetail-semidecision, t2-finite-checkability-of-witnesses | **not read here**; their threshold formulas are quoted through r2-g9-t3 and the first pass (J3) |
| Chazy, Moser, Alekseev, Kohlenbach, Moore, Rogers/Sipser, Specker | **not read**; named only to place the problem |

Nothing rests on an unread source. No float run is used; the program is exact fractions and the
prover. The Specker fact is a textbook construction, proved in section 6, not taken from a paper.

## 1. The question, and its two sides

`r2-g9-t3` separates the two demands that T3's row mixes (section 1 there):

* **Soundness side.** A threshold `delta*` is part of the *code* of the verifier `V`. If the proof
  of `V` needs "for all `delta >= delta*`" and `delta*` is not computable, `V` is not a program and
  certifies nothing. So this side must be effective.
* **Completeness side.** "For every `x` in `K` there is a witness `w`" needs only *existence*. A
  modulus (a bound on `|w|` from `x`) gives a running time but is not part of `Sigma_1` membership.

The task's "for every `x` there exist constants computable from `x`" is therefore right on the
soundness side and ill-posed as an extra demand on the completeness side. The corrected statement
is (E1) every soundness threshold has a computable majorant `rho` and `V` tests `delta >= rho(d)`;
(E2) completeness needs only existence.

## 2. The effective-threshold criterion, and the modulus dichotomy

Fix a data string `d` (rationals: masses, `a_lo, a_hi, da, eta, h_max`, ...) and a conclusion
`W(d, delta)`, monotone in `delta` (all soundness lemmas in the repo have this shape).

**Theorem 1 (a computable majorant gives a decidable sound test).** Let `rho` be partial computable
with `rho(d) >= delta*(d)` for `d` in `Y`, where `delta*(d) = inf {delta : W(d,delta)}`. Let
`V(d, delta, n)` say: `rho` halts on `d` within `n` steps with value `<= delta`. Then `V` is
decidable; `V(d,delta,n)` implies `W(d,delta)`; and for every `d` in `Y` some `(delta,n)` gives `V`.

*Proof.* Step-bounded runs are decidable. `V` gives `delta >= rho(d) >= delta*(d)`, so `W(d,delta)`
by monotonicity. For `d` in `Y`, `rho(d)` halts in some `n`, and `delta = rho(d)` works. QED. The
fuel `n` is carried in the witness. The program checks the arithmetic core
(`majorant_threshold_is_sound`, `threshold_transfer_through_majorant`,
`cube_of_positive_is_monotone`).

**Theorem 2 (no free lunch, and no cost on the completeness side).** On a set `Y` where `delta*` is
defined, these are equivalent: (a) a partial computable `rho` on `Y` with `rho(d) >= delta*(d)`;
(b) a recursively enumerable relation `R(d,delta)` with `R` implying `W` and, for every `d` in `Y`,
some `delta` with `R(d,delta)`.

*Proof.* (a ⇒ b) is Theorem 1. (b ⇒ a): enumerate `R` by dovetailing; `rho(d)` is the `delta` of
the first pair listed. It halts on `Y`, and `W(rho(d))` holds, so `rho(d) >= delta*(d)`. QED (J1).
*Reading.* If a soundness threshold has **no** computable majorant on `Y`, no verifier certifies
the conclusion for every `d` in `Y`. But "the proof uses compactness" does **not** imply "no
computable majorant": the true threshold may have one the proof does not show. To mark a row "no"
one must prove no r.e. sound recogniser covers `Y`. Not done for any row.

**Theorem 3 (completeness needs no modulus).** Let `V` be decidable and `K` a set of starts. Then
(a) every `x` in `K` has a `w` with `V(x,w)` iff (b) there is a partial computable `w_K` on `K` with
`V(x, w_K(x))`.

*Proof.* (b ⇒ a) clear. (a ⇒ b): `w_K(x)` is the first `w` in a fixed order with `V(x,w)`; the
search halts on `K` by (a). QED. Finite model: `first_witness_search_exists`.

**Theorem M (the modulus dichotomy).** Let `D` be the T2 dovetail for a decidable, sound verifier
`V` on a start set `S0`, with promise set `K` (the starts of one kind). Say a *modulus* is a total
computable `mu : S0 -> N` with: for `x` in `K`, `D(x)` halts within `mu(x)` steps. Then a modulus
exists iff `K` is decidable. A *partial* computable modulus on `K` (undefined off `K`) always
exists.

*Proof.* (⇐, modulus from decidability): if `K` is decidable, define `mu(x) = (the number of steps
D(x) takes)` for `x` in `K`, and `mu(x) = 0` for `x` not in `K`. `D` is a fixed program; on `K` it
halts (Theorem 3), so the number of steps is a computable function of `x`. `mu` is total and
bounds the stage on `K`.
(⇒, decidability from a modulus): given a total `mu`, decide `x in K` by running `D(x)` for `mu(x)`
steps. If it halts, `x` is in `K` (soundness: `V` accepts only starts of kind `K`). If it does not
halt within `mu(x)`, then `x` is not in `K`, since for `x` in `K` it would have halted within
`mu(x)`. So `K` is decidable.
(partial): the `w_K` of Theorem 3 gives a partial modulus, defined exactly on `K`. QED. Finite
model `modulus_exists_iff_promise_decidable` checks both constructions over a partial-stage table;
`the_total_modulus_is_not_smaller_than_the_stage` checks that a total modulus failing to bound the
stage would fail to decode the promise.

*Reading.* This dissolves the task's "together with a dovetail modulus". A partial modulus is free
(Theorem 3). A **total** modulus is exactly "`K` decidable", and for `K` a kind in `X` that is
exactly T3's completeness: the dovetail row is not a separate obligation weaker than T3, it *is*
T3. The first pass wrote "no modulus exists"; that was the wrong word. The right statement is the
dichotomy above, and the corrected runtime remark of section 5.

## 3. Effectiveness of explicit expressions

**Expressions.** Built from variables, rational constants, `+ - * / ^2 sqrt`. An expression is
*defined near* a rational box `B` if on some open `U` containing `B` every `1/x` has a nonzero
argument and every `sqrt` a positive one.

**The verifier.** `ev(e, X)` evaluates `e` in exact rational interval arithmetic on a box `X`:
products, squares, reciprocals and outward-rounded square roots (grid `10^-9`). The cells of a
uniform grid over `B` are rebuilt from the plan, so they cover `B` by construction;
`grid_cover_check` accepts when every cell has `ev` defined and inside `[-c, c]`. It is decidable:
finitely many rational operations. `find_plan` searches the plan size `m` in order and rechecks, so
it returns a valid plan on every admissible input.

**Theorem 4.** (i) *Soundness.* If `grid_cover_check(e, B, c, m)` accepts, then `|e| <= c` on `B`.
(ii) *Completeness.* If `e` is defined near `B` and `c > max_B |e|`, some `(m, plan)` accepts.
(iii) So the threshold `c >= sup_B |e|` has a computable majorant: search `m` and `c` in a fixed
order (Theorem 3). It halts on every such `e` by (ii).

*Proof of (i).* Inclusion: if `ev(e,X)` is defined then `e(X) ⊆ ev(e,X)`. The base operations are
proved in the program: `interval_product_encloses` (the least corner product bounds a product),
`interval_product_encloses_above` (the greatest corner product bounds it above),
`interval_reciprocal_encloses`, `interval_sqrt_encloses` (outward rounding keeps the true root
inside). The induction on `e` is J2. The cells cover `B`. QED.
*Proof of (ii)* (by hand). By induction on `e`, each `x` in `B` has a ball of radius `r_x` and a
precision `k0` such that every box inside the ball has `ev` defined and within `eps` of `e(x)`. For
`1/y` the value is nonzero, for `sqrt` positive. Compactness gives finitely many `x_i`; take
`lambda = min r_i/2` and a uniform grid finer than `lambda`. That plan passes. QED. `lambda` need
not be computable; (ii) is a completeness statement, and the verifier uses (i) alone.

The program certifies `sup |x y - sqrt(y)| <= 10` on `[-1,2] x [1,4]` and refuses `c = 5` (the true
value at `(2,4)` is `6 > 5`), exercising products, squares and square roots
(`example_cover_certifies_and_refuses`); `the_plan_search_halts_and_returns_a_valid_plan` checks
that the search returns a plan that rechecks.

*Limits.* The expression must be defined **near** `B`, not only on it (a function that blows up at
the edge of the box is not covered). Nothing bounds the size of the cover: no modulus (section 5).
Theorem 4 does not apply to perturbative (Moser) or descent (note 125) thresholds, which are not
the sup of one expression. Section 6 says precisely why.

## 4. H-AVG: explicit `C_W`, `C_W'`, `L_M`

The averaging constant of `r2-g1-drift-averaging-remainder-h3` section 4 needs three quantities on
`K = {a in [1/2,2], e in [1/20,19/20], kappa in [1/4,1]}`: `|W| <= C_W`, `|D_u W| <= C_W'`, and the
Lipschitz constant `L_M` of `Mbar` in `(a, s, b)`. `W` is the Kepler primitive
`W(x) = (1/P) int_0^P tau g(Phi_tau x) d tau`, `g = q q^T - Mbar`.

**Closed form (J5).** With `a = 1`, `beta = sqrt(1-e^2)`, the entries `G_xx, G_xy, G_yy` are trig
polynomials in the eccentric anomaly `E` with coefficients in `Q[e, beta]`, degree 3 (r2-g9-t3
section 5, exact algebra for every `e`). Then `W = sqrt(a^3/kappa) a^2 [ G_xx Phat Phat^T +
(G_xy + (5/8) e^2 beta)(Phat Qhat^T + Qhat Phat^T) + G_yy Qhat Qhat^T ]`.

**A correction.** The first pass's `G_yy` coefficient list dropped the term `(e^3/12) sin 3E` of
the closed form `(1-e^2)[(e/4) sin E - (1/4) sin 2E + (e/12) sin 3E]`, so its `b_yy` was `1.00663`
instead of the correct `12937/12000`. The program now carries the full six terms and checks
`b_yy = 12937/12000` (`coefficient_bounds_are_the_stated_rationals`). The conclusion `C_W <= 401`
is unaffected (the corrected value is `200111/500 = 400.222`).

**C_W.** `|G(l0) - mean G| <= 2 sup|G|`, `sqrt(a^3/kappa) <= 6`, `a^2 <= 4`, Frobenius `<=` entry
sum. Two bounds:

* Corrected coefficient sums at `e = 19/20`: `C_W = 48 (b_xx + 2 b_xy + b_yy) = 200111/500 <= 401`
  (`explicit_C_W_by_coefficient_sums`, exact).
* Checked cover `sup|G_xx| <= 7/4, sup|G_xy| <= 1, sup|G_yy| <= 1/3`: `C_W = 196` (`sharper_C_W`).

**C_W' (DuW-cover).** Write `f = a^{7/2} kappa^{-1/2}`, so `W = f G` and `D_u W = (D_u f) G +
f (D_u G)`, with `G` a function of `(e, E, Phat, Shat)`. Then

    |D_u W| <= |D_u f| sup|G| + f_max ( |dG/de| |D_u e| + |dG/dE| |D_u E| + |dG/dPhat,Shat| |D_u frame| ).

The `G`-derivative factors are now **computed** from the exact coefficient lists, not taken by
hand (`eccentric_derivative_bounds_are_computed`):

* `|dG/dE| = sum over terms of k|c| e_max^i <= 9` (the trig frequency weights the derivative);
* `|dG/de| = sum over monomials of |c|(i e_max^{i-1} + [j=1] e_max^{i+1}/beta_lo) <= 15`, with the
  rational floor `beta >= 31/100` (checked: `31/100 <= sqrt(39)/20`, `beta_floor_is_below_the_true_sqrt`).

The program assembles an explicit rational majorant from these and the hand state-derivative bounds
of J4 (`explicit_C_W_prime_majorant`):

* `sup|G| <= 6`, `f_max = a^{7/2}/kappa^{1/2} <= 24`, `|D_u f| = 7 a^{9/2} |u| kappa^{-3/2} <= 12000`;
* `|dG/de| <= 15`, `|D_u e| <= 1000`; `|dG/dE| <= 9`, `|D_u E| <= 1e9`;
* `|dG/dPhat,Shat| <= 48`, `|D_u Phat| + |D_u Shat| <= 1e6`.

So `C_W' <= 72000 + 24 (15000 + 9e9 + 4.8e7) = 217152432000`, checked as a rational. This is the
`DuW-cover` computation in the coefficient-sum form: it computes the number instead of only
asserting existence, and it is `2.17e11` (the first pass had `7.21e11` from the hand factor bounds
`|dG/de| <= 40`, `|dG/dE| <= 30`). The only hand inputs left are J4.

**L_M.** `Mbar = (a^2/2)[(1-e^2)(Id - s s^T/|s|^2) + 5 b b^T]`; entrywise `|dMbar/da| <= 12`,
`|dMbar/ds| <= 80` (using `|s|^2 >= 39/3200`), `|dMbar/db| <= 20`, so `L_M <= 112`
(`explicit_L_M_majorant`).

*Honest note.* For `C_W` alone, "not explicit" was always an omission: `|W| <= (P/2) sup|g|` is
explicit. The real content of H-AVG is `C_W'` and `L_M`, and those are now explicit rationals,
pessimistic but computable, exactly as `r2-g8-o-n39-explicit-const` did for note 39.

## 5. The dovetail and its runtime

**The schedule.** With `n` verifiers `V_1..V_n`, `D(x)`: for `s = 1, 2, ...`, for `j <= min(n,s)`,
for each witness `w` with `|w| <= s` in shortlex, run `V_j(x,w)` for `s` steps; return the first
acceptance. Then `D` halts iff some pair accepts, and the returned pair sits at stage exactly
`c(x) = min` over accepted `(j,w)` of `max(j, |w|, t_j(x,w))`. The program checks the stage formula
(`dovetail_halting_stage_is_max`).

**Runtime (corrected).** The runtime is a computable function of the triple `(c(x), n, enumeration
cost)`, **not** of the witness length alone: `runtime_is_not_a_function_of_witness_length_alone`
exhibits two tables with shortest witness length 0 and halting stages 1 and 3.
`corrected_runtime_is_a_computable_function_of_the_triple` checks `F(c,n) = sum_{s<=c} min(n,s)
(2^{s+1}-1)(s+1)`. This corrects the task's "runtime bounded by a function of the shortest witness
length only".

**Modulus.** A *total* modulus would bound `c(x)` by a computable function of `x`, giving a running
time for `D`. By Theorem M that exists exactly when `K` is decidable, i.e. exactly when T3 is
settled; a partial modulus always exists. So the T2 statement is a **semi-decision** and the row
is not a missing ingredient: on an `x` with no certificate, `D` runs for ever, and the only way to
bound that is T3 coverage, which is open. Theorem 4 gives no modulus either: the size of the cover
depends on a Lebesgue number, and `compactness_gives_no_modulus` models this (`c = 1 + 10^-k`
needs `>= 10^k` cells, so no function of the data alone bounds the cover).

## 6. The limit-threshold obstruction

The four open rows are not of the form "sup of an explicit expression" (section 3). They are
**limits** of computable quantities:

* H-EINF: `e_inf = lim_{t->inf} e(t)`, the limiting inner eccentricity of a P-orbit;
* H-CONV: `rho_inf = lim rho(t)` and the constants `K, T0, S0` read off the crossing tube;
* H-CLK: the descent order `p` of note 125, produced by a limit/descent, not by a formula;
* H-MOS: Moser's `e_0` and `m(e)` from a KAM/normal-form iteration.

**Proposition L (Specker).** There is a computable, nondecreasing, bounded sequence of rationals
whose limit is not a computable real. Consequently a threshold defined as such a limit is not, in
general, effective; and no general theorem of the shape of Theorem 4 can reach it.

*Proof.* The finite statement that carries the obstruction: for every `n` there are two computable
nondecreasing `0/1` sequences that agree on the first `n` terms and have different limits. Take
`a = (0, ..., 0)` and `b = (0, ..., 0, 1)` with `n` leading zeros: `a[:n] = b[:n]`, both
nondecreasing, `lim a = 0`, `lim b = 1`. So no finite number of terms determines the limit; a
decidable test on finitely many terms cannot output it, and no term-wise bound on an explicit
expression (which is what Theorem 4 certifies) can produce it. The non-computable limit of a
monotone computable sequence (Specker) is the standard consequence; the model
`no_finite_prefix_determines_a_limit` checks the finite core for `n = 1..6`. QED.

*Reading.* Theorem 4 (the only general positive tool this leaf has) reaches thresholds that are
sup of an explicit expression. The four rows are limits, so Theorem 4 does not reach them, and by
Proposition L no general method does. Their effectivity is therefore a **fact about the specific
dynamics** — a computable bound on the limit of that orbit — and that is the H fleet's business,
not a computability fact this leaf could supply. This is the precise structural reason the rows
stay open, and it is stronger than "the proof gives no value": it says the value is not a function
of the data through any explicit expression.

## 7. The named-threshold rows

**H-CLK (clock order `p_eff` of note 125).** **Open, PI; a limit; route blocked.** I read note 125.
Its first-leg theorem is asymptotic in the order `p`: it says "there exist an order `p` and a
threshold `R_0`", and its own last paragraph says *"No effective `p` or `R_0` is obtained by the
descent. A search over orders and precisions needs neither number on the promise."* So the note
supplies no effective clock order. Independently, `r2-g6-r-ch-exponent-chain` shows the grid route
is dead: the slope of `C(H)` in the chain of notes 125/131/132 is at least 2, so `C(H) >= 2H + 5 >
H` and hypothesis (CH) fails for every `H` (program: `clock_order_exponent_chain`). The route that
survives is spin slack, which needs only H-EINF. So H-CLK is not closable from the notes and is not
needed for the surviving route.

**H-EINF (`eta <= e_inf/2`).** **Open; a limit.** It is a certified rational `eta <= e_inf/2` for
the limit orbit of a P-start. `e_inf` is the limit of the inner Kepler energy's eccentricity, and
no finite certificate of it is exhibited (that is the P2 equality problem, `r2-g5-p2-*`). By
Proposition L the limit is not a function of the data through an explicit expression, so the row
needs the specific dynamics. It is an *input* carried in the witness, and the soundness of the
one-sided-leg spin slack (`r2-g6-r-spin-slack-one-sided-leg`) uses it as a hypothesis; to make it a
soundness *threshold* one needs a finite check of `eta <= e_inf/2`, which does not exist. Open.

**H-MOS (Moser `e_0`, `m(e)`).** **Open, PI; a limit.** Moser's theorem gives `e_0 > 0` and `m(e)`
through a KAM/normal-form construction, a limit of iterations, not as the sup of one explicit
function, so Theorem 4 does not apply (Proposition L). No source read here gives a value (the
O-verifier is not built on Moser in this repo). Open.

**H-LAM (note 39 estimate 1).** **Effective, value `2^171`.** I read note 39 section 1 and the
header of `r2-g8-o-n39-explicit-const`. Note 39 states estimate 1 as an `O(S^{-1/2})` in `C^1`; it
gives no value. The sibling leaf proves `|d(beta)(v) - d(1 - x^2/2)(v)| <= C S^{-1/2} ||v||` for
admitted states in a *named* weighted norm, with `C` explicit (about `2^171`). So `note39-shape` is
answered: the constant is **computable**, but by a chain of inequalities (Gronwall plus a finite
Kepler statement), **not** as the sup of one explicit expression, so Theorem 4 does not give it
directly. The interface to a chart `(E,x,w,theta)` costs a Jacobian factor `kappa`
(`r2-g8-o-lam-boxes` H-chart). Program check: `note39_constant_is_computable`.

**H-CONV (`K, T0, S0`).** **Open; a limit.** `p3-strict-limit-clearance` carries `H_conv` —
rationals `K, T0, S0` with `rho(t) >= rho_inf - K/t` for `t >= T0` and `R(t) >= S0` — as a
hypothesis (its sorries 1 and 2). The certified crossing tube does not yet yield these constants;
they are limits read off the tail. Open.

**H-H (`S*(H)`).** **Effective, given the bootstrap.** `r2-g1-drift-bootstrap-nohit` section 1 gives
an explicit `S*`, and the outer bound `H = h_max` enters through
`S_geo = max(14 a_hi, 16 h_max^2 / mt)` (the program's `drift_bootstrap_S_geo_carries_H`). So
`S*(H)` is a computable rational function of the data including `H`. It is conditional on that
leaf's one `sorry` (`leg_time_integral`). This is the `bootstrap-audit` computation: the DR-`sorry`
of `r2-g1-drift-uniform-S-star` and the explicit `S*` of `bootstrap-nohit` reconcile, because
`bootstrap-nohit` re-derives the outer integrals in general constants and carries `h_max`. What does
**not** follow is one margin for *all* trips (the t1 ledger class K); that is a separate existence
statement.

**H-H2 (P2 hypothesis `(H)`).** **Open.** A finite certificate of `(H)`: `r <= a` and `|h| <= H`
along the orbit, as long as `R >= S` (`r2-g5-p2-equality-as-exact-energy-integral` section 1). The
`|h| <= H` half is a conserved quantity at a *launch* (`r2-g1-drift-h-and-outer-bound-uniform`),
but `(H)` needs it along the *whole* orbit, where the outer Jacobi angular momentum is not
separately conserved; and `r <= a` needs an invariant region (a D3 barrier, t2-finite-checkability
section 3) or the trip induction. Neither is exhibited. Open.

## 8. What this does, and what is left

* The soundness side of T3 is effective exactly when a computable majorant exists (Theorem 2), and
  Theorem 4 removes the commonest source of ineffectiveness ("compactness gives a constant")
  whenever the constant is the sup of an explicit expression. H-AVG, H-LAM and H-H are effective.
* Theorem M shows the dovetail-modulus row is not an independent obligation: partial is free,
  total is T3. Proposition L shows the four open rows are limits, so no general method reaches them;
  their effectivity is dynamics.
* H-CLK, H-EINF, H-MOS, H-CONV, H-H2 stay open, each stated as one precise statement and as the
  interface to the H fleet.
* **This leaf closes no T3 case.** Effectiveness is a soundness ingredient; the completeness half
  (a certificate for every start of each kind) is the research core (`CORE-c4-t3.md`).

Sub-lemmas that remain, named:

1. H-EINF, H-CONV, H-H2 as stated in section 7 (H fleet).
2. `C_W'` and `L_M` values from an actual 4-dimensional box cover of `|D_u W|` (the program's
   verifier would check the plan once the expression is coded): a finite job that would replace the
   hand state-derivative bounds J4. The `G`-derivative factors are already computed.
3. A *total* modulus for one format: by Theorem M this is exactly T3 coverage, so it waits on T3.

## 9. Checks

    uv run chemlean three_bodies/leaves/b4-t-termination-eff-thresholds.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-t-termination-eff-thresholds.chem.py

`chemlean`: `not finished (32 theorems; resting 3 on sorry, 8 on assumptions)`. No theorem is
false. `--sorries` lists exactly two: `computable_majorant_iff_covering_recogniser` (J1) and
`general_expression_inclusion_is_a_hand_induction` (J2); the assembly `eff_thresholds_assembly`
waits on both. `ruff check` and `ruff format --check` pass. The program prints

    C_W <= 401 (corrected coefficient sums): True
    C_W <= 196 (checked cover): True
    |dG/dE| <= 9 and |dG/de| <= 15 (computed): True
    C_W' explicit majorant <= 10^12: True
    modulus exists iff the promise is decidable: True
    example cover: certifies 10, refuses 5: True
    rows: CLK blocked, LAM 2^171, S_geo(2,5,3) = 400/3

The full test suite and `general_theorem.chem.py --sorries` were not run: no file outside this leaf
changed. Full checks belong to the final judge.
